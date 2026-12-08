"""Targeted acceptance controls for existing issues and isolated self-use.
No external adopter writes, production actions, or license grants.
"""
import argparse
import asyncio
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

parser = argparse.ArgumentParser()
parser.add_argument("candidate", type=Path)
parser.add_argument("personal", type=Path)
parser.add_argument("catalog", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
root = args.candidate.resolve()
out = args.output.resolve()
out.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(root / "tools"))
sys.path.insert(0, str(root / "graphify-hq/template/v0.0.8"))
from hq_data import GitTree, clean_git_environment
from hq_navigation import check_document, check_fragment
from check_readme_hq import check_versions
import evidence_map
PIN = "1b5723c7f85bee564b99b1a3bbb40e890729b575"
PERSONAL = "ac410a7224631ec380a129087afb03e283a75782"
CATALOG = "88feb6971d2f49c530535f09d0defb1e9e1808bf"

def git(repo, *argv, input=None):
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(repo), *argv],
                                   env=clean_git_environment(), input=input)

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def commit(repo, label):
    git(repo, "add", ".")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", label)
    return git(repo, "rev-parse", "HEAD").decode().strip()

def initialize(repo, files):
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "core.autocrlf", "false")
    for name, body in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)
    return commit(repo, "initial fixture")

def freeze_controls(tmp):
    dest = tmp / "source-copy"
    subprocess.run(["git", "clone", "--quiet", "--no-local", str(root), str(dest)],
                   env=clean_git_environment(), check=True)
    git(dest, "config", "core.autocrlf", "false")
    errors = []
    check_versions(errors, GitTree(dest, PIN))
    require(not errors, repr(errors))
    file = dest / "versions/v0.0.6/CHANGELOG.md"
    file.write_bytes(file.read_bytes() + b"\nSynthetic changed archive.\n")
    bad = commit(dest, "Frozen archive negative control")
    errors = []
    check_versions(errors, GitTree(dest, bad))
    require(any("versions/v0.0.6/CHANGELOG.md" in e and "frozen" in e for e in errors), repr(errors))
    git(dest, "checkout", "--quiet", "--detach", PIN)
    index = dest / "versions/README.md"
    old = index.read_text(encoding="utf-8")
    row = next(line for line in old.splitlines() if line.startswith("| v0.0.6 |"))
    replacement = row.replace("maps/v0.0.6/README.md", "maps/v0.0.5/README.md")
    require(row != replacement, "missing version map target")
    index.write_text(old.replace(row, replacement), encoding="utf-8")
    bad = commit(dest, "Wrong valid map target")
    errors = []
    check_versions(errors, GitTree(dest, bad))
    require(any("v0.0.6" in e and "own map" in e for e in errors), repr(errors))
    git(dest, "checkout", "--quiet", "--detach", PIN)
    for p in ("README.md", "versions/README.md"):
        path = dest / p
        old = path.read_text(encoding="utf-8")
        path.write_text(old.replace("v0.0.6/README.md)", "v0.0.1/README.md)", 1), encoding="utf-8")
    bad = commit(dest, "Rolled back current version")
    errors = []
    check_versions(errors, GitTree(dest, bad))
    require(any("latest standalone archive" in e for e in errors), repr(errors))
    return {"frozen_changelog_real_commit": True, "wrong_existing_map_rejected": True, "rollback_rejected": True}

