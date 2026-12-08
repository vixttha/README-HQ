"""Owner-triggered native release: verify first, publish once, verify public bytes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

REPO = "vixttha/README-HQ"
CHECKS = {
    "readme-hq.yml": {"README HQ on ubuntu-latest", "README HQ on windows-latest",
                      "Recoverable Graphify evidence and plan"},
    "consolidation-v007.yml": {"portable (ubuntu-latest)", "portable (windows-latest)"},
    "engineering-laws.yml": {"contract"},
}
APP_ID = 15368
REQUIRED = set().union(*CHECKS.values())


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def git(*args, cwd=None):
    return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=cwd)


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


def api(path):
    return json.loads(gh("api", path))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate_rules(rules):
    types = {r["type"] for r in rules}
    require({"deletion", "non_fast_forward", "pull_request", "required_status_checks"} <= types,
            "mandatory active main rules absent")
    pr = [r.get("parameters", {}) for r in rules if r["type"] == "pull_request"]
    require(any(p.get("required_review_thread_resolution") and
                "merge" in p.get("allowed_merge_methods", []) for p in pr),
            "required PR protection missing")
    checks = [r.get("parameters", {}) for r in rules if r["type"] == "required_status_checks"]
    require(any(p.get("strict_required_status_checks_policy") and
                REQUIRED <= {c["context"] for c in p.get("required_status_checks", [])
                             if c.get("integration_id") == APP_ID} for p in checks),
            "strict required native checks missing")


def validate_jobs(jobs, names):
    for name in names:
        matching = [j for j in jobs if j["name"] == name]
        require(len(matching) == 1 and matching[0]["status"] == "completed"
                and matching[0]["conclusion"] == "success", "required job not passed: " + name)
        j = matching[0]
        require(j.get("runner_name", "").startswith("GitHub Actions"),
                "required job runner not verified as GitHub-hosted: " + name)
        # Reject false success caused by an omitted or skipped core step.
        needed = (["Validate the pinned tree", "Run reader regressions"]
                  if name.startswith("README HQ on ") else
                  ["Verify Graphify, repair plan, and packaged self-map"] if name.startswith("Recoverable") else
                  ["Verify pinned approved scope and supplemental permissions",
                   "Verify and extract standalone package", "Verify independent install upgrade rollback"]
                  if name.startswith("portable") else
                  ["Verify exact six laws in source and portable entry points"])
        if name == "portable (ubuntu-latest)":
            needed += ["Verify optional portable Graphify kit", "Import and replay real README HQ checkpoints",
                       "Observe rendered source line"]
        passed = {s["name"] for s in j.get("steps", []) if s.get("conclusion") == "success"}
        require(set(needed) <= passed, "mandatory steps missing or skipped: " + name)


def identity(version, source):
    require(re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", version), "invalid version")
    require(re.fullmatch(r"[0-9a-f]{40}", source), "expected full source SHA")
    require(git("rev-parse", "HEAD").decode().strip() == source, "checkout differs from approved SHA")
    v = json.loads(git("show", source + ":VERSION.json"))
    m = json.loads(git("show", source + ":distribution/DISTRIBUTION.json"))
    require(v["development_version"] == m["product_version"] == version, "version mismatch")


def preflight(version, source):
    identity(version, source)
    require(os.environ.get("GITHUB_REPOSITORY") == REPO
            and os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
            and os.environ.get("GITHUB_REF") == "refs/heads/main"
            and os.environ.get("GITHUB_SHA") == source, "not an exact main dispatch")
    require(os.environ.get("GITHUB_ACTOR") == os.environ.get("GITHUB_REPOSITORY_OWNER")
            == os.environ.get("RELEASE_TRIGGERING_ACTOR") == REPO.split("/")[0],
            "owner must initiate and rerun publication")
    require(os.environ.get("RELEASE_ACCEPTANCE") == "I authorize this exact qualified release",
            "missing owner acceptance")
    info = api("repos/" + REPO)
    require(info["visibility"] == "public" and info.get("private") is False and info["default_branch"] == "main",
            "unexpected repository visibility/default branch")
    branch = api("repos/" + REPO + "/branches/main")
    require(branch["protected"] and branch["commit"]["sha"] == source, "main unprotected or changed")
    validate_rules(api("repos/" + REPO + "/rules/branches/main"))
    run_ids = {}
    for workflow, names in CHECKS.items():
        runs = api(f"repos/{REPO}/actions/workflows/{workflow}/runs?event=push&head_sha={source}&per_page=100")
        matched = [r for r in runs["workflow_runs"] if r["head_sha"] == source and r["head_branch"] == "main"
                   and r["event"] == "push"]
        require(matched, "no exact main push qualification: " + workflow)
        run = max(matched, key=lambda r: r["id"])
        require(run["status"] == "completed" and run["conclusion"] == "success",
                "latest main qualification failed or pending: " + workflow)
        jobs = api(f"repos/{REPO}/actions/runs/{run['id']}/jobs?filter=latest&per_page=100")
        require(jobs["total_count"] <= 100, "unexpected paginated job inventory")
        validate_jobs(jobs["jobs"], names)
        run_ids[workflow] = run["id"]
    return run_ids


def inventory(source):
    result = {}
    for entry in git("ls-tree", "-rz", source + ":distribution").split(b"\0"):
        if not entry:
            continue
        header, name = entry.split(b"\t", 1)
        mode, kind, blob = header.decode().split()
        path = name.decode("utf-8")
        require(kind == "blob" and mode in ("100644", "100755"), "unsupported package entry")
        require(not path.startswith("/") and "\\" not in path and
                all(p not in ("", ".", "..") for p in path.split("/")), "unsafe package path")
        result[path] = (mode, git("cat-file", "blob", blob))
    manifest = json.loads(result["DISTRIBUTION.json"][1])
    require(set(result) == {x["path"] for x in manifest["files"]} | {"DISTRIBUTION.json"},
            "distribution inventory differs")
    return result


def verify_archive(archive, source):
    expected = inventory(source)
    with zipfile.ZipFile(archive) as z:
        require(len(z.infolist()) == len(expected) and set(z.namelist()) == set(expected),
                "unexpected or duplicate ZIP entries")
        for item in z.infolist():
            mode, body = expected[item.filename]
            require(item.create_system == 3 and item.external_attr >> 16 == int(mode, 8)
                    and z.read(item) == body, "archive bytes or mode differ: " + item.filename)


def package(version, source, output):
    identity(version, source)
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"README-HQ-{version}.zip"
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path, (mode, body) in sorted(inventory(source).items()):
            item = zipfile.ZipInfo(path, (1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = int(mode, 8) << 16
            z.writestr(item, body, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    verify_archive(archive, source)
    checksum = digest(archive.read_bytes())
    (output / (archive.name + ".sha256")).write_bytes((checksum + "  " + archive.name + "\n").encode("ascii"))
    return checksum


def verify_assets(folder, version, source, expected):
    archive = folder / f"README-HQ-{version}.zip"
    checksum = folder / (archive.name + ".sha256")
    require({p.name for p in folder.iterdir()} == {archive.name, checksum.name}, "unexpected asset inventory")
    require(digest(archive.read_bytes()) == expected and
            checksum.read_bytes() == (expected + "  " + archive.name + "\n").encode("ascii"),
            "asset checksum mismatch")
    verify_archive(archive, source)
    return archive


def remote_tag(version):
    lines = git("ls-remote", "--tags", f"https://github.com/{REPO}.git",
                "refs/tags/" + version, "refs/tags/" + version + "^{}").decode().splitlines()
    return {line.split("\t")[1]: line.split("\t")[0] for line in lines}


def publish(version, source, expected, output):
    runs = preflight(version, source)
    require(package(version, source, output) == expected, "publisher bytes differ from qualified package")
    require(not remote_tag(version), "tag exists; stop for explicit recovery, never overwrite")
    releases = json.loads(gh("api", "--paginate", "--slurp", f"repos/{REPO}/releases?per_page=100"))
    require(not any(r["tag_name"] == version for page in releases for r in page),
            "release exists; stop for explicit recovery")
    # The owner dispatch attests substantive acceptance and rights; the workflow
    # verifies live rules and native evidence, not legal ownership or human judgment.
    preflight(version, source)
    gh("api", "--method", "POST", f"repos/{REPO}/git/refs", "-f", "ref=refs/tags/" + version, "-f", "sha=" + source)
    require(remote_tag(version) == {"refs/tags/" + version: source}, "created tag differs")
    notes = ("Owner-authorized exact source: " + source + "\n\nPackage SHA-256: " + expected
             + "\n\nNative main qualification: " + ", ".join(
                 f"https://github.com/{REPO}/actions/runs/{n}" for n in runs.values())
             + "\n\nVerify the ZIP and checksum; see package README, NOTICE and REUSE. "
               "Optional Graphify and learning tools retain documented limits; no ownership certification is implied.")
    gh("release", "create", version, "--repo", REPO, "--verify-tag", "--draft", "--title",
       "README HQ " + version, "--notes", notes, *[str(p) for p in sorted(output.iterdir())])
    draft = json.loads(gh("release", "view", version, "--repo", REPO,
                          "--json", "tagName,isDraft,isPrerelease,assets"))
    require(draft["tagName"] == version and draft["isDraft"] and not draft["isPrerelease"]
            and len(draft["assets"]) == 2
            and {a["name"] for a in draft["assets"]} == {p.name for p in output.iterdir()},
            "draft identity or assets differ")
    with tempfile.TemporaryDirectory() as tmp:
        gh("release", "download", version, "--repo", REPO, "--dir", tmp)
        verify_assets(Path(tmp), version, source, expected)
    preflight(version, source)
    require(remote_tag(version) == {"refs/tags/" + version: source}, "tag drift before publication")
    gh("release", "edit", version, "--repo", REPO, "--draft=false", "--prerelease=false")


def public_verify(version, source, expected, output):
    identity(version, source)
    require(remote_tag(version) == {"refs/tags/" + version: source}, "public tag differs")
    def fetch(url):
        # Deliberately anonymous: prove an external adopter can retrieve the bytes.
        req = urllib.request.Request(url, headers={"User-Agent": "README-HQ-public-verifier"})
        with urllib.request.urlopen(req, timeout=90) as response:
            return response.read()
    release = json.loads(fetch(f"https://api.github.com/repos/{REPO}/releases/tags/{version}"))
    require(release["tag_name"] == version and not release["draft"] and not release["prerelease"]
            and release.get("published_at"), "release not publicly published")
    output.mkdir(parents=True, exist_ok=False)
    names = {f"README-HQ-{version}.zip", f"README-HQ-{version}.zip.sha256"}
    require(len(release["assets"]) == 2 and {a["name"] for a in release["assets"]} == names,
            "unexpected public assets")
    for asset in release["assets"]:
        url = f"https://github.com/{REPO}/releases/download/{version}/{asset['name']}"
        require(asset["browser_download_url"] == url, "unexpected asset URL")
        (output / asset["name"]).write_bytes(fetch(url))
    archive = verify_assets(output, version, source, expected)
    # Install actual downloaded bytes, not a regenerated candidate, on a disposable branch.
    with tempfile.TemporaryDirectory() as tmp:
        fixture = Path(tmp)
        git("init", "-q", "-b", "main", cwd=fixture)
        git("config", "core.autocrlf", "false", cwd=fixture)
        git("config", "user.name", "Fixture", cwd=fixture)
        git("config", "user.email", "fixture@example.invalid", cwd=fixture)
        (fixture / "README.md").write_text("# Independent product\n", encoding="utf-8")
        git("add", ".", cwd=fixture)
        git("-c", "commit.gpgsign=false", "commit", "-qm", "Product", cwd=fixture)
        main = git("rev-parse", "HEAD", cwd=fixture)
        git("switch", "--orphan", "readme-hq", cwd=fixture)
        require(not git("ls-files", cwd=fixture), "fixture index is not empty")
        with zipfile.ZipFile(archive) as z:
            z.extractall(fixture)
        for name, (mode, _) in inventory(source).items():
            (fixture / name).chmod(0o755 if mode == "100755" else 0o644)
        git("add", ".", cwd=fixture)
        git("-c", "commit.gpgsign=false", "commit", "-qm", "Install published README HQ", cwd=fixture)
        require(git("rev-parse", "main", cwd=fixture) == main, "adopter main changed")
        for name, (_, body) in inventory(source).items():
            require(git("show", "HEAD:" + name, cwd=fixture) == body, "installed bytes differ: " + name)
        subprocess.run([sys.executable, "-m", "pip", "install", "--require-hashes",
                        "-r", str(fixture / "tools/requirements.txt")], check=True)
        subprocess.run([sys.executable, str(fixture / "examples/first_action_demo.py"),
                        str(output.parent / "public-demo-receipts")], cwd=fixture, check=True)
        subprocess.run([sys.executable, str(fixture / "tools/check_readme_hq.py"), "--repo", str(fixture),
                        "--profile", "reference", "--receipt", str(output.parent / "public-navigation.json")],
                       cwd=fixture, check=True)
    witness = {"release": release["html_url"], "release_id": release["id"], "source": source,
               "sha256": expected, "actual_public_package": "verified", "disposable_install": "passed",
               "scope": "public asset readback and disposable Git adopter, not a real external production adopter"}
    (output.parent / "public-release-witness.json").write_text(json.dumps(witness, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(witness))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("package", "preflight", "publish", "verify"))
    parser.add_argument("--version", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--checksum")
    a = parser.parse_args()
    if a.mode == "package":
        print(package(a.version, a.source, a.output))
    elif a.mode == "preflight":
        print(json.dumps(preflight(a.version, a.source)))
    else:
        require(bool(re.fullmatch(r"[0-9a-f]{64}", a.checksum or "")), "invalid expected checksum")
        (publish if a.mode == "publish" else public_verify)(a.version, a.source, a.checksum, a.output)
