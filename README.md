# Product Motion Film

A reusable agent skill for creating and refining reference-led product films with editable Remotion source, synchronized sound and inspected video exports.

Provide product documentation, brand assets and creative references. The skill studies those inputs, develops a claim-supported story, validates an opening render, completes the animation and audio, and checks the final encoded MP4. It also supports focused revisions and audio-only work with locked picture.

## Demo Â· Monk CI

[![Animated preview of the Monk CI film showing Docker layers being saved and reused](monk-ci-preview.gif)](https://raw.githubusercontent.com/DankCoder20/product-motion-film/5f3c8f0609f00d6248c3982d256be32fff68c73e/monk-ci.mp4)

[Download the full film with sound (MP4)](https://raw.githubusercontent.com/DankCoder20/product-motion-film/5f3c8f0609f00d6248c3982d256be32fff68c73e/monk-ci.mp4) Â· 31.2 seconds Â· 1080 Ã— 1920 Â· 30 fps

The preview shows how the film explains Docker caching. The unchanged layers stay in place while the changed layer rebuilds. The full film pairs the animation with a soundtrack edited from supplied stems.

## Install

Install from GitHub with the skills CLI:

```sh
npx skills add DankCoder20/product-motion-film
```

Or install manually:

Copy this complete directory to your agent's skills folder. For Codex, use `~/.codex/skills/product-motion-film/` and start a new chat if the skill is not discovered. Keep `SKILL.md`, `references/`, `scripts/` and `examples/` together.

Install the relevant official [Remotion skills](https://github.com/remotion-dev/skills) using their documented installation instructions. An existing Remotion project can be reused; creating a new one also needs Node.js and the compatible Remotion packages. Rendering and media inspection require the applicable renderer and FFmpeg/ffprobe. The optional audit helper requires Python 3.10+.

[Earshot](https://github.com/Leonxlnx/earshot) is an optional local audio-analysis dependency. [Openverse](https://docs.openverse.org/) is optional for licensed asset discovery. Supplied, usable stems do not require searching for replacement sounds. See [tool setup](references/tools.md). No external service keys or model weights are included.

## Use

```text
Use $product-motion-film. My product docs are in docs/product/,
the brand assets are in public/brand/, and the video and audio
inspiration are in assets/reference/. Create a 30-second vertical
product film with editable Remotion source and a final MP4.
Study the references first, validate the opening render, then
complete the film. Use only supported product claims.
```

For an existing project:

```text
Use $product-motion-film in audio-only mode. Lock picture to
out/approved-picture.mp4. Use the supplied stems in assets/stems/,
preserving their sound and shared alignment. Retiming and mixing
are allowed; do not redesign the visuals or generate replacement music.
Deliver the revised MP4, editable cue map and audio-only mix.
```

Specify your desired aspect ratio, duration, output resolution, references, audio usage and anything that must remain unchanged. The examples are structures, not mandatory creative templates. Reference-only audio is analyzed for direction; it is not automatically reused in the output.

## Checks

```sh
python scripts/film_audit.py timeline examples/timeline.json
python scripts/film_audit.py media path/to/final.mp4 --count-frames --out media-report.json
python -m unittest discover -s tests
```

Timeline validation checks contiguous primary scenes using `[start_frame, end_frame)` ranges, rational FPS and cue bounds. Overlays can overlap visually but should not be included as primary scenes. Media inventory reads files through ffprobe and records SHA-256 hashes. Neither helper evaluates artistry, licensing or factual accuracy. Full perceptual review remains part of the workflow, and unavailable listening/viewing capabilities must be disclosed.

## Package and rights

The original instructions, examples and helpers in this package are MIT licensed. Third-party tools retain their own licenses and terms, including any Remotion licensing obligations. No third-party skill code is bundled. The Monk CI demo, preview, branding and soundtrack are excluded from the MIT license. The source recordings and private product documents are not distributed.

Before sharing a resulting project, review its asset manifest and exclude material that cannot be redistributed. Public accessibility of a reference or catalog item is not permission to republish it.

Contributions should keep the workflow product-neutral, preserve scoped edits, add reproducible helper checks, and distinguish measurements from subjective or model-based judgments. Do not commit production assets or credentials.
