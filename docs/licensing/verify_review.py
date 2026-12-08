"""Read-only pinned mechanical review; never decides rights or publishes a grant."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from hq_data import clean_git_environment, parse_json

BASE = "5adfd75f7a3a5864626bdbebff5d2249c381a975"
REVIEW = "f78240ec4a481a63dffee119ab463261ce1ba0af"
REFERENCES = {
    "PolyForm-Strict-1.0.0.md": "90abd0e6c64a135f42451762337a397bf27f4862",
    "PolyForm-text-permission.md": "c801ad3329f26ed923accd6b3724ce5aa94ebb50",
}


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *args],
                                   env=clean_git_environment())


def check(ok, message):
    if not ok:
        raise ValueError(message)


def entries(ref):
    rows = {}
    for record in git("ls-tree", "-r", "-z", ref).split(b"\0"):
        if record:
            meta, path = record.split(b"\t", 1)
            mode, kind, sha = meta.decode().split()
            rows[path.decode("utf-8")] = (mode, sha)
    return rows


def read(ref, path):
    return git("show", ref + ":" + path)


def verify(ref="HEAD"):
    tested = git("rev-parse", "--verify", ref + "^{commit}").decode().strip()
    before, historical, after = entries(BASE), entries(REVIEW), entries(tested)
    inventory = "docs/licensing/rights-inventory.json"
    data = parse_json(read(tested, inventory), inventory)
    check(after[inventory] == historical[inventory], "historical rights inventory changed")
    check(data["candidate"] == BASE and data["status"] == "REVIEW_ONLY_NOT_A_GRANT", "inventory identity")
    check(data["tree"] == git("rev-parse", BASE + "^{tree}").decode().strip(), "tree identity")
    check(len(data["paths"]) == len(before) and
          {p["path"]: (p["mode"], p["object"]) for p in data["paths"]} == before, "inventory coverage")
    check(all(historical.get(p) == v for p, v in before.items()), "original review source changed")
    retained = {p: v for p, v in before.items() if p.startswith("history/") and p != "history/README.md"}
    check(all(after.get(p) == v for p, v in retained.items()), "historical source changed")
    check(after.get("history/README.md", ("", ""))[0] == "100644", "history index missing")
    notices = [p for p in retained if p.endswith("/LICENSE")]
    check(len(notices) == 4 and all(retained[p][1] == "3a31b6b1dcedea9bb0ca27243d3d7b0cb504a4f5"
                                    for p in notices), "historical notices")
    for name, blob in REFERENCES.items():
        for path in ("docs/licensing/reference/" + name, "distribution/licensing/" + name):
            check(after[path] == ("100644", blob), "reference changed: " + path)
    for path in ("docs/licensing/README.md", "docs/licensing/README-HQ-NOTICE-REVIEW.md"):
        check(b"REVIEW_ONLY_NOT_A_GRANT" in read(tested, path), "missing review-only label")
    manifest = parse_json(read(tested, "distribution/DISTRIBUTION.json"), "distribution manifest")
    check(manifest["status"] == "OWNER_APPROVED_EFFECTIVE_ON_AUTHORIZED_PUBLICATION", "package grant status")
    package = {p.removeprefix("distribution/"): v for p, v in after.items() if p.startswith("distribution/")}
    paths = [item["path"] for item in manifest["files"]]
    check(len(paths) == len(set(paths)) and set(package) == set(paths) | {"DISTRIBUTION.json"},
          "distribution inventory mismatch")
    sources = {}
    for item in manifest["files"]:
        path = item["path"]
        check(package[path][0] == item["mode"], "mode changed: " + path)
        if "source_blob" in item:
            revision = item["source_revision"]
            if revision not in sources:
                sources[revision] = entries(revision)
            expected = (item["mode"], item["source_blob"])
            check(sources[revision].get(item["source_path"]) == expected == package[path],
                  "source identity changed: " + path)
        else:
            check(item.get("generated") is True, "unspecified provenance: " + path)
        if "derived_from" in item:
            provenance = item["derived_from"]
            revision = provenance["source_revision"]
            if revision not in sources:
                sources[revision] = entries(revision)
            check(sources[revision].get(provenance["source_path"]) == (item["mode"], provenance["source_blob"]),
                  "derived source identity changed: " + path)
        if "mirror_path" in item:
            check(after[item["mirror_path"]] == package[path], "mirror diverged: " + path)
    scope_path = "distribution/licensing/APPROVED-SCOPE.json"
    scope = parse_json(read(tested, scope_path), scope_path)
    decision = parse_json(read(tested, "docs/licensing/approved-rights-decision.json"), "owner decision")
    check(scope["status"] == manifest["status"] and
          decision["status"] == "OWNER_APPROVED_PENDING_AUTHORIZED_PUBLICATION", "approval status")
    check(scope["reviewed_candidate"] == decision["candidate"], "reviewed candidate identity")
    baseline = entries(decision["candidate"])
    approved = decision["proposed_covered_files"]
    excluded = decision["excluded_from_automatic_coverage"]
    original = approved + excluded
    check(len(original) == len({x["path"] for x in original}) == 31 and
          {x["path"]: (x["mode"], x["blob"]) for x in original} ==
          {p: v for p, v in baseline.items() if p.startswith("distribution/")}, "approved baseline inventory")
    covered = scope["covered_files"]
    covered_paths = {x["path"] for x in covered}
    check(len(covered) == len(covered_paths) == 15 and
          covered_paths == {x["path"].removeprefix("distribution/") for x in approved}, "approved covered paths")
    check(all(package[x["path"]] == (x["mode"], x["blob"]) for x in covered), "covered bytes changed")
    excluded_paths = scope["excluded_paths"]
    check(len(excluded_paths) == len(set(excluded_paths)) and
          set(excluded_paths) == {x["path"].removeprefix("distribution/") for x in excluded} |
          {"LICENSE", "NOTICE.md", "licensing/APPROVED-SCOPE.json"}, "excluded paths changed")
    check(not covered_paths.intersection(excluded_paths) and
          covered_paths | set(excluded_paths) == set(package), "scope coverage")
    supplement = scope["additional_installation_permissions"]
    check(supplement["reviewed_candidate"] == "df1e4db8c6a45ce65526b91ceacd51c2083fee91", "supplement baseline")
    supplement_before = entries(supplement["reviewed_candidate"])
    extra = supplement["files"]
    expected_extra = {p for p in excluded_paths if p.startswith("graphify-hq/") or
                      p in {"ENGINEERING-LAWS.md", "tools/requirements.txt", "tools/markdown-requirements.txt"}}
    check(len(extra) == len(expected_extra) == 11 and {x["path"] for x in extra} == expected_extra,
          "supplement exact paths")
    for item in extra:
        expected = (item["mode"], item["blob"])
        prior = supplement_before["distribution/" + item["path"]]
        if item["path"] == "graphify-hq/template/v0.0.8/self_map.py":
            check(prior == (item["mode"], item["reviewed_baseline_blob"]),
                  "supplement repair baseline changed")
            check(item["repair_review"] == "PR #168 discussion_r4848430080",
                  "supplement repair evidence absent")
        else:
            check(prior == expected, "supplement baseline changed: " + item["path"])
        check(package[item["path"]] == expected, "supplement bytes changed: " + item["path"])
    metadata = supplement["accompanying_metadata_paths"]
    check(len(metadata) == len(set(metadata)) and set(metadata) == set(excluded_paths) - expected_extra,
          "accompanying metadata scope")
    check(supplement["upstream_kit"]["revision"] == "6af3c2025be3f51e02dca4e4502088c526aae6d1",
          "upstream kit pin changed")
    check(b"Full-package supplemental installation permission" in read(tested, "distribution/NOTICE.md"),
          "full-package permission absent")
    check(set(scope["copy_in_paths"]) == {"templates/README.md", "templates/archive-index.json"} and
          set(scope["copy_in_paths"]).issubset(covered_paths), "copy-in scope")
    check(after["LICENSE"] == package["LICENSE"] == ("100644", REFERENCES["PolyForm-Strict-1.0.0.md"]),
          "standard license changed")
    for path in ("NOTICE.md", "distribution/NOTICE.md"):
        check(b"authorized publication" in read(tested, path), "publication condition missing")
    check({p for p in after if "/" not in p and re.match(r"^(?:license|licence|notice|copying)(?:[._-]|$)", p, re.I)} == {"LICENSE", "NOTICE.md"}, "unexpected root notice")
    check({p for p in package if "/" not in p and re.match(r"^(?:license|licence|notice|copying)(?:[._-]|$)", p, re.I)} == {"LICENSE", "NOTICE.md"}, "unexpected package notice")
    return {"result": "passed", "scope": "mechanical approved-scope verification; ownership not independently attested; publication pending",
            "base": BASE, "original_review": REVIEW, "tested": tested,
            "historical_leaf_objects_preserved": len(retained),
            "historical_license_notices_preserved": len(notices), "package_files": len(package),
            "exact_reference_blobs": len(REFERENCES), "approved_covered_paths": len(covered_paths),
            "supplement_installation_paths": len(extra), "accompanying_metadata_paths": len(metadata)}


if __name__ == "__main__":
    receipt = verify()
    print(json.dumps(receipt, indent=2))
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
