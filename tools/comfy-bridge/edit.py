# Запуск: uv run --script edit.py <референс> "<инструкция>" [метка] [seed ...]
# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=1.9,<2", "pillow"]
# ///
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comfy_mcp as c

if len(sys.argv) < 3:
    sys.exit('Использование: uv run --script edit.py refs\\selfie_ref.jpg "инструкция" [метка] [seed ...]')
ref, prompt = sys.argv[1], sys.argv[2]
label = sys.argv[3] if len(sys.argv) > 3 else "edit"
seeds = [int(a) for a in sys.argv[4:]] or [-1, -1]
ref = str((Path(__file__).resolve().parent / ref) if not Path(ref).is_absolute() else Path(ref))
tpl = c.load_workflow("qwen_edit_2511")
for i, s in enumerate(seeds, 1):
    wf, vals = c.build_prompt(tpl, {"prompt": prompt, "image1": ref, "seed": s}, None)
    pid = c.queue(wf)
    print(f"[{i}/{len(seeds)}] seed={vals['seed']} prompt_id={pid} ... жду", flush=True)
    res = c.collect(pid, c.wait_for(pid, 900), label)
    for f in res["files"]:
        print("   ->", f["path"], flush=True)
print("Готово")
