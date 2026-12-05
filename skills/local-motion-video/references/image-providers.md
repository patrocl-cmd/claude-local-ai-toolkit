# Images: choosing a source

Read it when images or reference editing are needed.

## Main route: local ComfyUI Desktop

Generation and editing by references run on the user's computer through ComfyUI Desktop and the `comfyui-local` MCP server. Installed models: Z-Image Turbo (text-to-image) and Qwen-Image-Edit-2511 with Lightning LoRA (editing by 1–3 references), plus Qwen-Image 2.1, SAM 3.1 and Wan 2.1 through custom workflows. Connection, tools, templates and workflow: [ComfyUI locally](comfyui-local.md).

Before the first generation in a session call `comfy_status` and `comfy_list_workflows`. If ComfyUI does not respond or the server is not in the session, tell the user the actual reason and suggest an action (open ComfyUI Desktop, restart Claude Desktop, connect the folder). Turn on a cloud route only with their consent.

## Fallback when the computer is unavailable

The information below is current as of 2026-10-16; the documentation was checked, not character consistency in practice. A new registration, an API key or a connection is not turned on automatically.

- [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/): Free 10000 neurons/day, reset at 00:00 UTC; neurons are not a number of images. [FLUX.2 Klein 4B](https://developers.cloudflare.com/workers-ai/models/flux-2-klein-4b/) accepts up to 4 references `input_image_0`…`input_image_3`, each smaller than 512×512, output 256…1920, base64. It needs a separate script and a token; there is no ready MCP.
- [Gemini web](https://support.google.com/gemini/answer/14286560?hl=en) and [Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt): reference editing in the web interface, floating limits, no free API. Automation only through a browser that is actually available. Asking for transparency does not replace checking the alpha.
- Leonardo, Ideogram, Recraft, Hugging Face Spaces, Pollinations, Replicate/fal: free plans are limited, work on Free is often public, and a commercial license is not everywhere. Do not promise them as a permanent free backend without a new check.

## General rules

For each new pose use the same canonical references, not a chain of gradually drifting regenerations. For smooth motion it is often better to animate a consistent cutout/rig than to generate each frame independently. Check the real alpha and the edge on light/dark: a PNG by itself does not mean transparency. The full workflow: [image consistency](image-continuity.md).

In the result briefly state the route actually used, the workflow, the models and the seed (locally `comfy_generate` returns them), and for a cloud fallback the service, the date the limits were checked and the terms. VidIQ may be an optional source of sound in a permitted future task; it is not a universal dependency and is not claimed to be unconditionally free.