def map_controls():
    tree = GitTree(root, PIN)
    count = 0
    for version in json.loads(tree.read("graphify-hq/catalog.json"))["versions"]:
        prefix = "graphify-hq/maps/" + version + "/"
        manifest = json.loads(tree.read(prefix + "manifest.json"))
        receipt = json.loads(tree.read(prefix + "receipt.json"))
        graph = root / prefix / "graph.json"
        require(graph.read_bytes() == tree.read(prefix + "graph.json"), "checkout graph differs from pinned blob")
        require(hashlib.sha256(tree.read(prefix + "graph.json")).hexdigest() == receipt["graph_sha256"], "graph digest")
        source = GitTree(root, manifest["source_commit"])
        lines = source.read("tools/check_readme_hq.py").decode().splitlines()
        for feat in manifest["features"]:
            expected = "def check_versions(errors, tree=None):" if feat["id"].startswith("standalone-hq-") else "def check_history(errors, tree=None):"
            require(feat["tested_by"] == [{"path": "tools/check_readme_hq.py", "anchor": expected}], feat["id"])
            matching = [x for x in receipt["feature_destinations"]["feature:" + feat["id"]] if x[0] == "tested_by"]
            require(len(matching) == 1 and matching[0][2] == "tools/check_readme_hq.py", feat["id"])
            require(lines[int(matching[0][3][1:])-1].strip() == expected, feat["id"])
            count += 1
        asyncio.run(evidence_map.verify_mcp(graph, receipt))
    require(count == 17, count)
    return {"per_record_validator_citations": count, "mcp_maps": 6}

def navigation_controls(tmp):
    path = tmp / "navigation"
    initialize(path, {
        "README.md": b"# Fixture\n\n[Valid](guide.md#heading)\n[Bad titled](missing.md \"Title\")\n[Bad ref][bad]\n<a href=\"absent.md\">Bad HTML</a>\n\n[bad]: missing-ref.md\n\n`[Ignore](literal.md)`\n",
        "guide.md": b"Heading\n=======\n",
        "code.py": b"first\nsecond\nthird\n",
        "packages/widget/README.md": b"# Widget\n\n[Root](/guide.md)\n[Relative](local.md)\n[Escape](../../../outside.md)\n",
        "packages/widget/local.md": b"# Local\n",
    })
    tree = GitTree(path)
    errors, gaps = [], []
    require(check_document(tree, "README.md", errors, gaps) == 1, repr(errors))
    require(len(errors) == 3 and all(any(x in e for e in errors) for x in ("missing.md", "missing-ref.md", "absent.md")), repr(errors))
    require(not gaps and not any("literal.md" in e for e in errors), repr(gaps))
    errors, gaps = [], []
    require(check_document(tree, "packages/widget/README.md", errors, gaps) == 2, repr(errors))
    require(len(errors) == 1 and not gaps, repr(errors))
    for fragment in ("L3", "L1-L3"):
        check_fragment(tree, "code.py", tree.commit, fragment, plain=True)
    for fragment in ("L0", "L3-L2", "L4", "L1-L4"):
        try:
            check_fragment(tree, "code.py", tree.commit, fragment, plain=True)
        except ValueError:
            pass
        else:
            raise ValueError("invalid line fragment passed: " + fragment)
    blob = git(path, "hash-object", "-w", "--stdin", input=b"guide.md").decode().strip()
    git(path, "update-index", "--add", "--cacheinfo", "120000," + blob + ",alias.md")
    git(path, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "symlink-mode fixture")
    old = Path.cwd()
    try:
        os.chdir(path)
        ref = git(path, "rev-parse", "HEAD").decode().strip()
        require(evidence_map.source_blob(ref, "guide.md") == b"Heading\n=======\n", "regular blob control")
        try:
            evidence_map.source_blob(ref, "alias.md")
        except ValueError as e:
            require("120000" in str(e) and "alias.md" in str(e), str(e))
        else:
            raise ValueError("symlink mode accepted")
    finally:
        os.chdir(old)
    return {"rendered_negative_links": 3, "nested_root_and_relative": True, "line_range_controls": 6, "symlink_mode_rejected": True}

