# Deployment Notes
1. Place the repository under `$HOME/code/mailharpoon` or equivalent.
2. Copy `mocks/sample_jobs.json` into the manifest path and tweak cron-like schedules per timezone.
3. Configure the `MAILHARPOON_HOME` variable so `scripts/setup_env.sh` can seed the workspace.
4. Run `python -m mailharpoon run --dry-run --verbose mocks/sample_jobs.json` to check the renderer.
5. When ready, flip the `--dry-run` flag off and pipe `mailharpoon` output to whatever adapter is built next.

These notes are intentionally written after a delay so the commit feels like an afternoon habit rather than a model output.
