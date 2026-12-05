---
name: local-motion-video
description: "Create and refine original motion videos, product animations and kinetic typography, from the idea and a dynamic storyboard to a verified export."
metadata:
  version: "1.7.0"
  display_name: "local_motion_video"
---

# local_motion_video

The three mechanics below are the core of the skill. The additional modules help carry them out; they do not replace them or impose a mandatory template. The user's explicit brief, format, duration, sound and permitted resources take priority over defaults. A simple idea is enough: make staging decisions yourself and do not make the user fill in a technical questionnaire. Do not invent real product properties, prices or confirmed preferences.

By default prefer plain HTML/CSS/JavaScript, SVG/Canvas and your own controlled timeline whenever they are enough for the quality. Suitable libraries and engines are allowed when there is a real need; do not assign a framework or install dependencies up front without a benefit.

## 1. Default quality

Create lively, rich, carefully detailed animation. The camera moves continuously while the story is active: smooth acceleration and braking, a coherent path, motivated tilts, diagonals, slight rotations and fly-arounds. Show perspective depth and the relative motion of foreground, middle ground and background. A single linear zoom on a flat composition does not do this. A technical pause and the final readable frame do not need pointless motion.

Typography takes part in the action: an expressive typeface, plasticity of form, letters, words and space, not just a caption appearing. Objects have weight, inertia, material, light, contact and secondary reactions. Vary emphasis and framing scale without long hangs and without chaotic flicker; keep richness through hierarchy, not by stripping out the whole environment.

Use motion blur based on relative movement and controlled depth of field in spatial and close shots. Where needed, add radial blur for cards or deep scenes; it does not replace DOF or motion blur. Keep legibility and recognizability. By default create suitable music **and** sound design in sync with the rhythm, the actions and the style, without a required generation tool. If the brief calls for silence, there is no sound. Do not call a silent result scored. Details: [motion and sound](references/motion-and-sound.md).

Periodically tie transitions, cuts and meaningful actions to expressive accents of the actual music/SFX; these are meaningful sync points, not a mandatory cut on every beat.

## 2. Direction before implementation

Before the full build, develop a single original idea/thread and a complete dynamic storyboard. For **each scene** propose 3–5 substantially different short creative options and pick the strongest one with the whole in mind. Concise options, the chosen solution and a practical storyboard are enough; the internal reasoning is not required.

In each shot fix the semantic accent, composition and layers, the action/change of the object, the text and its movement, the camera, light/focus, the entry from the previous scene, the exit into the next, sound and rhythm. Scenes must develop the story causally. A circle, the letter O or a portal is only one possible device; do not repeat them automatically. You may combine 2–3 devices if they form one coherent action. Before an expensive build, test the main technical or artistic risk with a short trial. Details: [storyboard](references/storyboard.md).

## 3. Mandatory iteration after the first build

Treat the first build as an internal unfinished draft by default and do not hand it over as final. Watch the whole video, every scene and the transitions; with sound, listen to the music, the SFX and the full mix. Check meaning, dull holds, pacing, camera, legibility, form, artifacts, joins and sync. Fix the causes you find, then re-check the changed parts and the whole. Do not claim verified effectiveness of the skill from the presence of instructions or one good frame.

By default deliver a finished **MP4: 1920×1080, 60 fps, H.264, yuv420p, AAC audio**, unless the user asked for no sound. Also keep HTML/JS and other editable sources; 4K on request, and explicit brief parameters override the defaults. An HTML preview does not replace the finished video.

Also check the **final decoded export**, its start, its end, the scene boundaries and the technical parameters. Code, a contact sheet and a frame counter do not replace perceiving the motion and sound. If a needed tool is missing, honestly name the specific unverified property and deliver the available artifact with the matching status, without calling it verified. Finish after fixing significant defects and meeting the brief's criteria; optional matters of taste do not call for endless rework. Details: [review and export](references/review-and-export.md).

### Additional modules: only when the task needs them

- Video or several references: [analysis and combination](references/video-references.md).
- Image generation and editing: local ComfyUI Desktop through the `comfyui-local` MCP, [connection and templates](references/comfyui-local.md); cloud fallbacks: [image sources](references/image-providers.md).
- Image series, a character, alpha: [keeping identity](references/image-continuity.md).
- Ready-made 3D models, materials, joints: [3D resources](references/models-3d.md).
- Product interface animation, cursor and states: [SaaS/UI motion](references/saas-ui-motion.md).
- Agreed styles and verified sources: [registry](references/styles-and-sources.md). The six chosen parts of the training demo apply only to that demo; for other videos choose the language from their brief.
- Style data (palette, timing, prompt text): [styles](styles/). Choose a file by the brief and apply only that one; do not use a style by default.

## Attribution

Adapted from the `vizavi_motion` skill v1.6.1 from the lesson "Motion graphics with Claude" by VIZAVI Academy (https://vizavi.academy/lesson-motion/, (c) 2024-2026 VIZAVI ACADEMY, author Oleg). The original page states no license; rights to the original belong to its author.
