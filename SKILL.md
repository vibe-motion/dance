---
name: dance
description: Direct, build, and render original music-driven motion graphics from a BGM or song. Use for beat-synced animation, 3D phone reveals, particle choreography, and experimental graphic films with match cuts. Defaults to 3:4 portrait. Skip for choreography instruction or audio-only editing.
---

# Dance

Make a finished motion graphics film that feels composed for this particular recording. Take creative ownership of art direction, animation, lighting, simulation, editing, and the final mix. Deliver a playable film unless the user specifically asks for a different stage.

## Start with the music

1. Use the user's attached BGM or specified audio path immediately. If a referenced attachment is missing, ask them to resend it. If they already chose the default, skipped the upload, or asked you to proceed without supplying music, go straight to the fallback. Honor an explicit request for silence by skipping music intake and setting timing from the visual brief.
2. Otherwise, make the first interaction a single invitation in the user's language. For example, “Upload your BGM, or choose ‘Use default’ for Fearless Funk (Slowed).” Offer upload and skip together. Give the user a chance to respond. Use the default after a skip, a reply without a track, or an unanswered optional upload prompt. In an unattended run, use the default immediately.
3. Use the bundled [Fearless Funk (Slowed) excerpt](assets/fearless-funk-slowed.mp3) by DR MØB & Chris Linton. Resolve it relative to this `SKILL.md`, independent of the user's computer and current working directory. It runs for 41.70 seconds and already starts at the intended point in the song. Its first decoded sample is time zero.

For the default only, the Python 3 helper below prints the absolute audio path. It checks the bundled file first, then a project cache. If both are unavailable, it retrieves the exact excerpt from GitHub, checks its SHA-256 digest, and caches it under `.dance/` in the film project. The complete skill works offline. Run the shell examples from the skill directory with `PROJECT` set to the absolute film project directory.

```sh
BGM="$(python3 scripts/default_bgm.py "${PROJECT:?}")"
```

