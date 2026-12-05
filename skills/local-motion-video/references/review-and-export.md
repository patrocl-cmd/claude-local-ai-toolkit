# Iteration, review and export

This is the working check for mechanic 3, not a quality certificate based on the presence of code.

## After the first build

The first result is an internal unfinished draft. Watch the whole video at normal speed, then go through each scene and join one by one. If there is sound, listen to the full mix and the separate layers you need. Write down significant remarks in the form: **interval → observation → cause → specific fix → re-check**. Do not imitate rework just to reach a number of iterations; if no defects were found, record what exactly was checked.

Check:

- whether the idea and the causal thread come across, whether the hero is recognizable, whether there is development instead of a dull hang;
- whether the camera, framing scale, perspective and layers guide attention; whether the speeds and joins are soft;
- whether the typography performs an action, whether the required words can be read without a pause;
- whether form, light, shadows, material, identity and contact are kept; whether there are artifacts, accidental crops or layer conflicts;
- whether blur and focus match the motion/depth without hiding what is needed;
- whether the music and SFX support the style, the rhythm and the events; whether there is desync, clicks or a cut-off;
- whether the format, duration, fps, silent/offline mode and other explicit requirements are met.

Fix the significant causes, re-watch the changed places together with the neighboring phases, and then the whole video again. After a simplification compare with the brief: "cleaner" cannot be accepted if the needed characters, text, environment or actions have disappeared. Finish when the required parts are done and checked, the significant defects are fixed, and what remains is matters of taste outside the necessary rework.

## Implementation and the finished MP4 by default

When the task can be solved well with plain HTML/CSS/JavaScript, SVG/Canvas and your own controlled timeline, prefer that simple path. Do not require Remotion, Hyperframes or another framework up front and do not install dependencies by template. This is a preference, not a ban: Three.js, Remotion, Lottie, audio libraries and other suitable tools are acceptable when there is a real need. Choose by the quality of the result, the needed capabilities, the available environment and the cost of complexity; do not promise that vanilla is always better.

The Web Audio API is a built-in browser API, not a synonym for an audio.js library. A music generator or synthesizer is not fixed: use a suitable permitted method, and sound libraries when they are really needed. Do not rebuild an existing project or a stack the user explicitly chose for the sake of this preference.

The standard deliverable is a finished MP4 with video at **1920×1080, steady 60 fps, H.264 and compatible yuv420p**, with **AAC** sound, unless the user asked for silent. Keep HTML/JS and the other editable sources as an additional result. Make 4K on request; the explicit size, fps, duration, codec or absence of sound from the brief take priority. Do not call a file 4K/60 fps or a finished MP4 if the actual file is different.

A reliable export path without a mandatory framework:

1. Fix controlled time and the frame grid. Render **all** frames reproducibly by time `i / fps`, including complex phases and transitions; check the completeness and the order of the sequence. If another engine is used, ensure the same reproducibility, not a recording of random realtime playback with gaps.
2. Prepare and mix the music, SFX and speech (when present) into a real exportable track. Account for the start, offsets, accents and ending on the common timeline. A Web Audio real-time preview does not by itself guarantee that sound is in the MP4: get a usable audio file/buffer through an available offline render, a recording or an equivalent reliable way, and check its actual content.
3. Assemble the frames and the full audio mix through FFmpeg into an MP4, or use an equivalent reliable pipeline. Keep the set frame rate and timing. When muxing, explicitly account for the needed video and audio streams: do not lose speech, music or SFX and do not substitute a single effect for the full mix. In silent mode do not add sound on your own.
4. Agree the start and the final tails with the brief before the mux. Do not cut the last scene, the speech or the end of the music for the sake of mechanically matching durations, and do not lengthen the video with an accidental audio tail. Do not apply `-shortest` blindly if the shorter stream would cut an intended ending.
5. Check the **finished decoded MP4**: the real codec/pixel format, the resolution, steady fps and timestamps, the frame count and the exact duration, AAC/presence of the needed audio, A/V sync, the start, the end and the scene boundaries. Watch and listen to the final mix together with the video; the source preview does not prove a successful audio export.

If the environment really does not allow rendering, encoding/FFmpeg or an equivalent, or delivering the file, report the specific blocker, the parts done and the actual format. Keep and hand over the sources and the available reproduction/export instructions; do not pass off HTML as a finished video. This is an exception for confirmed unavailability, not an ordinary shortcut in place of the mandatory MP4. Do not install an unavailable framework automatically to get around the limitation.

## Check the delivered result

After encoding, open and decode the final export and check its motion and sound, not just the HTML or the source PNG/WAV. Check the start/end, the neighboring frames before and after each scene boundary, the readable holds and the fastest phases. A contact sheet helps judge compositions, a dense sequence a specific join, full playback the rhythm and smoothness, listening the sound. These pieces of evidence are not interchangeable.

If musical sync is used, compare the chosen transitions/actions with the timecodes of the perceived accents of the **real track** and with the frames of the decoded export, including the audio offset after the mux. Watch and listen to them at speed, then check the full mix together with the video: no shift, no obtrusive repetition of SFX, no loss of meaning/reading/speech for the sake of a beat. A numerical match of marks is not proof of perfect sync; if watching/listening is unavailable, this item stays unverified.

For exactly 20 s at 60 fps, 1200 frames are expected on the grid 0..1199/60; the endpoint renderAt(20) is not an additional video frame. 20 seconds here is an example of the count, not a fixed duration for all videos. The default 60 fps is changed by an explicit brief. Separately distinguish the presence of an audio stream from the quality of the sound: a silent stream does not get a PASS as a sound result, and the presence of AAC alone does not confirm audible music/speech and their balance.

For a controlled timeline, repeat a frame after a cold seek, a rewind and a jump from another place. An analytic state, a bake or a reproducible replay is needed for simulations and accumulative effects; a single random seed is not enough. Compare the source and the final file by hashes if a version must be preserved. Do not call an earlier shortfall "without the skill" if the skill was applied.

## Honest statuses

Distinguish: **implemented**, **verified by running**, **seen in frames**, **verified in motion**, **listened to**. Something unchecked does not get a PASS from parameters or a general impression. If a tool is unavailable, name the specific check not done and the reason; show the available artifact with the matching label, without passing it off as having passed artistic acceptance. Do not invent a viewing, a run or the effectiveness of the skill.

If the required quality really cannot be met in the available conditions, report the exact blocker and the finished parts. Do not hide it after a statement of readiness. When the outcome of an external action is uncertain, first find out the result and do not duplicate the write. Do not ask for new permission for ordinary reversible work that is already permitted.

Do not use a repeating strobe as a substitute for energy. Check risky brightness changes in the output; reduced-motion and the absence of errors do not prove formal flash safety. Do not claim compliance with a standard without the corresponding analysis.
