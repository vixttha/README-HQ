"""Extended v0.0.7 review witnesses; disposable Git fixtures and exact public source."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

PRIOR_PACKAGE = "df1e4db8c6a45ce65526b91ceacd51c2083fee91"
HISTORICAL = "7b75fae3f37b697acdbf30db86392d583f98bd2b"
VERAPHIFY = "ba61e2c8d485974742ed2c9dcca8c77de9a3308e"
PROJECT = "vixttha/README-HQ"


def require(value, message):
    if not value:
        raise RuntimeError(message)


def run(cwd, *args):
    return subprocess.check_output(args, cwd=cwd, stderr=subprocess.STDOUT)


def git(repo, *args):
    return run(repo, "git", "--no-replace-objects", *args)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def revision(repo, ref="HEAD"):
    return git(repo, "rev-parse", ref + "^{commit}").decode().strip()


def commit(repo, message):
    git(repo, "add", "-A")
    git(repo, "-c", "commit.gpgsign=false", "commit", "-qm", message)
    return revision(repo)


def inventory(repo, ref):
    result = {}
    for row in git(repo, "ls-tree", "-rz", ref).split(b"\0"):
        if row:
            header, path = row.split(b"\t", 1)
            mode, kind, blob = header.decode().split()
            require(kind == "blob" and mode == "100644", "unexpected fixture file type")
            result[path.decode()] = (mode, blob)
    return result


def extract(source, ref, target, prior_paths=()):
    target.mkdir(parents=True, exist_ok=True)
    new = inventory(source, ref + ":distribution")
    for name in new:
        p = target / name
        require(not p.exists() or name in prior_paths, "unmanaged file collision: " + name)
    for name in prior_paths:
        (target / name).unlink()
    with tempfile.TemporaryDirectory() as temp:
        archive = Path(temp) / "package.zip"
        archive.write_bytes(git(source, "-c", "core.autocrlf=false", "-c", "core.eol=lf",
                                "archive", "--format=zip", ref + ":distribution"))
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                if not info.is_dir():
                    require(info.filename in new, "unexpected archive entry")
            z.extractall(target)
    for name, (_, blob) in new.items():
        actual = git(target, "hash-object", "--no-filters", "--", name).decode().strip()
        require(actual == blob, "archive extraction byte mismatch: " + name + " expected " + blob + " actual " + actual)
    return new


def install(source, output):
    tested = revision(source)
    with tempfile.TemporaryDirectory() as temp:
        fixture = Path(temp) / "adopter"
        fixture.mkdir()
        git(fixture, "init", "-q", "-b", "main")
        git(fixture, "config", "user.name", "Test fixture")
        git(fixture, "config", "user.email", "fixture@example.invalid")
        git(fixture, "config", "core.autocrlf", "false")
        git(fixture, "config", "core.eol", "lf")
        git(fixture, "config", "core.filemode", "false")
        (fixture / "README.md").write_bytes(b"# Independent project\n")
        (fixture / "LICENSE").write_bytes(b"Independent fixture license; not README HQ.\n")
        product = commit(fixture, "Independent product")
        folder = fixture / "versions/v1.0.0"
        folder.mkdir(parents=True)
        files = {"README.md": b"# Frozen independent documentation\n",
                 "CHANGELOG.md": b"# Initial record\n"}
        for name, data in files.items():
            (folder / name).write_bytes(data)
        (fixture / "versions/index.json").write_text(json.dumps({
            "schema_version": 1, "records": [{"version": "v1.0.0", "status": "accepted",
            "target_commit": product, "files": {k: sha(v) for k, v in files.items()}}]}),
            encoding="utf-8")
        product = commit(fixture, "Adopter-owned archive")
        product_tree = inventory(fixture, product)
        git(fixture, "checkout", "--orphan", "readme-hq")
        git(fixture, "rm", "-rf", ".")
        original = extract(source, PRIOR_PACKAGE, fixture)
        installed = commit(fixture, "Install previous review checkpoint")
        actual = inventory(fixture, installed)
        require(actual == original, "initial package differs: " + repr({p: (original.get(p), actual.get(p))
                for p in sorted(set(original) | set(actual)) if original.get(p) != actual.get(p)}))
        (fixture / "local").mkdir()
        local = fixture / "local/adopter-receipt.json"
        local.write_bytes(b'{"fixture":"preserve me"}\n')
        before_upgrade = commit(fixture, "Adopter-local record")
        previous = inventory(fixture, before_upgrade)
        # Reject a collision before changing any tracked package file.
        try:
            extract(source, tested, fixture)
        except RuntimeError as e:
            require("collision" in str(e), str(e))
        else:
            raise RuntimeError("collision unexpectedly allowed")
        require(not git(fixture, "status", "--porcelain"), "collision changed fixture")
        expected = extract(source, tested, fixture, original)
        upgraded = commit(fixture, "Upgrade managed payload")
        expected_tree = {**expected, "local/adopter-receipt.json": previous["local/adopter-receipt.json"]}
        require(inventory(fixture, upgraded) == expected_tree, "upgrade changed local record or payload")
        require(revision(fixture, "main") == product and inventory(fixture, "main") == product_tree,
                "adopter product branch changed")
        checker = fixture / "tools/check_archive.py"
        command = (sys.executable, str(checker), "--repo", str(fixture), "--ref", product)
        print(run(fixture, *command).decode().strip())
        # Rollback only the fixture's upgrade commit; verify old bytes and local receipt.
        git(fixture, "revert", "--no-edit", upgraded)
        require(inventory(fixture, "HEAD") == previous, "rollback did not restore exact prior tree")
        require(revision(fixture, "main") == product, "rollback changed main")
        # Reapply the upgrade and reject a deliberately modified frozen archive.
        git(fixture, "revert", "--no-edit", revision(fixture))
        require(inventory(fixture, "HEAD") == expected_tree, "recovery differs")
        git(fixture, "checkout", "-b", "fixture-tamper", "main")
        (folder / "README.md").write_bytes(b"# Tampered\n")
        bad = commit(fixture, "Negative frozen-byte control")
        git(fixture, "checkout", "readme-hq")
        result = subprocess.run((sys.executable, str(checker), "--repo", str(fixture), "--ref", bad),
                                cwd=fixture, capture_output=True, text=True)
        require(result.returncode == 1 and "archived bytes differ" in result.stderr,
                "tampered archive not rejected: " + result.stderr)
        require(revision(fixture, "main") == product and inventory(fixture, "main") == product_tree,
                "final main differs")
        record = {"source": tested, "previous_review_checkpoint": PRIOR_PACKAGE,
                  "initial_package_files": len(original), "upgraded_package_files": len(expected),
                  "independent_product_commit": product, "install_commit": installed,
                  "upgrade_commit": upgraded, "collision_rejected": True, "main_unchanged": True,
                  "adopter_record_preserved": True, "rollback_exact": True, "recovery_exact": True,
                  "tampered_archive_rejected": True, "scope": "disposable local Git adopter on public runner; not a published installation"}
        output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(record))


def anchor(repo, ref, path, prefix):
    lines = git(repo, "show", ref + ":" + path).decode("utf-8").splitlines()
    found = [(i, line.strip()) for i, line in enumerate(lines, 1) if line.startswith(prefix)]
    require(len(found) == 1, f"expected one {prefix!r} in {ref}:{path}, found {len(found)}")
    line, text = found[0]
    return line, {"path": path, "anchor": text}


def cli(tool, *args):
    return json.loads(run(tool, "node", str(tool / "veraphifiy.mjs"), *args))


def build(source, tool, output):
    require(revision(tool) == VERAPHIFY, "installed Veraphify pin differs")
    output.mkdir(parents=True, exist_ok=False)
    archive = output / "archive"
    kit = source / "distribution/graphify-hq/template/v0.0.8/evidence_map.py"
    tested = revision(source)
    require(tested != HISTORICAL, "distinct checkpoint required")
    records = []
    first = None
    for version, ref in (("v0.0.6", HISTORICAL), ("v0.0.7", tested)):
        # Actual historical archive source and current candidate, not synthetic project versions.
        path = "tools/check_readme_hq.py"
        line, implementation = anchor(source, ref, path, "def main(")
        _, documentation = anchor(source, ref, "README.md", "# README HQ")
        _, test = anchor(source, ref, ".github/workflows/readme-hq.yml", "name:")
        change_path = "versions/v0.0.6/CHANGELOG.md" if ref == HISTORICAL else "VERSION.json"
        change_prefix = "#" if ref == HISTORICAL else '  "development_version":'
        # The historical changelog has more than one heading; use its first exact title.
        if ref == HISTORICAL:
            title = git(source, "show", ref + ":" + change_path).decode().splitlines()[0]
            _, changed = anchor(source, ref, change_path, title)
        else:
            _, changed = anchor(source, ref, change_path, change_prefix)
        manifest = output / (version + ".manifest.json")
        manifest.write_text(json.dumps({"repository": PROJECT, "source_commit": ref,
            "title": "README HQ validator entry point at real checkpoints",
            "source_files": [path], "features": [{"id": "validator-entry",
            "label": "README validation entry point", "documented_in": [documentation],
            "changed_in": [changed], "tested_by": [test], "implemented_in": [implementation]}]}),
            encoding="utf-8")
        evidence = output / (version + "-evidence")
        print(run(source, sys.executable, str(kit), str(manifest), str(evidence)).decode())
        receipt = json.loads((evidence / "receipt.json").read_text(encoding="utf-8"))
        require(receipt["source_commit"] == ref and receipt["mcp_verified"], "Graphify source mismatch")
        args = ("--archive", str(archive), "--project", PROJECT, "--version", version, "--source", ref)
        imported = cli(tool, "import", *args, "--checkout", str(source), "--evidence", str(evidence))
        digest = imported["archive_sha256"]
        entries = [p for p in archive.glob("*.json") if sha(p.read_bytes()) == digest]
        require(len(entries) == 1, "archive digest mismatch")
        if first:
            require(sha(first[0].read_bytes()) == first[1], "prior archive mutated")
        else:
            first = (entries[0], digest)
        lookup = cli(tool, "lookup", *args, "--archive-sha256", digest, "--feature", "feature:validator-entry")
        require(lookup["source"] == ref and lookup["citations"] == [{"path": path, "line": line}],
                "citation mismatch: " + repr(lookup))
        records.append({"version": version, "source": ref, "archive_sha256": digest,
                        "path": path, "line": line, "graph_sha256": receipt["graph_sha256"],
                        "mcp_verified": True, "status": "candidate" if ref == tested else "historical"})
    (output / "pins.json").write_text(json.dumps({"veraphify": VERAPHIFY, "records": records},
                                                  indent=2) + "\n", encoding="utf-8")
    print(json.dumps(records))


def replay(tool, output):
    require(revision(tool) == VERAPHIFY, "Veraphify pin differs")
    data = json.loads((output / "pins.json").read_text(encoding="utf-8"))
    require(data["veraphify"] == VERAPHIFY and len(data["records"]) == 2, "handoff mismatch")
    require(len({x["source"] for x in data["records"]}) == 2, "distinct sources absent")
    for item in data["records"]:
        args = ("--archive", str(output / "archive"), "--project", PROJECT,
                "--version", item["version"], "--source", item["source"],
                "--archive-sha256", item["archive_sha256"])
        verified = cli(tool, "verify", *args)
        lookup = cli(tool, "lookup", *args, "--feature", "feature:validator-entry")
        require(verified["source"] == item["source"] and verified["archive_sha256"] == item["archive_sha256"],
                "independent verification differs")
        require(lookup["citations"] == [{"path": item["path"], "line": item["line"]}], "independent citation differs")
        # A bad trusted digest must not verify.
        bad = item["archive_sha256"][:-1] + ("0" if item["archive_sha256"][-1] != "0" else "1")
        control = subprocess.run(("node", str(tool / "veraphifiy.mjs"), "verify", *args[:-1], bad),
                                 cwd=tool, capture_output=True)
        require(control.returncode != 0, "bad digest unexpectedly verified")
        print(json.dumps(lookup))
    print("Two real source checkpoints independently replayed; incorrect trusted digest rejected.")


def browser(output):
    from playwright.sync_api import sync_playwright
    url = ("https://github.com/vixttha/README-HQ/blob/" + HISTORICAL +
           "/versions/v0.0.6/README.md?plain=1#L1")
    output.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        instance = p.chromium.launch(headless=True)
        print("Browser version:", instance.version)
        page = instance.new_page(viewport={"width": 1280, "height": 900})
        try:
            response = page.goto(url, wait_until="domcontentloaded", timeout=60000)
            require(response and response.status == 200, "GitHub page unavailable")
            # Modern GitHub may use a hidden fragment anchor and a separate visible
            # React code row. Wait for the actual source text, not anchor visibility.
            target = page.get_by_text("# README HQ v0.0.6", exact=True).filter(visible=True).first
            adjacent = page.get_by_text("This standalone version continues the README HQ line", exact=False).filter(visible=True).first
            target.wait_for(state="visible", timeout=30000)
            adjacent.wait_for(state="visible", timeout=15000)
            require(page.url.endswith("#L1") and "plain=1" in page.url, "line-mode URL lost")
            describe = """e => {
              let q=e; const r=[];
              for(let i=0;q&&i<8;i++,q=q.parentElement) {
                const c=getComputedStyle(q), a=getComputedStyle(q,'::before'), b=getComputedStyle(q,'::after');
                const rect=q.getBoundingClientRect();
                r.push({tag:q.tagName,cls:String(q.className),bg:c.backgroundColor,
                    before:a.backgroundColor,after:b.backgroundColor,width:rect.width,height:rect.height,
                    text:q.innerText?.slice(0,220)||''});
              }
              return r;
            }"""
            evidence = {"target":target.evaluate(describe), "adjacent":adjacent.evaluate(describe),
                        "url":page.url, "browser":instance.version}
            (output / "line-observation.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")
            page.screenshot(path=str(output / "source-line.png"))
            rows, near = evidence["target"], evidence["adjacent"]
            require(any("# README HQ v0.0.6" in x["text"] for x in rows), "rendered source text not witnessed")
            transparent = {"rgba(0, 0, 0, 0)", "transparent"}
            colors_near = {x[k] for x in near for k in ("bg","before","after")}
            classes_near = {x["cls"] for x in near}
            distinct = any(
                (any("highlight" in name.lower() or "selected-line" in name.lower()
                     for name in x["cls"].split()) and x["cls"] not in classes_near)
                or any(x[k] not in transparent | colors_near for k in ("bg","before","after"))
                for x in rows if x["width"] >= 250 and 0 < x["height"] <= 80)
            require(distinct, "line target exists but visual highlighting not distinguished")
            print("Rendered plain-mode source line and distinct highlighting witnessed.")
        finally:
            if not (output / "source-line.png").exists():
                page.screenshot(path=str(output / "source-line.png"))
            instance.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("install", "build", "replay", "browser"))
    parser.add_argument("--source", type=Path, default=Path.cwd())
    parser.add_argument("--tool", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    a = parser.parse_args()
    source, output = a.source.resolve(), a.output.resolve()
    if a.mode == "install":
        install(source, output)
    elif a.mode == "build":
        build(source, a.tool.resolve(), output)
    elif a.mode == "replay":
        replay(a.tool.resolve(), output)
    else:
        browser(output)
