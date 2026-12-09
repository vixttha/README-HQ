import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "catalog.py"


class CatalogTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.script = self.root / "tools" / SCRIPT.name
        self.script.parent.mkdir()
        shutil.copyfile(SCRIPT, self.script)

    def invoke(self, *args, expected=0):
        result = subprocess.run([sys.executable, "-X", "utf8", str(self.script), *args],
                                capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def record(self, identity, title, directory="techniques", **metadata):
        data = {"title": title, "summary": "Help readers find their first result.", "tasks": ["quickstart"],
                "aliases": [], "tags": [], "status": "active", "evidence": "observed", **metadata}
        path = self.root / directory / (identity + ".md")
        path.parent.mkdir(exist_ok=True)
        path.write_text("<!-- catalog\n" + json.dumps(data) + "\n-->\n\n# " + title + "\n",
                        encoding="utf-8")
        return path

    def search(self, *args):
        return json.loads(self.invoke("search", *args, "--json").stdout)

    def test_empty_catalog_and_stale_index(self):
        self.invoke("check", expected=1)
        self.invoke("build")
        self.invoke("check")
        self.assertEqual(self.search()["total"], 0)
        self.record("example", "Example technique")
        self.assertIn("need regeneration", self.invoke("check", expected=1).stderr)
        self.invoke("build")
        self.invoke("check")

    def test_combination_and_retired_steps(self):
        self.record("navigation", "Relative links")
        self.record("first-result", "Expected first result")
        self.record("paired", "Navigation with result", "combinations", steps=["navigation", "first-result"])
        self.invoke("build")
        page = (self.root / "catalog/quickstart.md").read_text(encoding="utf-8")
        self.assertIn("](../techniques/navigation.md) → [", page)
        self.assertEqual(self.search("--kind", "combination")["results"][0]["steps"],
                         ["navigation", "first-result"])
        self.record("navigation", "Relative links", status="retired")
        self.assertIn("retired technique", self.invoke("check", expected=1).stderr)
        self.record("paired", "Navigation with result", "combinations", steps=["first-result", "unknown"])
        self.assertIn("missing technique step", self.invoke("check", expected=1).stderr)

    def test_duplicate_names_ids_and_invalid_metadata(self):
        self.record("one", "Relative links", aliases=["Café route"])
        path = self.record("two", "Cafe route")
        self.assertIn("also belongs", self.invoke("build", expected=1).stderr)
        path.unlink()
        duplicate = self.record("one", "Duplicate ID", "combinations", steps=["one", "two"])
        self.assertIn("duplicate record ID", self.invoke("build", expected=1).stderr)
        duplicate.unlink()
        invalid = self.record("invalid", "Invalid task", tasks=["missing"])
        self.assertIn("documented task IDs", self.invoke("build", expected=1).stderr)
        invalid.write_text('<!-- catalog\n{"title":"one","title":"two"}\n-->\n# Record\n', encoding="utf-8")
        self.assertIn("duplicate metadata key", self.invoke("build", expected=1).stderr)

    def test_accent_aliases_ranking_and_filters(self):
        self.record("cafe", "Café navigation", aliases=["Entry proof"], tasks=["quickstart", "verification"],
                    tags=["cross-project"], evidence="verified")
        self.record("competitor", "AAA entry place", summary="Help show proof.")
        self.record("old", "Old technique", status="retired", aliases=["Legacy guide"])
        self.assertEqual(self.search("CAFE")["results"][0]["id"], "cafe")
        self.assertEqual(self.search("entry proof")["results"][0]["id"], "cafe")
        self.assertEqual(self.search("cross pro", "--task", "verification", "--tag", "cross-project",
                                     "--evidence", "verified")["total"], 1)
        self.assertEqual(self.search("legacy")["total"], 0)
        self.assertEqual(self.search("legacy", "--status", "all")["total"], 1)
        self.assertEqual(self.search("missing phrase")["total"], 0)
        self.assertEqual(self.search("--limit", "1", "--offset", "2")["results"], [])
        self.invoke("search", "--offset", "-1", expected=2)

    def test_static_json_index_and_use_case_search(self):
        cue = "The workspace needs a separate restore destination."
        path = self.record("restore", "Verify a restore", use_when=cue)
        self.assertIn("must match", self.invoke("build", expected=1).stderr)
        with path.open("a", encoding="utf-8") as output:
            output.write(f"\n**Use when.** {cue}\n")
        self.invoke("build")
        self.invoke("check")
        index = self.root / "catalog" / "index.json"
        entries = json.loads(index.read_text(encoding="utf-8"))
        self.assertEqual(entries["schema_version"], 1)
        self.assertEqual(entries["paths_relative_to"], "repository-root")
        self.assertEqual(entries["records"], self.search("separate restore destination")["results"])
        self.assertEqual(entries["records"][0]["path"], "techniques/restore.md")
        index.write_text("{}\n", encoding="utf-8")
        self.assertIn("index.json", self.invoke("check", expected=1).stderr)

    def test_catalog_grows_from_10_to_1000_records(self):
        for i in range(10):
            self.record(f"fixture-{i:04}", f"Fixture {i:04}", tags=["synthetic"])
        self.invoke("build")
        self.invoke("check")
        self.assertEqual(self.search("fixture")["total"], 10)
        for i in range(10, 1000):
            self.record(f"fixture-{i:04}", f"Fixture {i:04}", tags=["synthetic"])
        self.invoke("build")
        self.invoke("check")
        result = self.search("fixture", "--limit", "25", "--offset", "975")
        self.assertEqual(result["total"], 1000)
        self.assertEqual(len(result["results"]), 25)
        self.assertEqual(result["results"][0]["id"], "fixture-0975")
        self.assertEqual(result["results"][-1]["id"], "fixture-0999")
        entries = json.loads((self.root / "catalog/index.json").read_text(encoding="utf-8"))["records"]
        self.assertEqual(len(entries), 1000)
        finder = (self.root / "catalog/search.md").read_text(encoding="utf-8")
        self.assertEqual(finder.count("](../techniques/fixture-"), 1000)
        self.assertIn("synthetic", finder)
        catalog = self.root / "catalog"
        task_pages = sorted(catalog.glob("quickstart*.md"))
        self.assertEqual(len(task_pages), 10)
        self.assertEqual(sum(page.read_text(encoding="utf-8").count("](../techniques/fixture-")
                             for page in task_pages), 1000)
        self.assertIn("[10](quickstart-10.md)", (catalog / "quickstart.md").read_text(encoding="utf-8"))
        for item in (self.root / "techniques").glob("*.md"):
            if item.name != "fixture-0000.md":
                item.unlink()
        self.invoke("build")
        self.invoke("check")
        self.assertFalse((catalog / "quickstart-10.md").exists())

    def test_long_browser_finder_splits_and_preserves_records(self):
        for i in range(250):
            aliases = [f"{'漢' * 70} {i:04} {j:02}" for j in range(12)]
            self.record(f"wide-{i:04}", f"Wide {i:04}", aliases=aliases)
        self.invoke("build")
        finder_pages = list((self.root / "catalog").glob("search*.md"))
        self.assertGreater(len(finder_pages), 1)
        self.assertTrue(all(page.stat().st_size < 230_000 for page in finder_pages))
        self.assertEqual(sum(page.read_text(encoding="utf-8").count("](../techniques/wide-")
                             for page in finder_pages), 250)
        self.assertEqual(self.search("wide")["total"], 250)

    def test_large_combination_and_preset_resolution(self):
        ids = [f"step-{i:02}" for i in range(57)]
        for identity in ids:
            self.record(identity, f"Technique {identity}")
        self.record("large", "Large combination", "combinations", steps=ids)
        self.record("preset-cli", "CLI strategy", "presets", steps=["large", ids[0]], tags=["cli"])
        self.invoke("build")
        self.invoke("check")
        result = json.loads(self.invoke("resolve", "preset-cli", "--json").stdout)
        self.assertEqual([r["id"] for r in result["techniques"]], ids)
        self.assertEqual(self.search("--kind", "preset")["total"], 1)
        selection = json.loads(self.invoke("recommend", "cli", "--json").stdout)
        self.assertEqual([r["id"] for r in selection["results"]], ["preset-cli"])
        self.assertEqual(json.loads(self.invoke("recommend", "other", "--json").stdout)["results"], [])
        self.record("large", "Large combination", "combinations", steps=ids, status="retired")
        self.assertIn("retired combination", self.invoke("check", expected=1).stderr)

    def test_preset_cannot_reference_preset_or_missing_record(self):
        self.record("one", "Technique one")
        self.record("two", "Technique two")
        self.record("preset-a", "Preset A", "presets", steps=["one", "two"])
        self.record("preset-b", "Preset B", "presets", steps=["preset-a", "one"])
        self.assertIn("missing technique or combination step", self.invoke("build", expected=1).stderr)
        self.record("preset-b", "Preset B", "presets", steps=["one", "missing"])
        self.assertIn("missing technique or combination step", self.invoke("build", expected=1).stderr)
        self.record("preset-b", "Preset B", "presets", steps=["one", "one"])
        self.assertIn("duplicate entries", self.invoke("build", expected=1).stderr)

    def test_standalone_library_adoption(self):
        source = SCRIPT.parent.parent
        if not (source / "versions" / "v0.0.8.json").is_file():
            self.skipTest("expanded source catalog not present")
        for name in ("techniques", "combinations", "presets", "versions"):
            shutil.copytree(source / name, self.root / name)
        self.invoke("build")
        self.invoke("check")
        indexed = json.loads((self.root / "catalog" / "index.json").read_text(encoding="utf-8"))["records"]
        by_id = {r["id"]: r for r in indexed}
        baseline = json.loads((self.root / "versions" / "v0.0.1.json").read_text(encoding="utf-8"))
        self.assertEqual(len(baseline["technique_ids"]), 144)
        self.assertTrue(all(by_id[i]["kind"] == "technique" for i in baseline["technique_ids"]))
        for version, field, kind in (("v0.0.2", "technique_ids", "technique"),
                                     ("v0.0.3", "combination_ids", "combination"),
                                     ("v0.0.4", "preset_ids", "preset")):
            manifest = json.loads((self.root / "versions" / f"{version}.json").read_text(encoding="utf-8"))
            self.assertEqual(len(manifest[field]), len(set(manifest[field])))
            self.assertTrue(all(by_id[i]["kind"] == kind for i in manifest[field]))
        for record in indexed:
            if record["kind"] == "preset" and record["status"] == "active":
                result = json.loads(self.invoke("resolve", record["id"], "--json").stdout)
                ids = [r["id"] for r in result["techniques"]]
                self.assertGreaterEqual(len(ids), 2)
                self.assertEqual(len(ids), len(set(ids)))
        resolved = json.loads(self.invoke("resolve", "readme-hq-unified-master", "--json").stdout)
        self.assertEqual(len(resolved["techniques"]), 57)
        for tag in ("cli", "game", "bnai"):
            found = json.loads(self.invoke("recommend", tag, "--json").stdout)
            self.assertTrue(found["results"])
        for tag, identity in (("research", "preset-research-grade"), ("verification", "preset-evidence-first")):
            found = json.loads(self.invoke("recommend", tag, "--task", "verification", "--json").stdout)
            self.assertIn(identity, [r["id"] for r in found["results"]])
        self.assertEqual(json.loads(self.invoke("recommend", "utility", "--task", "verification", "--json").stdout)["results"], [])
        self.assertFalse((self.root / ".git").exists())
        self.assertFalse((self.root / "distribution").exists())

    def test_portfolio_design_family(self):
        source = SCRIPT.parent.parent
        manifest_path = source / "versions" / "v0.1.1.json"
        if not manifest_path.is_file():
            self.skipTest("portfolio design family not present")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for name in ("techniques", "combinations", "presets", "versions"):
            shutil.copytree(source / name, self.root / name)
        self.invoke("build")
        self.invoke("check")
        records = json.loads((self.root / "catalog/index.json").read_text(encoding="utf-8"))["records"]
        by_id = {r["id"]: r for r in records}
        design = manifest["source_design"]
        small = design["small_combinations"]
        self.assertEqual(len(small), 50)
        self.assertEqual(len({frozenset(r["steps"]) for r in small}), 50)
        placements = [step for row in small for step in row["steps"]]
        self.assertEqual(len(placements), 200)
        self.assertEqual(len(set(placements)), 107)
        for row in small:
            self.assertEqual(by_id[row["id"]]["steps"], row["steps"])
            self.assertEqual(len(row["steps"]), 4)
        for mega in design["mega_combinations"]:
            expected = list(dict.fromkeys(s for c in mega["components"] for s in by_id[c]["steps"]))
            self.assertEqual(by_id[mega["id"]]["steps"], expected)
            self.assertEqual(len(expected), mega["distinct_techniques"])
        master = json.loads(self.invoke("resolve", design["master_preset"], "--json").stdout)
        self.assertEqual([r["id"] for r in master["techniques"]], list(dict.fromkeys(placements)))
        self.assertEqual(len(master["techniques"]), 107)
        for key, kind in (("new_technique_ids", "technique"), ("new_combination_ids", "combination"),
                          ("new_preset_ids", "preset")):
            self.assertTrue(all(by_id[i]["kind"] == kind for i in manifest[key]))

    def test_specialist_expansion(self):
        source = SCRIPT.parent.parent
        manifest_path = source / "versions" / "v0.1.2.json"
        if not manifest_path.is_file():
            self.skipTest("specialist expansion not present")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for name in ("techniques", "combinations", "presets", "versions"):
            shutil.copytree(source / name, self.root / name)
        self.invoke("build")
        self.invoke("check")
        records = json.loads((self.root / "catalog/index.json").read_text(encoding="utf-8"))["records"]
        by_id = {r["id"]: r for r in records}
        for field, kind in (("new_technique_ids", "technique"), ("new_combination_ids", "combination"),
                            ("new_preset_ids", "preset")):
            self.assertEqual(len(manifest[field]), len(set(manifest[field])))
            self.assertTrue(all(by_id[i]["kind"] == kind for i in manifest[field]))
        for identity in manifest["new_combination_ids"]:
            selected = frozenset(by_id[identity]["steps"])
            self.assertEqual(sum(r["kind"] == "combination" and frozenset(r.get("steps", [])) == selected
                                 for r in records), 1, identity)
        for identity in manifest["new_preset_ids"]:
            result = json.loads(self.invoke("resolve", identity, "--json").stdout)
            ids = [r["id"] for r in result["techniques"]]
            self.assertGreaterEqual(len(ids), 2)
            self.assertEqual(len(ids), len(set(ids)))

    def test_research_expansion_roster(self):
        source = SCRIPT.parent.parent
        manifest_path = source / "versions" / "v0.1.3.json"
        if not manifest_path.is_file():
            self.skipTest("research expansion not present")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for name in ("techniques", "combinations", "presets", "versions"):
            shutil.copytree(source / name, self.root / name)
        self.invoke("build")
        self.invoke("check")
        records = json.loads((self.root / "catalog/index.json").read_text(encoding="utf-8"))["records"]
        by_id = {r["id"]: r for r in records}
        new_ids = manifest["new_technique_ids"]
        self.assertEqual(len(new_ids), 299)
        self.assertEqual(len(set(new_ids)), 299)
        self.assertTrue(all(by_id[i]["kind"] == "technique" for i in new_ids))
        self.assertGreaterEqual(sum(r["kind"] == "technique" for r in records), 500)
        # Keep v0.1.3's fixed roster while allowing manifest-declared extensions.
        all_research_ids = set(new_ids)
        previous = manifest
        for path in sorted((source / "versions").glob("v0.1.*.json"),
                           key=lambda p: int(p.stem.rsplit(".", 1)[1])):
            if int(path.stem.rsplit(".", 1)[1]) <= 3:
                continue
            extension = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(extension["previous"], previous["version"])
            if "new_technique_ids" not in extension:
                previous = extension
                continue
            added = extension["new_technique_ids"]
            self.assertEqual(len(added), len(set(added)))
            self.assertFalse(all_research_ids.intersection(added))
            self.assertTrue(all(by_id[i]["kind"] == "technique" for i in added))
            self.assertEqual(extension["counts"]["techniques"],
                             previous["counts"]["techniques"] + len(added))
            self.assertEqual(extension["counts"]["total"],
                             sum(extension["counts"][k] for k in ("techniques", "combinations", "presets")))
            all_research_ids.update(added)
            previous = extension
        tagged_ids = {r["id"] for r in records
                      if r["kind"] == "technique" and "research-expansion" in r["tags"]}
        self.assertEqual(tagged_ids, all_research_ids)
        self.assertEqual(self.search("--tag", "research-expansion", "--kind", "technique", "--status", "all")["total"],
                         len(all_research_ids))
        self.assertEqual(sum(r["kind"] == "technique" for r in records),
                         previous["counts"]["techniques"])
        for identity in all_research_ids:
            body = (self.root / by_id[identity]["path"]).read_text(encoding="utf-8")
            for heading in ("**Use when.**", "**Problem.**", "**Practice.**",
                            "**Example (illustrative).**", "**Limits.**", "**Result to check.**", "**Evidence.**"):
                self.assertTrue(any(line.startswith(heading + ' ') and line[len(heading):].strip()
                                    for line in body.splitlines()), f'{identity}: missing or empty {heading}')


    def test_retired_replacement_and_short_query(self):
        self.record("canonical", "Canonical guide", tags=["javascript"], evidence="verified")
        self.record("legacy", "Legacy guide", status="retired", replacement="canonical")
        self.record("json", "JSON format", tags=["json"])
        self.invoke("build")
        self.assertEqual(self.search("js")["results"][0]["id"], "canonical")
        self.assertEqual(self.search("js")["total"], 1)
        result = json.loads(self.invoke("resolve", "legacy", "--json").stdout)
        self.assertEqual([r["id"] for r in result["techniques"]], ["canonical"])
        self.record("legacy", "Legacy guide", status="retired", replacement="missing")
        self.assertIn("replacement must be", self.invoke("build", expected=1).stderr)

    def test_maintenance_manifest_and_map(self):
        self.record("one", "First guide")
        self.record("two", "Second guide")
        (self.root / "versions").mkdir()
        manifest = self.root / "versions" / "v0.1.11.json"
        data = {"inventory_schema": 1, "version": "v0.1.11",
                "counts": {"techniques": 2, "combinations": 0, "presets": 0, "total": 2},
                "technique_ids": ["one", "two"]}
        manifest.write_text(json.dumps(data), encoding="utf-8")
        mapping = self.root / "TECHNIQUE-MAP.md"
        mapping.write_text("[One](techniques/one.md)\n[Two](techniques/two.md)\n", encoding="utf-8")
        self.invoke("build")
        self.invoke("check")
        mapping.write_text("[One](techniques/one.md)\n[One](techniques/one.md)\n", encoding="utf-8")
        self.assertIn("technique map", self.invoke("check", expected=1).stderr)
        mapping.unlink()
        data["counts"]["presets"] = 1
        manifest.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("inventory counts", self.invoke("check", expected=1).stderr)


    def test_exact_names_and_compound_synonyms(self):
        self.record("literal-js", "Literal JS", aliases=["JS"], tags=["cli"])
        self.record("javascript-cache", "JavaScript cache", tags=["javascript"])
        self.record("kube-storage", "Kubernetes storage", tags=["kubernetes", "storage"])
        self.record("json-format", "JSON format", tags=["json"])
        self.record("old-storage", "Legacy storage", status="retired", replacement="kube-storage")
        self.invoke("build")
        self.assertEqual(self.search("JS")["results"][0]["id"], "literal-js")
        self.assertEqual(self.search("js cache")["results"][0]["id"], "javascript-cache")
        self.assertEqual(self.search("k8s storage")["results"][0]["id"], "kube-storage")
        self.assertNotIn("json-format", [r["id"] for r in self.search("JS")["results"]])
        self.assertEqual(self.search("old-storage")["results"][0]["id"], "kube-storage")
        self.assertEqual(self.search("old-storage", "--status", "all")["results"][0]["id"], "old-storage")
        self.assertEqual(self.search("old-storage", "--tag", "cli")["total"], 0)
        self.assertIn("../techniques/kube-storage.md", (self.root / "catalog/retired.md").read_text(encoding="utf-8"))

    def test_maintenance_inventory_allows_a_later_declared_version(self):
        self.record("one", "First guide")
        self.record("two", "Second guide")
        (self.root / "versions").mkdir()
        old = {"inventory_schema": 1, "version": "v0.1.11",
               "counts": {"techniques": 1, "combinations": 0, "presets": 0, "total": 1},
               "technique_ids": ["one"]}
        new = {"version": "v0.1.12",
               "counts": {"techniques": 2, "combinations": 0, "presets": 0, "total": 2},
               "new_technique_ids": ["two"]}
        for manifest in (old, new):
            (self.root / "versions" / (manifest["version"] + ".json")).write_text(
                json.dumps(manifest), encoding="utf-8")
        self.invoke("build")
        self.invoke("check")
        (self.root / "techniques/one.md").unlink()
        self.record("three", "Third guide")
        self.assertIn("historical maintenance technique roster", self.invoke("build", expected=1).stderr)


if __name__ == "__main__":
    unittest.main()
