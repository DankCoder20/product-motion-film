---
name: product-motion-film
description: Create or refine editable, reference-led product launch films in Remotion from product docs, brand assets, and video/audio inspiration. Covers motion art direction, substantiated copy, supplied-stem editing or original sound design, and rendered delivery. Use for a complete product animation or scoped revision, not a generic website build or unrelated video summary.
---

# Product Motion Film

Turn the product's story into one dominant visual idea at a time. Typography, geometry and sound carry the explanation. Deliver working source and actual rendered media when requested. A plan, contact sheet or audio meter reading alone is not a finished film.

## Establish the task

Select the mode from the latest request and retain accepted choices:

- **Create:** develop a film from product docs and creative references.
- **Refine:** edit the existing implementation; preserve approved scenes, runtime and assets outside the requested changes.
- **Audio only:** lock picture; edit against authored visual cues. Verify that the selected MP4 is the user's intended picture version before muxing.
- **Analysis only:** inspect and report; do not turn this into an unsolicited redesign.

Locate files before asking for uploads. Inspect the project root, named folders and accessible assets. A chat attachment is not necessarily available on disk. Record missing references and continue independent work; ask only when a material decision is blocked.

Create a project-local `production/` record or reuse its equivalent:

1. `brief.json`: deliverables, dimensions, FPS, frame count, brand tokens, asset paths, locked scenes, reference intent and audio mode.
2. `claims.json`: wording, source location, qualifications and verification status for factual claims.
3. `timeline.json`: primary scenes as half-open frame ranges, dominant idea, connecting transformation and authored sound cues.
4. `asset-manifest.json`: provenance, licensing, hashes, fonts and logos.

Use [the brief example](examples/brief.json) for structure, not creative content. Do not silently impose 31.2 seconds, 30 FPS, vertical framing, green branding or a product-specific slogan. Propose missing format choices based on the destination.

## Use available skills and tools

Discover capabilities rather than guessing tool names or paths. Read relevant installed Remotion skills:

| Work | Skill |
|---|---|
| Architecture and conventions | `remotion-best-practices` |
| New composition/project | `remotion-create` |
| Frame animation, text, SVG and audio | `remotion-markup` |
| Editable scene/timeline organization | `remotion-interactivity` |
| Preview and export | `remotion-studio`, `remotion-render` |
| Version-specific APIs | `remotion-docs` |
| Captions when needed | `remotion-captions` |

Read actual installed entry points. If a link is stale, locate the sibling skill; never invent its contents. If unavailable, use official documentation and report the missing dependency. Keep Remotion packages version-compatible. An explicit complete-film/MP4 request authorizes preview and final rendering; do not repeatedly ask for already-authorized work.

FFmpeg/ffprobe provide media measurements. Earshot provides model-based listening evidence when available. Openverse and supplied sound libraries are optional sourcing tools; usable stems do not require a new library. Read [tool setup](references/tools.md) when capabilities are missing. Invoking this skill does not by itself authorize large installations, global reconfiguration or paid generation.

## Study, direct, implement, review

### Establish evidence first

Read [reference and product analysis](references/preproduction.md). Inspect reference media, current rendered media and active code. Extract overview frames plus closely spaced frames around transformations. Distinguish measured timings from estimated curves; an MP4 cannot reveal exact source spring constants or editable geometry.

Inspect real website theme tokens, font files and logos. Product docs determine the claims and narrative; the creative reference supplies motion principles, not its branding, copy or unsupported claims.

### Present a scene map, then continue authorized work

Show a compact frame allocation, recurring motif, transitions and audio plan before editing. This is a progress update, not an automatic approval gate. Pause only when the user requested a gate or an unresolved input materially blocks progress.

Default to bold readable typography, purposeful negative space and continuous transformations. Vary anticipation, hold, release and settlement. Represent a product mechanism with coherent visual metaphors rather than many miniature interfaces. Use literal UI when it is the chosen subject, not as the fallback for every concept.

Do not import effects just to add density. There is no fixed requirement for seven cards, five layers, scissors, flashes, dots or a music genre. The latest direction and approved work take precedence over discarded experiments.

### Validate the opening

Read [motion implementation](references/motion.md). For a new art direction, implement and render a coherent 5–10-second opening at delivery dimensions/FPS (or a shorter meaningful opening for a short film). Inspect actual motion and sound. Fix readability, clipping, continuity and pacing before extending the film. Do not require user approval for every internal check unless requested.

For a narrow revision, test the changed scope and its handoffs; do not rebuild an approved opening.

### Complete animation and sound together

Read [audio workflow](references/audio.md) before sourcing or editing sound. Select reference-only, supplied-stem, original-score or existing-approved-mix mode explicitly. Prefer approved sounds over replacement synthesis. Align important sounds to actual contacts and settlements; leave some motion silent.

Keep sources immutable and frame evaluation deterministic. Record source times, destination frames, gains and processing. Preserve shared stem alignment and relative balance unless a change is justified.

### Render and deliver

Read [delivery checks](references/delivery.md). Render the complete MP4, verify actual streams/frame count, inspect full playback and transition windows, and analyze encoded audio. Iterate on observed failures. Passing compilation or loudness checks does not certify visual or musical quality.

Deliver final MP4, editable source, opening preview for a reconstruction, audio-only mix/edited stems when changed, and checks plus remaining limitations. Separate direct observations, measurements, model estimates and unavailable perception. Never claim human listening from waveform analysis or audio playback alone.

## Portable helpers

`python <skill>/scripts/film_audit.py media FILE... --out report.json` probes streams and hashes inputs. Add `--count-frames` for final video frame counting.

`python <skill>/scripts/film_audit.py timeline timeline.json` checks primary-scene coverage, rational FPS, bounds and cue placement. It does not judge creative quality or validate product claims.

Keep production media and secrets outside this package. Publishing, messaging a team or pushing a repository is not a side effect of making a film.
