# SaaS/UI motion: product interface animation

A conditional module inside `local_motion_video`, not a separate installable skill. Apply it to a demonstration of a product or an interface, or to the matching parts of the training demo. Here SaaS/UI motion is a short name for staging an interface, not a claim that the SaaS business model dictates a strict artistic style.

## Origin and limits

Adapted from the user's archives `higgsfield-motion-saas.skill` and `higgsfield-motion.skill`, handed over on 2026-10-15; both files were received and read for this edition. This is not a claim of official authorship by Higgsfield. Reference points inside the sources: `higgsfield-motion/references/production-lessons.md`, lines 318–325 and 351–375; `higgsfield-motion-saas/references/client-taste.md`, line 63; `higgsfield-motion-saas/references/transitions.md`, lines 45–68 and 95–100; `higgsfield-motion-saas/references/techniques.md`.

`techniques.md` names the MahdiEdits lessons "Top 3 Most Used SaaS Video Transitions", "Overlapping Keyframes" and "Overlapping Keyframes in 3D", but their public URLs are not confirmed. The measurement/viewing statuses stated in the archive belong to its author and were not independently checked here. We carry over principles, not other people's implementations, brand palette, project tastes, mandatory duration, BPM, engine or tool installation. The rules for the spatial modes and the training demo below are supplemented by the user's current assignment.

## Action and result

For each episode choose a clear task: select an element, change a setting, drag a card, rearrange a panel, start a process or show a result. Show one plausible application with consistent data and states, not an independent decorative card under a new heading in each scene. Keep the hierarchy of cards/panels/buttons, and the same radii, shadows and line widths. In one action highlight a few main controls (the source gives 1–3 as a guide, not a universal quota). Do not pass off demonstration data as real properties or metrics of an existing service.

The cursor leads the action: hover → reaction of the target → press/grab → change → readable result. It must not fly at random over a passive screen. A hit is determined by the arrow tip/hotspot, not the center of the sprite. Before a click give a short readable hover, after it a visible causal change of state. The cursor stays sharp and fully visible during the press and does not cover the button label, the result or readable numbers.

The states of a button and of an object are causally linked: hover, pressed/dragging, processing, success/selected or another meaningful set. Do not show success before the process is complete. A chart, a percentage and any other indicator of one operation share a common progress. Do not pass off a wait shortened in editing as the real speed of the product: if needed, mark the shortening/demonstration nature.

On drag fix the grab point and the relative cursor–object offset: the card lifts and follows along an arc, the destination zone lights up, on drop the card softly shrinks and settles into the slot. Follow/lag can convey weight and inertia but must not look like a lost grip: the main object stays controllable, lags or catches up for a reason, and the neighbors react after the event. Drop, snap and residual decay end in a stable clear layout. Do not apply the same spring to all layers.

Choose durations and amplitudes by the pace, the frame size and the reading window. The original `client-taste.md` has a preset for cursor movement of 0.6–0.9 s along a small arc, a slight squash on click and recovery afterwards, with entry/exit beyond the frame. This is an example of a setting, not a universal norm; entry/exit beyond the edges is compatible with the requirement of full visibility at the moment of the click. Do not carry numeric presets over mechanically to every scene.

Show a few functional micro-reactions: highlight of the target, a change of state, a response of the neighboring card, the opening of a panel. They support the main meaning and do not compete with it. Motivate the move to a detail with an action; text gets reading time. Tie separate expressive cuts, reveals and ends of movement to real musical/SFX accents according to the [motion and sound module](motion-and-sound.md), not to every beat.

When handing an object between scenes, match its on-screen position, size and state; do not leave a double or a ghostly remainder. The result emerges from the element that caused it, and cards part along soft arcs. In a morph change the real sizes of the shape/layout; do not stretch the whole UI together with text and radii. Keep the identity of the interface in the move from a flat view to a spatial one.

The camera helps the action: it may follow the caret, approach a click, pull back for the result or walk around spread-out layers. A close-up lets you read a detail, a wide shot lets you understand the context of the application. Choose a meaningful camera gesture, and do not perform all these moves in every episode.

## One interface in 2D, 2.5D and 3D

| Mode | What must really change |
|---|---|
| 2D + SaaS/UI | Flat panels, cards, buttons and content. Volume is not imitated by an accidental thickness; the cursor action and the change of state remain the center of meaning. |
| 2.5D + SaaS/UI | The same flat panels spread apart in depth. The camera reveals the relative placement, perspective, overlaps and parallax. The panels do not acquire real side faces or extrusion. |
| 3D + SaaS/UI | Recognizable objects get real geometric thickness, an edge and side surfaces. The volume is confirmed by light, normals, shadows and a spatial walk-around/fly-through, not just by scale or a drop shadow. |

For the chosen training demo carry the same object IDs, compositional anchors, colors, content and result of the operation across the last three parts. The viewer must see the change of the spatial model of one interface. This is a condition of this demo, not a ban on changing the interface in another brief.

## Coordinates and reproducibility

Explicitly separate world-space UI from screen-space overlay. If the cursor works with an object in the world, compute its screen point from the current projection of the anchor, taking into account the camera, viewport, aspect ratio and window scale. If the cursor is entirely on screen, the target is also checked in the same screen system. Do not mix CSS pixels, video frame coordinates and world units without conversion.

The on-screen label of a demo part keeps its position and styling while the camera moves. Labels next to world-space objects may follow their projection; check the margins, overlap, depth and leaving the camera. A volumetric panel must not accidentally cover a cursor that by the staging is an overlay, or cross the required text.

For a reproducible video animate the cursor, the grab, the states and the delays with one controlled timeline. Real user input is not needed for playback. Compute the states by time or by a reproducible bake/replay, including rewinding; do not leave a dependence on the previous mouse event or on the number of frames already played. Full functional QA of rapid repeated clicks, resize and reduced motion is needed if a live application is created; do not turn an ordinary video demo into the development of an interactive product.

## Check

Check at speed and at the joins: clarity of the action, accuracy of the grab, completion of the drop, sync of progress/states, the same identity of the interface where it is set, distinguishability of the three spatial modes, projection during camera movement and rewind, legibility of the overlay. Then check the final decoded export together with the sound. The presence of a cursor, translateZ or an extrusion parameter in the code does not prove the visual result was achieved.
