# Motion, optics, typography and sound

Apply it according to the chosen storyboard. The goal is the quality from core mechanic 1, not a simultaneous demonstration of every tool.

## Camera and depth

Separate path, speed, orientation, target, FOV and focus. Design a long coherent trajectory with waves of speed; do not stitch together identical ease-in-out moves with zero speed at every accent. At joins check position, direction, on-screen speed and acceleration. In the readable phase of an active scene a big move turns into a calm arc/drift. Following the hero is compatible with noticeable parallax of the surroundings. A meaningful editing cut does not need a continuous world coordinate between different locations.

Foreground, middle ground and background differ in scale, relative motion, overlaps and perspective. Protect the silhouette and the text from accidental overlap. Attach a label next to a moving 3D object to the projection of its anchor, and keep the frame margins without jitter and lag.

## Optics and material

- Motion blur reflects the relative on-screen motion over the exposure. With a followed sharp hero the background may smear. Sub-frame sampling or a suitable renderer are means, not proof of the effect. On braking the smear fades.
- DOF isolates the chosen depth. When approaching, the focus follows the meaningful detail without accidental defocus. The near and far layers may drift out of focus; text and the hero stay recognizable. In a flat UI do not create artificial illegibility just to tick a box.
- Radial/zoom blur is a separate stylized accent, suitable for depth or fast cards. Do not pass it off as depth of field or temporal smear. Do not apply maximum blur to the whole video.
- Form reads through geometry, light, normals, thickness, contact shadow and overlaps. A highlight, grain and particles do not fix a wrong construction. Texture and shadow must follow the object and the light.

## Typography and rhythm

Pick an expressive available typeface or an agreed pair; check the specific glyphs, Cyrillic, weight, line breaks and whether the file may be used. If external fonts are forbidden, use permitted system fonts or your own geometry. First design the readable final layout, then the action of letters/words: assembly, change of width, masks, spatial relations, interaction with an object. The effect must have a meaningful role.

Combine preparation, action, contact, reaction and decay with different masses and curves. One main accent allows agreed secondary layers. If everything competes for attention, change phase, scale, depth and contrast. Do not rescue the pacing by removing required elements or by speeding up to illegibility. Avoid repeated flashes as a substitute for energy.

## Music and sound design

Unless the user set a silent mode, music and SFX are part of the staging from the start. Choose the way of obtaining them by the permitted means and the task: the musical character and the result matter, not a specific service or synthesizer. The music must have a suitable motif/groove, development, contrast and an ending; a set of whooshes and hits does not replace a composition. Tie SFX to motion, contact, material and transitions, and do not add them at random.

Drive sound and picture from the same events. After a speed ramp recompute the actual moment of the accent; do not unintentionally change the whole musical tempo/pitch. Listen to the full mix and the needed layers; check balance, clipping, clicks, sync and the tail. Technical metrics do not prove musical quality. If audio was not created or not listened to, state those statuses distinctly.

### Editing on expressive accents

Take musical points into account already when planning sound and animation: a highlighted note, a hit, a change of phrase or harmony, a pause or the return of the rhythm can support a cut, a scene reveal, a change of angle, a contact or the end of a movement. This is a periodic meaningful device, not a requirement to cut on every beat. A piano note is a possible example of an accent, not a required instrument or genre.

After choosing/creating the **actual audio track**, mark the timecodes of the noticeable accents and of the matching visual events. For the chosen points fix the perceived peak/onset of the accent, the target of the visual action and the nearest suitable frame: `frame / fps`. Account for the real audio start/offset and editing shifts. The same BPM, a computed grid or the start of a sound-effect file is not enough: the musical peak, the attack and the visual climax can be elsewhere. Check them by ear and in motion with frame accuracy, not by a waveform alone.

If the match does not work, gently adjust the shot duration, the trajectory, the timing of the reveal/landing or the arrangement within the brief. Do not create unnatural speed and do not spoil the tempo/intelligibility of speech for the sake of a grid. Meaningful story events, reading of the text, voice and an explicit absence of music in the brief matter more than mechanically hitting a beat; in silent mode the musical tie does not apply.

Coordinate SFX with the musical gesture: a sound can support, complement or leave room for the accent. Do not layer the same whoosh on every transition and do not duplicate every musical hit with an effect. After replacing/trimming the track or after a speed ramp update the accent map. Check the chosen sync points and the final mix together with the video; do not claim perfect sync without such a check.
