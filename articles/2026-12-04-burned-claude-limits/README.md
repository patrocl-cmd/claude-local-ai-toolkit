**English** · [Українська](README.uk.md)

# How I burned through my Claude limits in one day and moved half the work to my laptop

*Oleksandr Alimov, December 4, 2026*

On Thursday evening my wife looked up from her phone and asked:

"How did you manage to use up all the limits?"

I froze for a second. Card limits? Internet? Patience? It turned out she meant our shared Claude subscription.

My wife was knitting a gnome for the holidays. She photographed every stage and asked Claude how to continue. For that she picked the most powerful model, Opus 5.5, and set reasoning effort to maximum. Somewhere around the gnome's hat, Claude politely announced that the limit was reached.

I carefully pointed out that Opus on max for a gnome is like hiring an architect to hang a shelf. Then I opened my own chat history for the day and went quiet.

There was nothing to defend. In one day I redrew my own photos as anime, made a two-second video, translated a skill into English and wrote three articles. From the family's point of view it looked like this: dad spent the whole day drawing himself as a cartoon on the shared budget.

## Where the limits went

When I went over the day, the reasons turned out to be pretty ordinary.

First: one endless chat. It held the ComfyUI setup, model choices, a LinkedIn article and the question of which computer to buy. Every new answer drags the whole previous context along, and by evening even a simple "now check it" was expensive.

Second: I gave Claude everything. A smart model sorted lines into categories, drafted translations and rewrote the same thing three times. That is like calling a plumber with a surgeon's qualifications to replace a tap washer.

Meanwhile a laptop with an RTX 5070 Ti (12 GB VRAM) and 32 GB of RAM sat on the desk. All day it worked as a terminal for the chat.

## What I did

I gave Claude two bridges to the laptop. Technically these are MCP servers, small Python scripts, in [`tools/comfy-bridge`](../../tools/comfy-bridge).

The first bridge goes to ComfyUI. Claude writes the job, and my GPU draws the images and video. Qwen Image Edit redraws a photo in four steps, Z-Image Turbo generates from scratch, Wan 2.1 VACE makes video from a first and last frame. I used to open PowerShell for every image; now I type "draw me in paper" in the chat.

The second bridge goes to LM Studio, home of the local language models: Gemma 4 for quick tasks, Qwen 3.6 35B for harder ones and MamayLM for Ukrainian. Claude can hand them routine work, and that does not touch the limits. Every answer from a local model comes signed "LOCAL MODEL, not Claude". Without it I honestly could not tell who was answering.

The split now looks like this. The local model does bulk mechanical work: summaries, classification, draft translations, private texts I would rather not send to the cloud. Claude keeps the reasoning, the file work and any text other people will read.

One more change needs no code at all. No more long chats. Every video folder has a `STATE.md` file: what is done, what is next. A new chat starts with "read STATE.md and continue". It is a habit from 14 years in ITSM: another engineer should be able to pick up a ticket without asking questions. Now that engineer is me tomorrow.

## Before and after

A photo with a bass guitar after Qwen Image Edit in paper-cut style. The jacket, the guitar strap and the shamrock on the chest stayed, and the hair turned into a pile of coloured paper.

![Photo and paper-cut](images/before-after-1.jpg)

A selfie with my son in three versions: original, anime and paper-cut. The model regenerated the anime version from the same photo and kept the room, the cat picture on the wall and the clock.

![Selfie, anime, paper-cut](images/before-after-2.jpg)

That anime image became the first frame of a video in Wan 2.1 VACE: [watch the clip](../2026-12-04-local-motion-video/images/08-wan-vace-anime.mp4). It runs for two seconds and took ten minutes to render. Those ten minutes were paid by the GPU, not the subscription.

## What went wrong

The video has an abrupt transition. The first and last frames were shot from different angles, and the model honestly did not understand how to get from one to the other. It needs an intermediate frame.

Local reasoning models think longer than they need to. Asked for the capital of France, a model spends hundreds of tokens deliberating and only then cautiously suggests Paris. On short tasks there is no gain, and their writing is weaker than Claude's.

There is one GPU for everyone. While Wan renders video, it is better to unload the language model, otherwise they fight over 12 GB like kids over the remote.

And the most annoying part: part of the evening went into hunting a bug that did not exist. The install script dutifully wrote the config to one folder, and Claude Desktop read it from another. Both worked perfectly, just not together.

## How to try it

Everything is in this repository: https://github.com/patrocl-cmd/claude-local-ai-toolkit. It has both bridges, ComfyUI templates, a motion-video skill and articles in English and Ukrainian.

You need Windows, ComfyUI Desktop, LM Studio, uv and Claude Desktop. Setup takes three steps:

1. Copy `tools/comfy-bridge` to `%USERPROFILE%\comfy-bridge`.
2. Run `uv run --script comfy_mcp.py --install` and the same for `lmstudio_mcp.py`.
3. Restart Claude Desktop and open ComfyUI.

If Claude still does not see the bridges, check which folder it reads its config from. You will not need my lost hours.

The gnome got finished, by the way. My wife knitted the last rows without Claude.

How about you: do your limits run out because of work or because of family? And have you tried local models next to cloud ones?
