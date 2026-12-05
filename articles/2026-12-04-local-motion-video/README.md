**English** · [Українська](README.uk.md)

# A motion-video skill that runs on local ComfyUI

*Oleksandr Alimov, December 4, 2026*

The base of this skill is not mine. I downloaded the `vizavi_motion` skill, version 1.6.1, from the lesson "Motion graphics with Claude" on [VIZAVI Academy](https://vizavi.academy/lesson-motion/) (lesson author Oleg, © 2024–2026 VIZAVI ACADEMY) and adapted it to my computer. The original skill relies on cloud services for image generation. I replaced them with local ComfyUI, translated the instructions into English and named the result `local-motion-video`, version 1.7.0.

The lesson page has no license that allows redistributing or changing the materials. So I publish the adapted version with a link to the source and am asking the author for permission separately. If you want the original, download it from the lesson page.

## What changed

- Images are generated through local ComfyUI Desktop instead of an external MCP service. The repository has a bridge for this in [`tools/comfy-bridge`](../../tools/comfy-bridge).
- Frame editing: Qwen Image Edit 2511. Generation from scratch: Z-Image Turbo. Video from a first and last frame: Wan 2.1 VACE.
- All instructions in [`skills/local-motion-video`](../../skills/local-motion-video) are rewritten in English.
- The skill's logic stayed the same: storyboard, styles, checking the result before export.

Hardware: a laptop with an RTX 5070 Ti (12 GB VRAM) and 32 GB of RAM.

## Redrawing a photo

As a test I took my own photo and asked Qwen Image Edit to redraw it as paper-cut art.

![Original photo](images/01-original-photo.jpg)

Two results from the same prompt, first and second run:

![Paper-cut, version 1](images/02-papercut-v1.jpg)

![Paper-cut, version 2](images/03-papercut-v2.jpg)

Both versions kept the composition, the buttoned jacket, the bass guitar strap and the shamrock on the chest. Hair and beard turned into layers of paper. The second version is closer to the original in facial proportions; the first has sharper colour.

The same with another picture: a selfie with my son in two styles, anime and paper-cut.

![Original selfie](images/05-original-selfie.jpg)

![Anime](images/06-anime.jpg)

![Paper-cut](images/07-papercut-selfie.jpg)

The faces, the T-shirt logo and the cat picture on the wall are recognisable in both styles. The anime version changed the proportions of the eyes; in the paper-cut version they stay closer to the photo.

## Generating from scratch

A control test of Claude, the bridge and ComfyUI together: a prompt for a paper fox, model Z-Image Turbo.

![Paper fox](images/04-fox-z-image-turbo.jpg)

## Animation

I made the video in Wan 2.1 VACE from a first and a last frame. One generation took about ten minutes on 12 GB. The transition came out abrupt: the first and last frames were shot from different angles, and the model could not join them smoothly. Next I will add an intermediate keyframe. The first frame is the anime version of the selfie, the last one is the same room as we walk out.

Video: [08-wan-vace-anime.mp4](images/08-wan-vace-anime.mp4)

## Where things are

- `skills/local-motion-video` — the adapted skill.
- `tools/comfy-bridge` — the bridge between Claude and local ComfyUI and LM Studio.
- `articles` — articles, each in its own folder with its images.

Article texts and images are licensed CC BY 4.0, code and skills MIT. This does not apply to the original VIZAVI Academy skill; its rights belong to its author.
