# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=1.9,<2", "pillow"]
# ///
"""Локальный MCP-мост local_motion_video -> ComfyUI Desktop.

Работает по stdio на том же компьютере, где запущен ComfyUI, и ходит в его
HTTP API (по умолчанию http://127.0.0.1:8188). Готовые картинки сохраняет в
папку out/ рядом со скриптом и возвращает их пути и уменьшенные превью.

Запуск сервера:        uv run --script comfy_mcp.py
Регистрация в Claude:  uv run --script comfy_mcp.py --install
Проверка без Claude:   uv run --script comfy_mcp.py --selftest
"""
from __future__ import annotations

import copy
import datetime as _dt
import hashlib
import io
import json
import os
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = Path(os.environ.get("COMFY_BRIDGE_HOME", HERE))
OUT_DIR = Path(os.environ.get("COMFY_BRIDGE_OUT", HOME / "out"))
REFS_DIR = HOME / "refs"
WORKFLOW_DIRS = []
for _d in (HOME / "workflows", HERE / "workflows"):
    if _d not in WORKFLOW_DIRS:
        WORKFLOW_DIRS.append(_d)
CANDIDATE_PORTS = [8188, 8000, 8189, 8190, 8001]
CLIENT_ID = str(uuid.uuid4())
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

# localhost всегда без прокси
_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
_base_url: str | None = None


class ComfyError(RuntimeError):
    pass


# ---------------------------------------------------------------- HTTP

def _request(method: str, url: str, data: bytes | None = None,
             headers: dict | None = None, timeout: float = 30) -> bytes:
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    with _OPENER.open(req, timeout=timeout) as r:
        return r.read()


def base_url(refresh: bool = False) -> str:
    global _base_url
    if _base_url and not refresh:
        return _base_url
    cands = []
    env = os.environ.get("COMFY_URL")
    if env:
        cands.append(env.rstrip("/"))
    cands += [f"http://127.0.0.1:{p}" for p in CANDIDATE_PORTS if f"http://127.0.0.1:{p}" not in cands]
    for c in cands:
        try:
            json.loads(_request("GET", c + "/system_stats", timeout=2))
            _base_url = c
            return c
        except Exception:
            continue
    raise ComfyError(
        "ComfyUI не отвечает (проверены: " + ", ".join(cands) + "). "
        "Открой ComfyUI Desktop и дождись загрузки интерфейса; если порт другой, "
        "задай COMFY_URL в настройках MCP-сервера.")


def _api(method: str, path: str, payload=None, timeout: float = 30):
    url = base_url() + path
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    try:
        raw = _request(method, url, data, headers, timeout)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            body_j = json.loads(body)
        except Exception:
            body_j = body
        raise ComfyError(json.dumps({"http_status": e.code, "path": path, "body": body_j},
                                    ensure_ascii=False)[:6000])
    except urllib.error.URLError:
        # ComfyUI мог перезапуститься на другом порту
        base_url(refresh=True)
        raw = _request(method, base_url() + path, data, headers, timeout)
    if not raw:
        return None
    try:
        return json.loads(raw)
    except Exception:
        return raw


# ---------------------------------------------------------------- models & uploads

_model_cache: dict[str, list[str]] = {}


def models_in(folder: str, refresh: bool = False) -> list[str]:
    if folder in _model_cache and not refresh:
        return _model_cache[folder]
    res = _api("GET", "/models/" + urllib.parse.quote(folder))
    _model_cache[folder] = list(res or [])
    return _model_cache[folder]


def _norm(name: str) -> str:
    return name.replace("\\", "/").rsplit("/", 1)[-1].lower()


def resolve_model(folder: str, wanted) -> str:
    """wanted: имя или список кандидатов по приоритету. Возвращает имя, как его знает ComfyUI."""
    cands = wanted if isinstance(wanted, list) else [wanted]
    avail = models_in(folder)
    for c in cands:
        if c in avail:
            return c
        for a in avail:
            if _norm(a) == _norm(c):
                return a
    raise ComfyError(f"В models/{folder} нет ни одной из моделей {cands}. "
                     f"Доступно: {avail[:40]}")