If only these instructions are available, fetch the [same audio file from GitHub](https://raw.githubusercontent.com/vibe-motion/dance/3dd985bbd4295b258a067b39f4ca80ab6def46f7/assets/fearless-funk-slowed.mp3) into the project. Its SHA-256 is `0509fd78827724a0595fd99431038d023d9b72588f35fc571b78fce87e0e33b3`. If the chosen track cannot be obtained or decoded, identify the problem and ask for a working file. Preserve a supplied music choice.

## Find the edit in the recording

- Default to the full track, **3:4 portrait, 1080 x 1440, 30 fps**. Use 60 fps for especially fast motion when feasible. Honor requested excerpts, durations, frame rates, and formats. For a short test with no specified start, begin at zero. Keep audio at its original speed.
- Analyze the actual excerpt. The optional helper below needs Python 3, NumPy, and FFmpeg. Set `BGM` to the selected file. The example analyzes a 20-second test. Omit the trim flags for a full song. An equivalent local onset analysis also works.

```sh
python3 scripts/cues.py "$BGM" --start 0 --duration 20 --fps 30 -o "${PROJECT:?}/cues.json"
```

- Confirm the decoded `duration_s` covers the requested range. Each `events` entry gives clip-relative seconds, a zero-based frame, relative attack strength, and the dominant frequency band. Compare peaks with the half-second `rms_dbfs` envelope to find breaks and changes in density. Treat a null `grid` or `phase_s` as uncertainty.
- Find the pulse, syncopation, rests, timbre changes, and phrase boundaries. Check estimated tempo against the attacks, including half-time or double-time readings. Use the recorded transients for impact frames. A uniform grid can drift. Leave quieter beats unmarked.
- Draft a short cue sheet in the working project. For each phrase record its frame range, musical trigger, dominant composition, motion, and the specific shape or movement that crosses into the next shot. Use one timeline. For local time `t`, land the action at `round(t * fps)`. Start anticipation earlier and let the response decay afterward.
- Give different musical layers different jobs. A bass hit can stop the camera, a snare can split geometry, and a high tick can run a specular glint down one edge. Let sustained notes carry long moves. Reserve the greatest change of scale or material for a structural payoff.

## Direct one visual world

Before building, choose a visual premise that can be expressed in a sentence, a recurring silhouette, a material palette, and a rule for how motion propagates. Compose a striking first frame, a moment of stillness, a surprise, and a resolved final image. The last shot should change how the opening motif reads. Vary shot length, scale, density, and negative space. Avoid unsolicited copy, fake branding, debug overlays, and decorative interface clutter.

Read [the effects and transitions library](references/effects.md) when choosing techniques. Pick a small, complementary set that serves the track. Under the default brief give **both** of these a clear moment on screen, plus a signature effect of your own choosing. Adapt to explicit user direction.

- **An iOS-inspired 3D iPhone reveal.** Model a rounded, thin solid with beveled rails, layered glass, camera hardware, and an animated screen locked to the device. Choreograph an actual perspective move from macro detail to a readable three-quarter silhouette. Use sliding strip reflections, foreshortening, occlusion, and side thickness to sell the turn. Give the screen or lens a role in the next shot.
- **A directed particle swarm.** Make a mass with a readable silhouette and a change of state. Emit from a specific surface or contour, advect with a coherent force field, then gather into another form. Keep stable particle identities, depth cues, and intentional negative space. Seed randomness for repeatable renders.

Explore optics, signed-distance fields, generative type, cloth, fluids, instanced geometry, procedural surfaces, or graphic print techniques. Change the visual language deliberately. If several effects compete for attention, remove a layer and strengthen the main gesture.

## Design the joins before polishing the shots

- Prefer a continuous handoff. Track the outgoing feature's screen position, size, direction, and speed. Start the incoming feature from that state. Examples include a lens rim opening into a vortex, a reflected strip unfolding into a ribbon, or screen pixels lifting into a swarm. Animate through the boundary so the movement has a cause.
- On a strong accent, a short montage of clean hard cuts can be more musical. Keep a visual rhyme across each cut whenever possible. For example, register a camera ring, a sun, and a circular gap in a crowd of particles at the same center and apparent diameter. Let material, scale context, or lighting jump on the beat. Compare adjacent frames with an overlay.
- Use varied timing curves, anticipation, follow-through, stagger, and a controlled settle. Keep camera inertia consistent through a move. Avoid a string of equal-length spins, opacity dissolves, or flashes that conceal disconnected shots.

## Build, screen, and finish

1. Use a renderer suited to the idea, such as Blender, WebGL with Three.js, or a custom GPU shader pipeline. Use real depth, perspective, lighting, and visibility for 3D subjects. Animate from deterministic frame time. Cache costly simulations and render to the selected frame count independently of playback speed.
2. Prototype the opening, the most ambitious frame, and the hardest transition first. Check them at the intended aspect ratio and viewing size. Refine silhouette, contrast, materials, and the path of the viewer's eye. Preview the edit with sound before committing to an expensive render.
3. Render clean antialiased edges, directional motion blur where useful, controlled highlights, and detail that survives compression. Mux the same audio range used for the cues. Select the audio stream explicitly so embedded album art cannot become the video. Measure true peak and allow headroom for encoding with a constant gain adjustment if needed. Default to H.264 MP4, yuv420p, AAC stereo, and fast start.
4. Inspect the encoded movie. Check dimensions, frame count, duration, audible audio, start offset, and sync near the beginning, middle, and end. Step through every transition, including both sides of hard cuts. Check for clipping, temporal noise, framing errors, dropped frames, and a weak final hold. Repair and rerender any failed section.
5. Return the film, its duration and format, the music selection, and a brief account of the main visual handoffs. Keep editable sources and cue data in the project. Keep user uploads, project caches, and renders out of public repositories unless explicitly requested.

For a visual check, run the optional helper below with FFmpeg and Pillow. Replace the example numbers with the first **zero-based frame of each new shot** in the rendered movie. View the PNG. Each row shows the outgoing frame, their 50% overlay, and the incoming frame. Double edges in the overlay help distinguish purposeful motion from a misplaced anchor.

```sh
python3 scripts/seams.py "${PROJECT:?}/film.mp4" 120 245 369 -o "$PROJECT/seams.png"
```
