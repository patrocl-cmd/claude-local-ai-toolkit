**English** · [Українська](README.uk.md) · [Русский](README.ru.md)

# Local AI next to Claude: how I saved my usage limits

*Oleksandr Alimov, December 4, 2026*

On Thursday evening my wife asked: "How did you manage to use up all the limits?" I explained that she meant our Claude subscription, not the money on the card. The conversation was short: the limits really had run out, and it was my fault.

In one day I translated a skill, redrew my own photos as paper-cut art, made a video and wrote a few articles. Claude did all of it, and a good part of that work could have been done by a model that sits on my laptop and costs nothing. So I put together a set of local tools and published it in an open repository: https://github.com/patrocl-cmd/claude-local-ai-toolkit

## What is in the repository

The tools are in [`tools/comfy-bridge`](../../tools/comfy-bridge). These are two small MCP bridges. The first connects Claude to ComfyUI on my computer: Claude sends the job, and images and video are generated locally on an RTX 5070 Ti with 12 GB of VRAM. The second connects Claude to LM Studio, which runs local language models: Gemma 4, Qwen 3.6 and the Ukrainian-language MamayLM.

The [`skills/local-motion-video`](../../skills/local-motion-video) folder holds a skill for motion videos. It is adapted from the `vizavi_motion` skill from a [VIZAVI Academy](https://vizavi.academy/lesson-motion/) lesson. The original uses cloud services; my version uses local ComfyUI. The lesson page has no license for redistribution, so I credited the author and the source and will ask the author for permission.

## How to split the work

The local model signs every answer with its name. I added this to the bridge after I noticed I could not tell its text from Claude's. The rule turned out simple. The local model gets bulk mechanical work: summaries, classification, draft translations, private texts. Claude keeps the reasoning, the tool work, any text that goes out to other people, and anything where a mistake is expensive.

## Images

Qwen Image Edit redraws a photo in a given style; Z-Image Turbo generates from scratch.

Before and after: the photo on the left, paper-cut on the right.

![Photo and paper-cut](images/before-after-1.jpg)

A selfie with my son: the original, anime and paper-cut. Qwen Image Edit regenerated the anime version from the same photo and kept the room, the cat picture on the wall and the clock. That anime image later became the first frame of the video.

![Selfie, anime, paper-cut](images/before-after-2.jpg)

## Video

I made the video in Wan 2.1 VACE from a first and a last frame. One generation took about ten minutes. The transition came out abrupt because the two frames were shot from different angles. Next step: an intermediate keyframe.

The first frame is the anime version of the selfie. The clip is two seconds long: [watch the video](../2026-12-04-local-motion-video/images/08-wan-vace-anime.mp4).

## How not to lose context

Long chats break the work. So the project repository has a `STATE.md` file where I write down what is done and what comes next, and every new chat starts by reading it. My wife does not know about this yet. If another long conversation with Claude is needed, she will be the first to find out.

More about the skill, with more examples: [A motion-video skill on local ComfyUI](../2026-12-04-local-motion-video/README.md).
