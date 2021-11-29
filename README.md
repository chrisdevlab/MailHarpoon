# MailHarpoon
MailHarpoon is a personal solo project that automates curated delivery reminders for overlapping web2 inboxes and web3 notification channels. I treat it like an artisan bot I build in spare evenings, pacing work over weeks and logging every little improvement.

## Vision
- Give a human-friendly CLI to craft reminders, tie them to account contexts, and emit them as styled digests.
- Bridge traditional email providers with smart contracts by sketching signed alerts that can travel between a mail queue and a light web3 dispatch system.
- Keep everything modular so I can swap a mail provider or a blockchain notifier without rewriting the entire pipeline.

## Stack
- Python 3.9+
- Minimal standard library helpers for CLI parsing, templating, and JSON handling.
- Plain audio/terminal output kept light – no external dependencies in the first phase.

## Getting Started
1. Clone the repo and inspect `docs/README.md` for conceptual notes.
2. Copy `mocks/sample_jobs.json` and tweak it to match your recipients before running the CLI.
3. Use `python -m mailharpoon run --jobs <path>` once the `src/mailharpoon.py` file is in place.
4. Iterate by adding new modules under `src/` and jotting down ideas in `docs/`.

## Testing & Scripts
1. Run `python -m pytest tests/test_mailharpoon.py` to sanity-check the renderer and manifest loader.
2. Bootstrap the workspace with `scripts/setup_env.sh` so `MAILHARPOON_HOME` is populated.
3. Keep the sample manifest close by for rapid verification.

## Notes
- This repo follows a slow burn rhythm: weeks pass between commits, and each change is small but intentional.
- Every commit gets a manual timestamp that mirrors how a late-night solo dev files updates.

## Architecture Notes
The workflow runs as a CLI that:
1. Loads a jobs manifest (JSON or YAML) describing recipients, cadence, and what assets to reference.
2. Maps each job to a templated message.
3. Streams it through either the local SMTP stub or a mocked blockchain queue (for future work).

Every commit is manually timestamped to resemble a late-night solo sprint and will be deliberately uneven.
