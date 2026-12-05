# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=1.9,<2"]
# ///
"""MCP-мост Claude -> LM Studio (локальные модели для простых задач).

LM Studio: вкладка Developer -> Start Server (по умолчанию http://127.0.0.1:1234).

Запуск сервера:        uv run --script lmstudio_mcp.py
Регистрация в Claude:  uv run --script lmstudio_mcp.py --install
Проверка без Claude:   uv run --script lmstudio_mcp.py --selftest
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path

CANDIDATES = [u.rstrip("/") for u in (
    [os.environ["LMSTUDIO_URL"]] if os.environ.get("LMSTUDIO_URL") else []
) ] + ["http://127.0.0.1:1235/v1", "http://127.0.0.1:1234/v1"]  # 1235 = Bionic, 1234 = LM Studio
BASE = CANDIDATES[0]
DEFAULT_MODEL = os.environ.get("LMSTUDIO_MODEL", "")  # пусто = модель, которая сейчас загружена
SERVER_NAME = "lmstudio-local"

_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # localhost без прокси


class LMError(RuntimeError):
    pass


def _find_base() -> str:
    global BASE
    for c in CANDIDATES:
        try:
            with _OPENER.open(urllib.request.Request(c + "/models"), timeout=2) as r:
                json.loads(r.read())
            BASE = c
            return c
        except Exception:
            continue
    raise LMError("LM Studio / Bionic не отвечает (проверены: " + ", ".join(CANDIDATES) + "). "
                  "Включи Local API server (Bionic -> Local Model API) или Start Server в LM Studio; "
                  "если порт другой, задай LMSTUDIO_URL.")


def _call(path: str, payload: dict | None = None, timeout: float = 600):
    _find_base()
    url = BASE + path
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data else "GET",
                                 headers={"Content-Type": "application/json"})
    try:
        with _OPENER.open(req, timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise LMError(f"LM Studio вернул {e.code}: {e.read().decode('utf-8', 'replace')[:1500]}")
    except urllib.error.URLError as e:
        raise LMError(f"Сервер {BASE} не ответил ({e.reason}).")


def list_models() -> list[str]:
    res = _call("/models", timeout=10)
    return [m["id"] for m in res.get("data", [])]


def chat(prompt: str, system: str = "", model: str = "", temperature: float = 0.3,
         max_tokens: int = 1024) -> dict:
    msgs = []
    if system:
        msgs.append({"role": "system", "content": system})
    msgs.append({"role": "user", "content": prompt})
    body = {"messages": msgs, "temperature": temperature, "max_tokens": max_tokens, "stream": False}
    m = model or DEFAULT_MODEL
    if m:
        body["model"] = m
    res = _call("/chat/completions", body)
    text = res["choices"][0]["message"].get("content") or ""
    text = re.sub(r"^\s*<think>.*?</think>", "", text, count=1, flags=re.S).strip()  # только ведущий блок рассуждений
    used = res.get("model") or m or "неизвестно"
    return {"answered_by": f"ЛОКАЛЬНАЯ МОДЕЛЬ: {used} (LM Studio/Bionic, не Claude)",
            "model": used, "text": text, "usage": res.get("usage")}


def make_server():
    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("lmstudio-local", instructions=(
        "Локальные модели из LM Studio на компьютере пользователя. Для простых, объёмных и "
        "приватных задач: классификация, черновая сводка, перефразирование, извлечение полей. "
        "Качество ниже, чем у Claude: результат проверяй, сложные рассуждения не делегируй. "
        "Каждый ответ содержит поле answered_by: в ответе пользователю всегда называй, какая "
        "локальная модель отработала задачу, и отделяй её результат от своих выводов."))

    @mcp.tool()
    def local_list_models():
        """Какие модели видны LM Studio (загруженные и доступные)."""
        return json.dumps(list_models(), ensure_ascii=False)

    @mcp.tool()
    def local_chat(prompt: str, system: str = "", model: str = "", temperature: float = 0.3,
                   max_tokens: int = 1024):
        """Отправить запрос локальной модели. model пусто = загруженная сейчас."""
        return json.dumps(chat(prompt, system, model, temperature, max_tokens), ensure_ascii=False)

    @mcp.tool()
    def local_summarize(text: str, instructions: str = "Сожми до 5 коротких пунктов.",
                        model: str = ""):
        """Сводка длинного текста локальной моделью (текст остаётся на компьютере)."""
        return json.dumps(chat(f"{instructions}\n\n---\n{text}", "Отвечай на языке исходного текста, "
                               "только по тексту, ничего не выдумывай.", model, 0.2, 1500),
                          ensure_ascii=False)

    @mcp.tool()
    def local_classify(items: list[str], labels: list[str], model: str = ""):
        """Разложить строки по меткам. Возвращает JSON-список меток в том же порядке."""
        numbered = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(items))
        prompt = (f"Метки: {', '.join(labels)}.\nДля каждой строки выбери ровно одну метку. "
                  f"Ответ: JSON-массив из {len(items)} меток, без пояснений.\n\n{numbered}")
        return json.dumps(chat(prompt, "", model, 0.0, 2000), ensure_ascii=False)

    return mcp


def _config_paths() -> list[Path]:
    c = []
    if os.environ.get("APPDATA"):
        c.append(Path(os.environ["APPDATA"]) / "Claude" / "claude_desktop_config.json")
    local = os.environ.get("LOCALAPPDATA")
    if local and (Path(local) / "Packages").is_dir():
        for d in (Path(local) / "Packages").glob("Claude_*"):
            c.append(d / "LocalCache" / "Roaming" / "Claude" / "claude_desktop_config.json")
    c.append(Path.home() / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json")
    c.append(Path.home() / ".config" / "Claude" / "claude_desktop_config.json")
    return c


def install():
    uv = shutil.which("uv") or shutil.which("uv.exe")
    if not uv:
        sys.exit("Не найден uv в PATH.")
    cands = _config_paths()
    cfg_path = next((p for p in cands if p.exists()), None)
    if cfg_path is None:
        sys.exit("Не нашёл claude_desktop_config.json. Сначала один раз запусти Claude Desktop.")
    cfg = json.loads(cfg_path.read_text(encoding="utf-8") or "{}")
    backup = cfg_path.with_suffix(f".backup-{_dt.datetime.now():%Y%m%d-%H%M%S}.json")
    shutil.copy2(cfg_path, backup)
    print("Резервная копия:", backup)
    env = {"PYTHONIOENCODING": "utf-8"}
    for k in ("LMSTUDIO_URL", "LMSTUDIO_MODEL"):
        if os.environ.get(k):
            env[k] = os.environ[k]
    cfg.setdefault("mcpServers", {})[SERVER_NAME] = {
        "command": uv, "args": ["run", "--script", str(Path(__file__).resolve())], "env": env}
    cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Записано в", cfg_path, "-> сервер", SERVER_NAME)
    print("Перезапусти Claude Desktop полностью (Quit в трее).")


def selftest():
    ms = list_models()
    print("Сервер:", BASE)
    print("Модели:", *ms, sep="\n  ")
    r = chat("Ответь одним словом: столица Франции?", max_tokens=200)
    print("Ответ:", r["text"], "| модель:", r["model"], "| токены:", r["usage"])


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
