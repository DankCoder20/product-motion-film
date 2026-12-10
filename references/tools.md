# Portable tool setup

This skill orchestrates installed tools; it does not bundle third-party skills, media, models or a music service. Discover actual capabilities and use the installed version's documentation.

## Remotion

Skills: https://github.com/remotion-dev/skills

Docs: https://www.remotion.dev/docs/

Use the host skill installer or the official repository instructions. Read actual installed paths. Follow remotion-create for new projects; preserve an existing project's architecture and version when refining. Do not mix package versions to obtain one API.

## Earshot

Project: https://github.com/Leonxlnx/earshot

Follow its current Git installation instructions; the bare PyPI name may refer to a different package. Listening/MCP support are optional extras. Use an isolated environment and record the revision. Check disk space before multi-gigabyte dependencies/models; choose portable cache paths, not a previous developer's drive letters.

Register the appropriate Python executable with `-m earshot mcp` through the host's supported configuration. Set supported cache/thread variables and adequate startup/inference timeouts. Verify handshake and inference separately: tool listing does not prove model availability. Core listening needs no cloud LLM key.

## Openverse and sample catalogs

API/docs: https://api.openverse.org/v1/ and https://docs.openverse.org/

Prefer a connected Openverse tool. Otherwise use the documented API; a global custom MCP server is not mandatory. Observe current auth/rate limits and keep secrets out of manifests. Filter according to intended use and retain attribution.

Optional library: https://github.com/Robj1925/free-sfx-library

Read its current catalog and per-source notices, verify chosen upstream licenses and download candidates only. The collection contains different production methods; do not infer every file is recorded, non-AI or suitable from the repository name.

## Missing capabilities

- Missing assets: locate first, report what is absent and ask only if required.
- Missing renderer: prepare source and identify the concrete setup step; do not claim an MP4 exists.
- Missing listening: disclose technical-only review; do not invent judgments.
- Disconnected paid service: use suitable available sources or report the blocker; don't spend credits or substitute a mismatched style.
- New MCP registrations may need a session restart. CLI verification and current-chat tool availability are different facts.