def upload_image(path: str) -> str:
    p = Path(path).expanduser()
    if not p.is_absolute():
        for base in (REFS_DIR, HOME, Path.cwd()):
            if (base / p).exists():
                p = base / p
                break
    if not p.exists():
        raise ComfyError(f"Файл референса не найден: {path}")
    data = p.read_bytes()
    digest = hashlib.sha1(data).hexdigest()[:10]
    name = f"vz_{digest}_{p.name}"
    boundary = "----comfybridge" + uuid.uuid4().hex
    parts = []
    for field, value in (("overwrite", "true"), ("type", "input")):
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{field}\"\r\n\r\n{value}\r\n".encode())
    parts.append((f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\n"
                  f"Content-Type: application/octet-stream\r\n\r\n").encode() + data + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    body = b"".join(parts)
    raw = _request("POST", base_url() + "/upload/image", body,
                   {"Content-Type": f"multipart/form-data; boundary={boundary}"}, timeout=120)
    res = json.loads(raw)
    return (res.get("subfolder") + "/" if res.get("subfolder") else "") + res["name"]


# ---------------------------------------------------------------- workflows

def _workflow_files() -> dict[str, Path]:
    found: dict[str, Path] = {}
    for d in WORKFLOW_DIRS:
        if d.is_dir():
            for f in sorted(d.glob("*.json")):
                found.setdefault(f.stem, f)
    return found


def load_workflow(name: str) -> dict:
    p = Path(name)
    if p.suffix == ".json" and p.exists():
        f = p
    else:
        files = _workflow_files()
        if name not in files:
            raise ComfyError(f"Нет шаблона '{name}'. Есть: {sorted(files)}")
        f = files[name]
    data = json.loads(f.read_text(encoding="utf-8"))
    if "workflow" in data and isinstance(data["workflow"], dict):
        data.setdefault("name", f.stem)
        data["_kind"] = "template"
        return data
    if "nodes" in data and "links" in data:
        raise ComfyError(f"{f.name} сохранён в UI-формате. В ComfyUI нужен File -> Export (API).")
    return {"name": f.stem, "_kind": "raw", "workflow": data, "params": {},
            "description": "Workflow, экспортированный из ComfyUI в API-формате; меняется через overrides."}


def _placeholder(v):
    if isinstance(v, str) and v.startswith("{{") and v.endswith("}}"):
        key = v[2:-2].strip()
        optional = key.startswith("?")
        return key.lstrip("?"), optional
    return None


def build_prompt(tpl: dict, params: dict, overrides: dict | None) -> tuple[dict, dict]:
    wf = copy.deepcopy(tpl["workflow"])
    spec = tpl.get("params", {})
    values: dict = {}
    for key, meta in spec.items():
        v = params.get(key, meta.get("default"))
        if meta.get("required") and v in (None, ""):
            raise ComfyError(f"Параметр '{key}' обязателен для шаблона {tpl['name']}")
        if meta.get("models_folder") and v not in (None, ""):
            v = resolve_model(meta["models_folder"], v)
        if meta.get("type") == "image" and v not in (None, ""):
            v = upload_image(v)
        if key == "seed" and (v is None or int(v) < 0):
            v = random.randint(0, 2**48)
        if meta.get("type") == "int" and v is not None:
            v = int(v)
        if meta.get("type") == "float" and v is not None:
            v = float(v)
        values[key] = v
    unknown = set(params) - set(spec)
    if unknown and tpl["_kind"] == "template":
        raise ComfyError(f"Неизвестные параметры {sorted(unknown)}; у шаблона есть {sorted(spec)}")

    drop: set[str] = set()
    for nid, node in wf.items():
        for inp, v in list(node.get("inputs", {}).items()):
            ph = _placeholder(v)
            if ph:
                key, optional = ph
                val = values.get(key)
                if val is None or (optional and val == ""):
                    if optional:
                        drop.add(nid)
                        continue
                    raise ComfyError(f"Нет значения для {{{{{key}}}}} (узел {nid}.{inp})")
                node["inputs"][inp] = val
            elif isinstance(v, str) and "{{" in v:
                for key, val in values.items():
                    v = v.replace("{{" + key + "}}", "" if val is None else str(val))
                node["inputs"][inp] = v

    # убрать узлы с пустыми необязательными входами и ссылки на них
    changed = True
    while changed:
        changed = False
        for nid in list(wf):
            if nid in drop:
                del wf[nid]
                changed = True
        for nid, node in wf.items():
            for inp, v in list(node.get("inputs", {}).items()):
                if isinstance(v, list) and len(v) == 2 and str(v[0]) not in wf:
                    del node["inputs"][inp]
                    changed = True
        drop = set()

    for path, val in (overrides or {}).items():
        nid, _, inp = str(path).partition(".")
        if nid not in wf or not inp:
            raise ComfyError(f"override '{path}': нужен формат '<id узла>.<вход>', узлы: {sorted(wf)}")
        if isinstance(val, str) and Path(val).suffix.lower() in IMAGE_EXT and \
                wf[nid].get("class_type", "").startswith("LoadImage") and inp == "image":
            val = upload_image(val)
        wf[nid].setdefault("inputs", {})[inp] = val
    return wf, values


# ---------------------------------------------------------------- execution

def queue(wf: dict) -> str:
    res = _api("POST", "/prompt", {"prompt": wf, "client_id": CLIENT_ID})
    if not isinstance(res, dict) or "prompt_id" not in res:
        raise ComfyError(f"ComfyUI не принял задание: {res}")
    if res.get("node_errors"):
        raise ComfyError(json.dumps(res["node_errors"], ensure_ascii=False)[:6000])
    return res["prompt_id"]


def wait_for(prompt_id: str, wait_seconds: float) -> dict | None:
    deadline = time.time() + max(0.0, wait_seconds)
    while True:
        h = _api("GET", f"/history/{prompt_id}")
        if isinstance(h, dict) and prompt_id in h:
            return h[prompt_id]
        if time.time() >= deadline:
            return None
        time.sleep(1.0)


def _queue_position(prompt_id: str) -> str:
    try:
        q = _api("GET", "/queue")
        if any(item[1] == prompt_id for item in q.get("queue_running", [])):
            return "running"
        pend = [item[1] for item in q.get("queue_pending", [])]
        if prompt_id in pend:
            return f"pending #{pend.index(prompt_id) + 1}"
    except Exception:
        pass
    return "unknown"


def collect(prompt_id: str, entry: dict, label: str = "") -> dict:
    status = entry.get("status", {}) or {}
    if status.get("status_str") == "error":
        msgs = [m for m in status.get("messages", []) if m and m[0] in ("execution_error", "execution_interrupted")]
        raise ComfyError(json.dumps({"prompt_id": prompt_id, "error": msgs}, ensure_ascii=False)[:6000])
    day = _dt.date.today().isoformat()
    target = OUT_DIR / day
    target.mkdir(parents=True, exist_ok=True)
    files = []
    for node_id, out in (entry.get("outputs") or {}).items():
        for kind in ("images", "gifs", "videos", "audio"):
            for item in out.get(kind, []) or []:
                if not isinstance(item, dict) or "filename" not in item:
                    continue
                if item.get("type") == "temp" and any(
                        i.get("type") == "output" for o in entry["outputs"].values() for i in o.get(kind, []) or []
                        if isinstance(i, dict)):
                    continue
                q = urllib.parse.urlencode({"filename": item["filename"],
                                            "subfolder": item.get("subfolder", ""),
                                            "type": item.get("type", "output")})
                data = _request("GET", base_url() + "/view?" + q, timeout=300)
                stem = Path(item["filename"]).stem
                dest = target / f"{label + '_' if label else ''}{stem}{Path(item['filename']).suffix}"
                n = 1
                while dest.exists():
                    dest = target / f"{label + '_' if label else ''}{stem}_{n}{Path(item['filename']).suffix}"
                    n += 1
                dest.write_bytes(data)
                files.append({"path": str(dest), "node": node_id, "bytes": len(data)})
    return {"prompt_id": prompt_id, "status": "done", "files": files}


def _previews(files: list[dict], max_side: int = 640):
    try:
        from PIL import Image as PILImage
        from mcp.server.fastmcp import Image as McpImage
    except Exception:
        return []
    out = []
    for f in files[:4]:
        p = Path(f["path"])
        if p.suffix.lower() not in IMAGE_EXT:
            continue
        try:
            im = PILImage.open(p)
            f["size"] = list(im.size)
            f["mode"] = im.mode
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA")
                f["has_alpha"] = im.getchannel("A").getextrema() != (255, 255)
                bg = PILImage.new("RGBA", im.size, (128, 128, 128, 255))
                bg.alpha_composite(im)
                im = bg
            im = im.convert("RGB")
            im.thumbnail((max_side, max_side))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=82)
            out.append(McpImage(data=buf.getvalue(), format="jpeg"))
        except Exception as e:  # превью не обязательно
            f["preview_error"] = str(e)
    return out


