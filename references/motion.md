# Editable motion

Reuse the existing architecture. Add primitives for repeated jobs—masked text, a shared motif, camera transforms, particle fields or audio envelopes—not an unnecessary framework.

## Frame discipline

- Register the requested ID, dimensions, FPS and integer duration. Primary scenes use `[start,end)`; transition/overlay overlap is intentional and separate.
- Choose global versus local frames per component; document conversions. Sound cues use global frames, source trims use source seconds/samples.
- Use frame-based interpolation/springs, not wall-clock timers or CSS animations. Seed randomness. Seeking a frame must match sequential rendering.
- Tune anticipation, hold, release and settlement separately. Avoid one universal spring or repeated scale pulses.
- Persist an element across a handoff when its identity connects the scenes. A match cut must actually share geometry or position.

## Typography and hierarchy

One dominant object/phrase per moment; detail supports it. Do not fill negative space with tiny UI cards unless that is the brief. Density should communicate scale or parallelism, not decoration.

Load actual brand fonts and wait for them before rendering. Inspect glyph bounds at delivery resolution, including overshoot and descenders. Match product-name spacing/case. Avoid fallback font differences between Studio and export.

Use deterministic SVG/path groups or canvas for large particle fields rather than thousands of expensive DOM nodes. Communicate growth through movement, repetition and camera scale instead of a prolonged slideshow of numbers.

Test code lines and offer qualifiers at normal speed in a phone-sized view. A settled label needs a reading hold before its exit. Preserve requested holds when changing unrelated scenes.

## Opening validation

Render the opening and its next-scene handoff. Inspect normal playback, then transition frames: first-frame strength, reading order, motif continuity, intentional stillness, clipping, particles, camera continuity and audio weight. Source code or one still cannot validate motion. Disclose unavailable playback inspection rather than inventing approval.

## Refinements and locked picture

Version outputs instead of destructive resets. Identify the requested time range/properties and preserve unrelated choreography.

For audio-only work, explicitly map streams and copy the locked picture stream when compatible. Compare video stream hashes. Confirm that the source export represents the approved current picture; an old MP4 with the right name is not enough. If visuals changed, render them again. If re-encoding is necessary, disclose it and compare frames instead of claiming byte identity.
