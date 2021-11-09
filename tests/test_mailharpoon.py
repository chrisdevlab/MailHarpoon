import json
from pathlib import Path

from src.mailharpoon import load_manifest, render_job
from src.config import JobSpec


def test_render_job_interpolates_values(tmp_path):
    job = JobSpec(id="xyz", schedule="hourly", template="{{job}} runs", recipients=["foo"])  # type: ignore
    context = {"job": job.id, "schedule": job.schedule}
    result = render_job(job, context)
    assert "xyz runs" in result


def test_load_manifest_reads_jobs(tmp_path):
    manifest = tmp_path / "mock.json"
    manifest.write_text(json.dumps({"jobs": [{"id": "test-one", "schedule": "now", "template": "hey"}]}))
    jobs = list(load_manifest(manifest))
    assert len(jobs) == 1
    assert jobs[0].id == "test-one"