def _json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- MCP tools

def make_server():
    from mcp.server.fastmcp import FastMCP

    mcp = FastMCP("comfyui-local", instructions=(
        "Локальная генерация изображений через ComfyUI Desktop на компьютере пользователя. "
        "Начни с comfy_status и comfy_list_workflows. Пути в ответах — пути на этом компьютере; "
        "чтобы забрать файл в облачную сессию, нужна подключённая папка comfy-bridge и device_stage_files."))

    @mcp.tool()
    def comfy_status():
        """Проверить, что ComfyUI запущен: адрес, версия, GPU и свободная VRAM, очередь, папки моста."""
        try:
            url = base_url(refresh=True)
        except ComfyError as e:
            return _json({"ok": False, "error": str(e)})
        stats = _api("GET", "/system_stats")
        q = _api("GET", "/queue")
        return _json({
            "ok": True, "url": url,
            "system": stats.get("system", {}),
            "devices": [{"name": d.get("name"),
                         "vram_total_gb": round(d.get("vram_total", 0) / 2**30, 2),
                         "vram_free_gb": round(d.get("vram_free", 0) / 2**30, 2)}
                        for d in stats.get("devices", [])],
            "queue_running": len(q.get("queue_running", [])),
            "queue_pending": len(q.get("queue_pending", [])),
            "out_dir": str(OUT_DIR), "refs_dir": str(REFS_DIR),
            "workflow_dirs": [str(d) for d in WORKFLOW_DIRS],
        })

    @mcp.tool()
    def comfy_list_models(folder: str = ""):
        """Список моделей ComfyUI. Без folder — список папок (checkpoints, diffusion_models, loras, vae,
        text_encoders, ...); с folder — файлы в ней."""
        if not folder:
            return _json(_api("GET", "/models"))
        return _json(models_in(folder, refresh=True))

    @mcp.tool()
    def comfy_list_workflows():
        """Доступные шаблоны (с параметрами и подобранными моделями) и экспортированные API-workflow."""
        out = []
        for name, f in _workflow_files().items():
            try:
                t = load_workflow(str(f))
            except Exception as e:
                out.append({"name": name, "error": str(e)})
                continue
            item = {"name": name, "kind": t["_kind"], "file": str(f),
                    "description": t.get("description", "")}
            if t["_kind"] == "template":
                params = {}
                for k, m in t.get("params", {}).items():
                    p = {kk: vv for kk, vv in m.items() if kk != "models_folder"}
                    if m.get("models_folder"):
                        try:
                            p["resolved"] = resolve_model(m["models_folder"], m.get("default"))
                        except Exception as e:
                            p["resolved_error"] = str(e)[:300]
                    params[k] = p
                item["params"] = params
            else:
                item["nodes"] = {nid: {"class_type": n.get("class_type"),
                                       "inputs": {k: v for k, v in n.get("inputs", {}).items()
                                                  if not isinstance(v, list)}}
                                 for nid, n in t["workflow"].items()}
            out.append(item)
        return _json(out)

    @mcp.tool()
    def comfy_generate(workflow: str, prompt: str = "", params: dict | None = None,
                       overrides: dict | None = None, label: str = "",
                       wait_seconds: int = 50, previews: bool = True):
        """Поставить генерацию в ComfyUI и дождаться результата.

        workflow — имя шаблона из comfy_list_workflows (например z_image_turbo, qwen_edit_2511) или путь к .json.
        prompt — текст; для шаблонов кладётся в params.prompt.
        params — значения параметров шаблона: width, height, seed (-1 = случайный), steps, image1..image3
          (пути к картинкам на этом компьютере, относительные ищутся в refs/), имена моделей.
        overrides — точечная правка любого узла: {"<id узла>.<вход>": значение}; для экспортированных
          API-workflow это основной способ менять текст, размер, seed и картинки LoadImage.
        label — префикс имени файла в out/.
        Если задание не успело за wait_seconds, вернётся prompt_id: забирай через comfy_get_job.
        """
        params = dict(params or {})
        tpl = load_workflow(workflow)
        if prompt:
            if tpl["_kind"] == "template":
                params["prompt"] = prompt
            elif not overrides:
                raise ComfyError("Для экспортированного workflow текст передаётся через overrides, "
                                 "например {\"6.text\": \"...\"}; id узлов покажет comfy_list_workflows.")
        wf, values = build_prompt(tpl, params, overrides)
        pid = queue(wf)
        entry = wait_for(pid, wait_seconds)
        used = {k: v for k, v in values.items() if k not in ("prompt", "negative")}
        if entry is None:
            return _json({"prompt_id": pid, "status": _queue_position(pid), "params": used,
                          "hint": "Ещё выполняется: вызови comfy_get_job с этим prompt_id."})
        res = collect(pid, entry, label)
        res["params"] = used
        imgs = _previews(res["files"]) if previews else []
        return [_json(res), *imgs]

    @mcp.tool()
    def comfy_get_job(prompt_id: str, wait_seconds: int = 50, label: str = "", previews: bool = True):
        """Дождаться и забрать результат ранее поставленного задания."""
        entry = wait_for(prompt_id, wait_seconds)
        if entry is None:
            return _json({"prompt_id": prompt_id, "status": _queue_position(prompt_id)})
        res = collect(prompt_id, entry, label)
        imgs = _previews(res["files"]) if previews else []
        return [_json(res), *imgs]

    @mcp.tool()
    def comfy_upload_image(path: str):
        """Загрузить картинку с этого компьютера во входную папку ComfyUI; вернёт имя для LoadImage."""
        return _json({"name": upload_image(path)})

    @mcp.tool()
    def comfy_free_memory(unload_models: bool = True):
        """Выгрузить модели из VRAM (полезно перед сменой тяжёлой модели)."""
        _api("POST", "/free", {"unload_models": unload_models, "free_memory": True})
        return _json({"ok": True})

    @mcp.tool()
    def comfy_interrupt():
        """Прервать текущую генерацию."""
        _api("POST", "/interrupt", {})
        return _json({"ok": True})

    return mcp


