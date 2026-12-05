# claude-local-ai-toolkit

Локальная генерация картинок и видео через ComfyUI и локальные языковые модели через LM Studio, которыми управляет Claude из чата. Набор собран для обучающих роликов и курсов.

## Что внутри

- `tools/comfy-bridge/comfy_mcp.py` — MCP-сервер: Claude отправляет задания в ComfyUI Desktop по локальному API и забирает результат.
- `tools/comfy-bridge/lmstudio_mcp.py` — MCP-сервер для LM Studio: Claude передаёт локальной модели объёмную рутину (классификация, черновые сводки, перевод), каждый ответ помечен названием модели.
- `tools/comfy-bridge/workflows/` — шаблоны ComfyUI: `z_image_turbo` (картинка по тексту) и `qwen_edit_2511` (правка фото по референсам).
- `skills/local-motion-video/` — скилл Claude для motion-роликов: раскадровка, стили, непрерывность кадров, озвучка, проверка и экспорт.
- `articles/` — статьи о том, как это устроено. Каждая статья в своей папке с датой, внутри английская, украинская и иногда русская версия ([список](articles/README.md)).

## Требования

Windows, ComfyUI Desktop, LM Studio (по желанию), [uv](https://docs.astral.sh/uv/), Claude Desktop. Проверено на ноутбуке с RTX 5070 Ti (12 GB видеопамяти) и 32 GB оперативной памяти.

## Установка

Подробно в `tools/comfy-bridge/README.md`. Коротко:

1. Скопируй `tools/comfy-bridge` в `%USERPROFILE%\comfy-bridge`.
2. `uv run --script comfy_mcp.py --install` и `uv run --script lmstudio_mcp.py --install`.
3. Полностью перезапусти Claude Desktop, открой ComfyUI.

Скрипт `--install` пишет в `%APPDATA%\Claude\claude_desktop_config.json`. Если Claude Desktop у тебя читает конфиг из другой папки (например, из `%LOCALAPPDATA%\Claude-Data\...`), добавь записи `comfyui-local` и `lmstudio-local` в тот файл вручную.

## Лицензии

Код и скиллы: MIT (`LICENSE`). Тексты и изображения: CC BY 4.0 (`LICENSE-CONTENT.md`). Модели (Wan, Qwen, Z-Image, Gemma и др.) распространяются по своим лицензиям, проверяй их условия отдельно.


## Походження скіла

Скіл `skills/local-motion-video` є адаптацією скіла `vizavi_motion` v1.6.1 з уроку [«Моушн-графіка з Claude»](https://vizavi.academy/lesson-motion/) від VIZAVI Academy (автор Олег, © 2024–2026 VIZAVI ACADEMY). Явної ліцензії на сторінці уроку немає. Права на оригінал належать автору. Стаття про адаптацію: [articles/2026-12-04-local-motion-video](articles/2026-12-04-local-motion-video/README.uk.md).