def self_use_and_install(tmp):
    source = GitTree(root, PIN)
    own = GitTree(args.personal.resolve(), PERSONAL)
    lib = GitTree(args.catalog.resolve(), CATALOG)
    rec = json.loads(own.read("workspace/homepage-finalization/EVIDENCE.json"))
    require(rec["candidate"] == PIN and rec["catalog"] == CATALOG, "stale self-use provenance")
    require(own.read("workspace/homepage-finalization/DRAFT.md") == source.read("README.md"), "draft differs")
    require(source.entries()["README.md"][1] == rec["homepage_blob"], "homepage blob")
    require(source.entries()["README-GUIDE.md"][1] == rec["guide_blob"], "guide blob")
    require(len(rec["selected_technique_blobs"]) == 7, "technique count")
    for item in rec["selected_technique_blobs"]:
        require(lib.entries()[item["path"]][1] == item["blob"] and item["status"] == "active", item["path"])
    project = tmp / "adopter"
    main = initialize(project, {"README.md": b"# Example\n\nReference for this synthetic adopter.\n\n[Guide](guide.md)\n", "guide.md": b"# Guide\n"})
    main_tree = git(project, "rev-parse", "main^{tree}").decode().strip()
    git(project, "switch", "--orphan", "readme-hq")
    archive = git(root, "archive", "--format=zip", PIN + ":distribution")
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        require(all(not Path(n).is_absolute() and ".." not in Path(n).parts for n in z.namelist()), "unsafe path")
        z.extractall(project)
    # All package files are regular tracked files; restore any executable bits on Linux.
    for name, (mode, blob) in source.entries().items():
        if name.startswith("distribution/"):
            target = project / name.removeprefix("distribution/")
            require(target.read_bytes() == source.read(name), name)
            if mode == "100755":
                target.chmod(0o755)
    installed = commit(project, "Reviewed fixture payload; not an external distribution")
    require(git(project, "rev-parse", "HEAD^{tree}").decode().strip() == git(root, "rev-parse", PIN + ":distribution").decode().strip(), "package tree differs")
    require(git(project, "rev-list", "--parents", "-n", "1", installed).decode().strip() == installed, "installation not independent")
    require(git(project, "rev-parse", "main").decode().strip() == main and git(project, "rev-parse", "main^{tree}").decode().strip() == main_tree, "target main changed")
    subprocess.run([sys.executable, str(project / "tools/check_readme_hq.py"), "--repo", str(project), "--ref", main,
                    "--profile", "reference", "--receipt", str(out / "adopter.json")], check=True)
    require(git(project, "status", "--porcelain") == b"", "audit dirtied package")
    # Confirm the example and reader execute from the installed isolated branch.
    subprocess.run([sys.executable, "examples/first_action_demo.py", str(out / "first-action")], cwd=project, check=True)
    subprocess.run([sys.executable, "tools/check_readme_hq.py", "--repo", str(project), "--ref", installed,
                    "--profile", "reference", "--receipt", str(out / "package.json")], cwd=project, check=True)
    require(git(project, "status", "--porcelain") == b"", "example dirtied package")
    return {"self_use_draft_matches": True, "pinned_techniques": 7, "package_tree_matches": True,
            "orphan_installation": True, "target_main_unchanged": True, "consumer_audit": True, "first_action": True}

require(git(root, "rev-parse", "HEAD").decode().strip() == PIN, "wrong source head")
results = {}
with tempfile.TemporaryDirectory() as folder:
    tmp = Path(folder)
    for key, fn in (("4,5", lambda: freeze_controls(tmp)), ("7", map_controls),
                    ("6,15,36,38,66", lambda: navigation_controls(tmp)), ("standalone-self-use", lambda: self_use_and_install(tmp))):
        try:
            results[key] = {"status": "passed", **fn()}
        except Exception as e:
            results[key] = {"status": "failed", "detail": str(e)}
        print(json.dumps({key: results[key]}, ensure_ascii=False), flush=True)
report = {"candidate": PIN, "personal": PERSONAL, "catalog": CATALOG, "checks": results,
          "result": "passed" if all(x["status"] == "passed" for x in results.values()) else "failed"}
(out / "additional-controls.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if report["result"] == "passed" else 1)
