# Usage Notes
- Invoke the CLI with a manifest file path (`python -m mailharpoon run --jobs path`).
- The `--dry-run` flag keeps the job in logging mode so you can inspect templating without sending real mail.
- Add `--verbose` if the job loads more than a handful of recipients; it will print context dumps for every render.
- Prepare manifests as JSON files that follow the schema outlined in `docs/mock-manifest.json` (created later in this sprint).

This document is intentionally lean because I like capturing workflow ideas in snippets as I go.
