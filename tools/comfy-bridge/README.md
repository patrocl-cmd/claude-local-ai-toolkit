# comfy-bridge: мост Claude → ComfyUI Desktop

Локальный MCP-сервер `comfyui-local` для скила local_motion_video.

1. Скопируй папку `comfy-bridge` в `%USERPROFILE%\comfy-bridge`.
2. PowerShell: `cd $HOME\comfy-bridge; uv run --script comfy_mcp.py --install`
3. Полностью перезапусти Claude Desktop, открой ComfyUI Desktop.
4. Проверка: `uv run --script comfy_mcp.py --selftest --run` (сделает пробный кадр в `out\`).

Папки: `workflows\` — шаблоны и свои workflow из File → Export (API); `refs\` — референсы; `out\` — результаты.
Подробности — `references/comfyui-local.md` в скиле.
