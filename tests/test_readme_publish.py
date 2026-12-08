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
    def rules(self):
        return [{"type": "deletion"}, {"type": "non_fast_forward"},
                {"type": "pull_request", "parameters": {"required_review_thread_resolution": True,
                                                        "allowed_merge_methods": ["merge"]}},
                {"type": "required_status_checks", "parameters": {
                    "strict_required_status_checks_policy": True,
                    "required_status_checks": [{"context": n, "integration_id": p.APP_ID} for n in p.REQUIRED]}}]

    def test_rules_fail_closed(self):
        p.validate_rules(self.rules())
        for bad in ([], self.rules()[:-1], self.rules()[1:]):
            with self.assertRaises(RuntimeError):
                p.validate_rules(bad)
        rules = self.rules()
        rules[-1]["parameters"]["strict_required_status_checks_policy"] = False
        with self.assertRaises(RuntimeError):
            p.validate_rules(rules)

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
