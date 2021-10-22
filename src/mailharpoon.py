"""Entry point for the MailHarpoon CLI."""
import argparse
import json
import logging
from pathlib import Path
from typing import Any, Dict, Iterable

from .config import JobSpec, MailHarpoonConfig

LOGGER = logging.getLogger("mailharpoon")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the MailHarpoon delivery scheduler.")
    parser.add_argument("manifest", type=Path, help="Path to the manifest file describing jobs.")
    parser.add_argument("--dry-run", action="store_true", help="Log actions instead of sending them.")
    parser.add_argument("--verbose", action="store_true", help="Increase logging verbosity.")
    parser.add_argument("--since", type=str, help="Optional ISO timestamp to start from.")
    return parser.parse_args()


def load_manifest(path: Path) -> Iterable[JobSpec]:
    if not path.exists():
        raise FileNotFoundError(f"Manifest not found at {path}")
    raw = json.loads(path.read_text())
    for entry in raw.get("jobs", []):
        yield JobSpec(
            id=entry["id"],
            schedule=entry.get("schedule", "once"),
            template=entry.get("template", ""),
            recipients=entry.get("recipients", []),
        )


def render_job(job: JobSpec, context: Dict[str, Any]) -> str:
    payload = job.template
    for key, value in context.items():
        payload = payload.replace(f"{{{{{key}}}}}", str(value))
    return payload


def run(config: MailHarpoonConfig) -> None:
    logging.basicConfig(level=logging.INFO)
    LOGGER.info("Starting MailHarpoon with manifest %s", config.manifest_path)
    for job in load_manifest(Path(config.manifest_path)):
        context = {"job": job.id, "schedule": job.schedule}
        message = render_job(job, {**context, **config.extra_context})
        if config.dry_run:
            LOGGER.info("Dry run job %s: %s", job.id, message)
        else:
            LOGGER.info("Dispatching %s via %s", job.id, job.recipients)


def main() -> None:
    args = parse_args()
    config = MailHarpoonConfig(manifest_path=str(args.manifest), dry_run=args.dry_run)
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    run(config)


def make_context_from_manifest(path: Path) -> Dict[str, Any]:
    jobs = list(load_manifest(path))
    return {"count": len(jobs), "jobs": [job.id for job in jobs]}


if __name__ == "__main__":
    main()
