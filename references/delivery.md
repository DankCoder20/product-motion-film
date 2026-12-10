# Delivery evidence

Validate frame allocation, fonts, assets and composition settings. Run appropriate project type/lint checks and a meaningful preview. Keep versioned exports and record source state/render command. Do not overwrite the only approved copy.

## Actual output checks

1. Probe resolution, rational FPS, decoded frame count, audio streams and duration. Distinguish packet padding from extra picture frames.
2. Decode the complete MP4 for corruption; a container probe alone is insufficient.
3. Inspect contact sheets, dense transition frames and normal-speed playback. Check clipped type, wrong fonts, missing assets, blank intervals, reading holds, qualifiers and final resolution. Intentional black backgrounds are not errors.
4. Check encoded loudness, true peak, clipping, abrupt edits, unintended silence, tail and authored cue offsets. Repeat after material mix changes. Model labels are not direct listening observations.
5. Verify locked-picture stream hashes for audio-only work. If re-encoding was needed, compare frames and disclose it.
6. Confirm the editable composition uses the delivered mix, not a stale preview. Keep stems, edit maps and rebuild instructions.

Complete the requested runtime. A partial preview is not the final MP4. State any unavailable check rather than claiming full verification.

Deliver final video, source location, opening preview when applicable, audio-only mix/stems, changes, checks and remaining limits. Include claim and asset provenance. Human taste approval is distinct from technical/model results.

For open-source distribution include only skill-owned instructions/helpers and generic examples. Exclude reference recordings, separated stems, product docs, customer screenshots, brand assets/fonts, credentials, machine paths and caches unless independently authorized for redistribution. External dependencies keep their own licenses.