# ---------------------------------------------------------------- install / selftest

def _claude_config_candidates() -> list[Path]:
    c = []
    appdata = os.environ.get("APPDATA")
    if appdata:
        c.append(Path(appdata) / "Claude" / "claude_desktop_config.json")
    local = os.environ.get("LOCALAPPDATA")
    if local:
        pk = Path(local) / "Packages"
        if pk.is_dir():
            for d in pk.glob("Claude_*"):
                c.append(d / "LocalCache" / "Roaming" / "Claude" / "claude_desktop_config.json")
    c.append(Path.home() / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json")
    c.append(Path.home() / ".config" / "Claude" / "claude_desktop_config.json")
    return c


def install() -> None:
    import shutil
    uv = shutil.which("uv") or shutil.which("uv.exe")
    if not uv:
        sys.exit("Не найден uv в PATH. Установи: powershell -c \"irm https://astral.sh/uv/install.ps1 | iex\"")
    cands = _claude_config_candidates()
    cfg_path = next((p for p in cands if p.exists()), None)
    if cfg_path is None:
        cfg_path = next(p for p in cands if p.parent.exists() or os.name == "nt")
        cfg_path.parent.mkdir(parents=True, exist_ok=True)
        cfg = {}
    else:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8") or "{}")
        backup = cfg_path.with_suffix(f".backup-{_dt.datetime.now():%Y%m%d-%H%M%S}.json")
        shutil.copy2(cfg_path, backup)
        print("Резервная копия:", backup)
    entry = {"command": uv, "args": ["run", "--script", str(Path(__file__).resolve())],
             "env": {"PYTHONIOENCODING": "utf-8"}}
    if os.environ.get("COMFY_URL"):
        entry["env"]["COMFY_URL"] = os.environ["COMFY_URL"]
    cfg.setdefault("mcpServers", {})["comfyui-local"] = entry
    cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Записано в", cfg_path)
    print(json.dumps(entry, ensure_ascii=False, indent=2))
    print("Перезапусти Claude Desktop полностью (Quit в трее), затем открой ComfyUI Desktop.")


def selftest() -> None:
    print("ComfyUI:", base_url())
    stats = _api("GET", "/system_stats")
    for d in stats.get("devices", []):
        print("GPU:", d.get("name"), round(d.get("vram_total", 0) / 2**30, 1), "GB")
    for name, f in _workflow_files().items():
        t = load_workflow(str(f))
        for k, m in t.get("params", {}).items():
            if m.get("models_folder"):
                try:
                    print(f"  {name}.{k}: {resolve_model(m['models_folder'], m.get('default'))}")
                except ComfyError as e:
                    print(f"  {name}.{k}: НЕТ — {str(e)[:200]}")
    if "--run" in sys.argv:
        tpl = load_workflow("z_image_turbo")
        wf, _ = build_prompt(tpl, {"prompt": "a paper-cut fox on a blue background, studio light",
                                   "width": 768, "height": 768}, None)
        pid = queue(wf)
        print("prompt_id", pid)
        entry = wait_for(pid, 600)
        print(json.dumps(collect(pid, entry, "selftest"), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    if "--install" in sys.argv:
        install()
    elif "--selftest" in sys.argv:
        selftest()
    else:
        make_server().run()
