"""Read-only media inventory and primary timeline validation. Python 3.10+."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def integer(value):
    return isinstance(value, int) and not isinstance(value, bool)


def validate_timeline(data):
    errors = []
    if not isinstance(data, dict):
        return ["Timeline must be an object"]
    try:
        if isinstance(data.get("fps"), bool) or Fraction(str(data.get("fps"))) <= 0:
            raise ValueError()
    except (ValueError, ZeroDivisionError):
        errors.append("fps must be a positive number or rational string")
    duration = data.get("duration_frames")
    if not integer(duration) or duration <= 0:
        return errors + ["duration_frames must be a positive integer"]
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        return errors + ["scenes must be a nonempty ordered array"]
    cursor = 0
    identifiers = set()
    for index, scene in enumerate(scenes):
        if not isinstance(scene, dict):
            errors.append(f"Scene {index} must be an object")
            continue
        name = scene.get("id")
        if not isinstance(name, str) or not name or name in identifiers:
            errors.append(f"Scene {index} needs a unique nonempty id")
        else:
            identifiers.add(name)
        start, end = scene.get("start_frame"), scene.get("end_frame")
        if not integer(start) or not integer(end):
            errors.append(f"Scene {index} requires integer frame bounds")
            continue
        if start != cursor:
            errors.append(f"Scene {index} gap/overlap: expected start {cursor}, got {start}")
        if not 0 <= start < end <= duration:
            errors.append(f"Scene {index} is empty or outside the composition")
        cursor = end
    if cursor != duration:
        errors.append(f"Primary scenes end at {cursor}, expected {duration}")
    cues = data.get("cues", [])
    if not isinstance(cues, list):
        return errors + ["cues must be an array"]
    cue_ids = set()
    for index, cue in enumerate(cues):
        if not isinstance(cue, dict):
            errors.append(f"Cue {index} must be an object")
            continue
        name, frame = cue.get("id"), cue.get("frame")
        if not isinstance(name, str) or not name or name in cue_ids:
            errors.append(f"Cue {index} needs a unique nonempty id")
        else:
            cue_ids.add(name)
        if not integer(frame) or not 0 <= frame < duration:
            errors.append(f"Cue {index} must be inside [0, {duration})")
    return errors


def probe(path, count_frames=False):
    path = Path(path).resolve()
    if not path.is_file():
        raise ValueError(f"Missing file: {path}")
    command = ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json"]
    if count_frames:
        command.append("-count_frames")
    command.append(str(path))
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return {"path": str(path), "sha256": digest.hexdigest(), "probe": json.loads(result.stdout)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    media = commands.add_parser("media")
    media.add_argument("files", nargs="+")
    media.add_argument("--count-frames", action="store_true")
    media.add_argument("--out", type=Path)
    timeline = commands.add_parser("timeline")
    timeline.add_argument("file", type=Path)
    args = parser.parse_args()
    errors = []
    if args.command == "timeline":
        try:
            errors = validate_timeline(json.loads(args.file.read_text(encoding="utf-8-sig")))
        except (OSError, ValueError) as exc:
            errors = [str(exc)]
        report = {"valid": not errors, "errors": errors}
    else:
        records = []
        for file in args.files:
            try:
                records.append(probe(file, args.count_frames))
            except (OSError, ValueError, subprocess.CalledProcessError) as exc:
                message = getattr(exc, "stderr", None) or str(exc)
                errors.append({"path": file, "error": message.strip()})
        report = {"media": records, "errors": errors}
        if args.out:
            if args.out.resolve() in [Path(f).resolve() for f in args.files]:
                parser.error("Report path must not overwrite an input")
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
