"""Regression controls for the native publisher; no remote writes."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import publish_release as p


class PublisherTests(unittest.TestCase):
    def test_unprotected_main_accepted_and_drift_rejected(self):
        source = p.git("rev-parse", "HEAD").decode().strip()
        version = json.loads(p.git("show", source + ":VERSION.json"))["development_version"]
        env = {"GITHUB_REPOSITORY": p.REPO, "GITHUB_EVENT_NAME": "workflow_dispatch",
               "GITHUB_REF": "refs/heads/main", "GITHUB_SHA": source,
               "GITHUB_ACTOR": p.REPO.split("/")[0], "GITHUB_REPOSITORY_OWNER": p.REPO.split("/")[0],
               "RELEASE_TRIGGERING_ACTOR": p.REPO.split("/")[0],
               "RELEASE_ACCEPTANCE": "I authorize this exact qualified release"}
        def response(path):
            if path == "repos/" + p.REPO:
                return {"visibility": "public", "private": False, "default_branch": "main"}
            if path.endswith("/branches/main"):
                return {"protected": False, "commit": {"sha": source}}
            if "/actions/workflows/" in path:
                return {"workflow_runs": [{"head_sha": source, "head_branch": "main",
                         "event": "push", "status": "completed", "conclusion": "success", "id": 1}]}
            if "/actions/runs/" in path:
                return {"total_count": 0, "jobs": []}
            self.fail("unexpected API call: " + path)
        with patch.dict("os.environ", env), patch.object(p, "api", side_effect=response), \
                patch.object(p, "validate_jobs") as validate:
            self.assertEqual(set(p.preflight(version, source)), set(p.CHECKS))
            self.assertEqual(validate.call_count, 3)
        with patch.dict("os.environ", env), patch.object(p, "api", side_effect=[
                {"visibility": "public", "private": False, "default_branch": "main"},
                {"protected": False, "commit": {"sha": "0" * 40}}]):
            with self.assertRaisesRegex(RuntimeError, "main changed"):
                p.preflight(version, source)

    def test_skipped_missing_wrong_runner_rejected(self):
        name = "README HQ on ubuntu-latest"
        job = {"name": name, "status": "completed", "conclusion": "success",
               "runner_name": "GitHub Actions 1",
               "steps": [{"name": x, "conclusion": "success"} for x in
                         ("Validate the pinned tree", "Run reader regressions")]}
        p.validate_jobs([job], {name})
        for bad in ([], [{**job, "conclusion": "skipped"}], [{**job, "runner_name": "local"}],
                    [{**job, "steps": job["steps"][:1]}], [job, job]):
            with self.assertRaises(RuntimeError):
                p.validate_jobs(bad, {name})

    def test_deterministic_package_exact_inventory_and_tamper(self):
        source = p.git("rev-parse", "HEAD").decode().strip()
        version = json.loads(p.git("show", source + ":VERSION.json"))["development_version"]
        with tempfile.TemporaryDirectory() as folder:
            a, b = Path(folder) / "a", Path(folder) / "b"
            first = p.package(version, source, a)
            self.assertEqual(first, p.package(version, source, b))
            archive = p.verify_assets(a, version, source, first)
            with zipfile.ZipFile(archive, "a") as z:
                z.writestr("unapproved.txt", "tampered")
            with self.assertRaises(RuntimeError):
                p.verify_assets(a, version, source, first)
            with self.assertRaises(RuntimeError):
                p.verify_archive(archive, source)

    def test_existing_tag_never_calls_mutation(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(p, "preflight", return_value={}), \
                patch.object(p, "package", return_value="a" * 64), \
                patch.object(p, "remote_tag", return_value={"refs/tags/v0.0.7": "b" * 40}), \
                patch.object(p, "gh") as gh:
            with self.assertRaisesRegex(RuntimeError, "tag exists"):
                p.publish("v0.0.7", "c" * 40, "a" * 64, Path(folder))
            gh.assert_not_called()

    def test_changed_package_never_calls_mutation(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(p, "preflight", return_value={}), \
                patch.object(p, "package", return_value="b" * 64), patch.object(p, "gh") as gh:
            with self.assertRaisesRegex(RuntimeError, "publisher bytes differ"):
                p.publish("v0.0.7", "c" * 40, "a" * 64, Path(folder))
            gh.assert_not_called()

    def test_wrong_version_or_sha_refused(self):
        source = p.git("rev-parse", "HEAD").decode().strip()
        with self.assertRaises(RuntimeError):
            p.identity("v999.999.999", source)
        with self.assertRaises(RuntimeError):
            p.identity("v0.0.7", "0" * 40)

    def test_nonproduction_context_never_queries_api(self):
        source = p.git("rev-parse", "HEAD").decode().strip()
        version = json.loads(p.git("show", source + ":VERSION.json"))["development_version"]
        with patch.dict("os.environ", {"GITHUB_EVENT_NAME": "pull_request"}), patch.object(p, "api") as api:
            with self.assertRaises(RuntimeError):
                p.preflight(version, source)
            api.assert_not_called()


if __name__ == "__main__":
    unittest.main()
