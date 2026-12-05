# Local generation: ComfyUI Desktop

The main route for images and reference editing. Generation runs on the user's computer through ComfyUI Desktop; Claude reaches it through the local `comfyui-local` MCP server from the [comfy-bridge](../../../tools/comfy-bridge/) folder. Cloud services and their quotas are not needed.

## Environment (checked 2026-12-04 from the ComfyUI Desktop logs)

- Windows, ComfyUI Desktop, ComfyUI core v0.46.3, API address `http://127.0.0.1:8188` (on a port conflict Desktop picks another one; the bridge tries 8188, 8000, 8189, 8190, 8001 or takes `COMFY_URL`).
- GPU: NVIDIA GeForce RTX 5070 Ti Laptop, 12 GB VRAM, 32 GB RAM. Before heavy work look at the actual values through `comfy_status`, not at this note.
- Models are in `%USERPROFILE%\AppData\Local\Comfy-Desktop\ComfyUI-Shared\models`. According to the logs these were used: Z-Image Turbo (bf16 and int8_convrot), Qwen-Image-Edit-2511 int8_convrot with the Lightning LoRA at 4 steps, Qwen-Image 2.1, SAM 3.1, Wan 2.1 (14B SCAIL 2, VACE). The exact list comes from `comfy_list_models`.

## Connecting (once)

1. Unpack `comfy-bridge` into `%USERPROFILE%\comfy-bridge` (the folder must contain `comfy_mcp.py` and `workflows\`).
2. In PowerShell: `cd $HOME\comfy-bridge; uv run --script comfy_mcp.py --install`. The script finds `uv`, adds the `comfyui-local` server to `claude_desktop_config.json` keeping the other servers, and makes a backup of the config.
3. Fully close Claude Desktop (through the tray) and start it again. Open ComfyUI Desktop.
4. Check without Claude: `uv run --script comfy_mcp.py --selftest` (finds ComfyUI and the models); with the `--run` flag it renders a trial Z-Image frame.
5. In the Claude session add the `comfy-bridge` folder through "Add folder" so that finished files can be fetched into the working environment.

If the `comfy_*` tools are not in the session, check the server state through `get_device_info` (`localMcpServers`) and report the actual state. Do not silently replace generation with a cloud route.

## Bridge tools

| Tool | Purpose |
|---|---|
| `comfy_status` | address, version, GPU, free VRAM, queue, folders |
| `comfy_list_workflows` | templates with parameters and chosen models; exported API workflows with node ids |
| `comfy_list_models(folder)` | files in `diffusion_models`, `loras`, `text_encoders`, `vae` and so on |
| `comfy_generate` | queue a job, wait, save to `out\<date>\`, return paths and a preview |
| `comfy_get_job(prompt_id)` | fetch the result if the job did not finish within `wait_seconds` (50 s by default) |
| `comfy_upload_image(path)` | upload an image to the ComfyUI input manually |
| `comfy_free_memory` / `comfy_interrupt` | unload models from VRAM / interrupt a job |

Paths in the replies are paths on the user's computer. The preview in a reply is reduced to 640 px and is only for judging; for editing, fetch the full file.

## Templates

**`z_image_turbo`**: text-to-image, 8 steps, cfg 1, no negative prompt. Backgrounds, objects, first hero variants, textures. The size is a multiple of 16, about 1 MP: 1024×1024, 1344×768 (16:9), 768×1344. For 1920×1080 generate 1344×768 and upscale separately or assemble the frame from layers. Write the prompt in English and keep it concrete: object, material, light, camera, background. `batch` gives several variants per run; `seed` repeats a frame.

**`qwen_edit_2511`**: editing by 1–3 references, 4 steps with the Lightning LoRA. A new pose, angle, light or expression of the same hero; replacing a background or a material; combining a hero and an object. `image1` sets the size of the result. In the instruction refer to "image 1", "image 2" and name what to keep and what to change: "Keep the character from image 1 identical: face, outfit, proportions, colors. Change only the pose: …". Without the LoRA (`lora_strength: 0`) set `steps` 20–40 and `cfg` 4: slower, sometimes more accurate in details.

**Custom workflows.** Save any working graph from ComfyUI through File → Export (API) to `comfy-bridge\workflows\name.json`. It will appear in `comfy_list_workflows` with node ids; change values through `overrides`, for example `{"6.text": "...", "3.seed": 42, "12.image": "refs\\hero.png"}`. The bridge uploads the image path for `LoadImage` itself. This is how Qwen-Image 2.1, background removal through SAM 3.1, upscaling and Wan are connected.

A template with placeholders is JSON with the fields `description`, `params`, `workflow`; the value `"{{name}}"` is filled from the parameters, `"{{?name}}"` removes the node if the parameter is not set. For a model parameter give `models_folder` and a list of candidates by priority: the bridge picks the first installed one.

## Workflow for a series of one hero

1. Canon: several `z_image_turbo` variants (`batch` 2–4), pick one, fix the seed. A neutral pose, even light, a solid background, the whole hero in the frame.
2. Each new pose is `qwen_edit_2511` from the same canonical `image1` (and, if needed, a second angle as `image2`), not from the previous regeneration.
3. Compare the result with the canon: face, hands, clothes, proportions, color, direction of light. Regenerate a bad result with another seed; do not pile up edits on top of a bad one.
4. Transparency: generate on a solid contrasting background, then remove the background as a separate step (an exported workflow with SAM 3.1 or `rembg` in the working environment). Check the alpha on a light and a dark backdrop; the models do not produce native alpha.
5. Record the seed, template and models of each frame (`comfy_generate` returns them in `params`) so that a frame can be repeated.

## Exchanging files with the cloud session

- Results are in `%USERPROFILE%\comfy-bridge\out\<date>\`. To fetch them into the working environment use `device_stage_files` with the path from the reply (the `comfy-bridge` folder must be connected).
- For a reference created in the working environment use `device_commit_files` to `%USERPROFILE%\comfy-bridge\refs\`, then pass that path or just the file name in `image1`.
- In Claude Code on the same computer the paths work directly.

## Resources and failures

- 12 GB VRAM: models are loaded dynamically, but switching Z-Image ↔ Qwen-Edit ↔ Wan costs time. Group jobs by model; before moving to another heavy model call `comfy_free_memory`. The first run of a model after ComfyUI starts takes longer: if a `prompt_id` came back without files, fetch it through `comfy_get_job`.
- A validation error (`node_errors`) usually means a missing model or node: check `comfy_list_models`, update ComfyUI Desktop or substitute an installed model through a parameter (`unet`, `clip`, `vae`, `lora`).
- ComfyUI does not respond: ask the user to open ComfyUI Desktop and wait for the interface. The computer may be asleep; that is no reason to move to a cloud service without the user's consent.
- The ComfyUI window can stay open: the bridge's jobs are visible in its queue and history.

## Licenses

Z-Image Turbo and Qwen-Image-Edit-2511 are published under Apache 2.0 (check the card of the specific file if it was not downloaded from Comfy-Org). Check the license separately for LoRAs and third-party checkpoints. In the result of the video state the models and seeds actually used.
