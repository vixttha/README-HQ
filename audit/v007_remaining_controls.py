"""Read-only acceptance controls for remaining original criteria.
All mutations occur in temporary fixtures; no production write or release authority.
"""
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
PIN = "ee4f9aaa328c8ac4fb84f952945b7089d7cd5c23"
assert subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip() == PIN
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "tools"), str(ROOT / "graphify-hq"), str(ROOT / "graphify-hq/template/v0.0.8")]
from test_readme_repairs import repository, ReaderTests
from hq_data import GitTree, parse_json
from hq_navigation import parse_markdown, check_document, PARSER
from check_readme_hq import target_readme, check_history, check_registry, evidence_identity
import hq_smoke
import verify_plan
if platform.system() != "Windows":
    import version_maps as maps
    from evidence_map import valid_branch, read_manifest

def require(value, message):
    if not value:
        raise ValueError(message)

def reject(fn, message):
    try:
        fn()
    except ValueError as e:
        require(message in str(e), str(e))
    else:
        raise ValueError("missing rejection: " + message)

def run_test(name):
    t = ReaderTests(name)
    result = __import__("unittest").TestResult()
    t.run(result)
    require(result.wasSuccessful(), repr(result.errors + result.failures))

def table():
    record = {"title":"Title | detail", "summary":"Summary | meaning"}
    text = maps.render_outline("v0.0.6", "example/project", {"source_commit":"a"*40,"nodes":2,"edges":1}, [(record, [({"path":"README.md"},1)], ({"path":"README.md"},1))])
    tokens = PARSER.parse(text)
    cells = [tokens[i+1].children[0].content for i,x in enumerate(tokens[:-1]) if x.type == "td_open"]
    require(cells[:2] == [record["title"], record["summary"]], repr(cells))
    require(len(cells)==3, repr(cells))
    return {"rendered_cells":3,"title_and_summary":cells[:2]}

def homepage():
    for files, expected in [
        ({"README.md":"# Root","docs/README.md":"# Docs"," .github/README.md":"ignored"," .github/guide.md":"ignored",
          ".github/README.md":"# Published\n\nThis is a meaningful project description.\n\n[Guide](guide.md)",".github/guide.md":"# Guide"}, ".github/README.md"),
        ({"docs/README.md":"# Docs\n\nThis is a meaningful project description.\n\n[Guide](guide.md)","docs/guide.md":"# Guide"},"docs/README.md"),
        ({"LICENSE":"fixture"}, None)]:
        with repository(files) as tree:
            errors,gaps=[],[]
            source,count=target_readme(tree,".",errors,gaps,"reference")
            require(source==expected,repr(source))
            require((not errors and count==1) if expected else (bool(errors) and count==0),repr(errors))
    return {"competing_homepages":True,"docs_only_relative_links":True,"missing_reported":True}

def tracked():
    with repository({"README.md":"# Fixture\n\n[Good](Guide.md)\n[Wrong](guide.md)\n[Untracked](local.md)\n","Guide.md":"# Guide"}) as tree:
        (tree.root/"local.md").write_text("untracked",encoding="utf-8")
        errors,gaps=[],[]
        require(check_document(tree,"README.md",errors,gaps)==1,repr(errors))
        require(len(errors)==2 and any("guide.md" in e for e in errors) and any("local.md" in e for e in errors),repr(errors))
    run_test("test_fetched_repository_refs_are_resolved_without_a_local_branch")
    return {"untracked_and_wrong_case_rejected":True,"explicit_ref_controls":True}

def malformed():
    with repository({"README.md":"# Fixture\n\n<a href=\"https://[broken\">Broken URL</a>\n\n[Missing](missing.md)\n\n[Good](guide.md)\n","guide.md":"# Guide"}) as tree:
        errors,gaps=[],[]
        require(check_document(tree,"README.md",errors,gaps)==1,repr(errors))
        require(len(errors)==2 and all("README.md:" in e for e in errors),repr(errors))
        return {"independent_diagnostics":errors}

def learning():
    spec=importlib.util.spec_from_file_location("intake_review",ROOT/"learning/intake.py")
    intake=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(intake)
    with repository({"README.md":"# Evidence\n\nA second line.\n"}) as tree, repository({
         "techniques/sample.md":'<!-- catalog\n{"status":"active"}\n-->\n# Sample\n',
         "techniques/another.md":'<!-- catalog\n{"status":"active"}\n-->\n# Another\n',
         "combinations/sample-combo.md":'<!-- catalog\n{"status":"active","steps":["sample","another"]}\n-->\n# Combo\n'}) as catalog:
        tree.git("remote","add","origin","https://github.com/example/project.git")
        catalog.git("remote","add","origin","https://github.com/vixttha/README-HQ.git")
        def fetch(route):
            if "/commits/" in route:
                return {"sha":route.rsplit("/",1)[-1]}
            if "/compare/" in route:
                return {"status":"ahead"}
            return {"private":False,"visibility":"public","full_name":route,"id":17 if route=="example/project" else 1463992109}
        source={"id":"one","checkout":str(tree.root),"ref":"HEAD","repository":"example/project","path":"README.md","line":1,"anchor":"# Evidence","visibility":"public"}
        request={"visibility":"public","catalog":{"checkout":str(catalog.root),"commit":catalog.commit},"sources":[source],
                 "target":{**source,"audience":"developer","capability":"reader"},"selected":["one"],
                 "findings":[{"source":"one","candidate":{"problem":"Reader cannot find action","practice":"Point to action","outcome":"Discoverable action"},
                              "combination":"sample-combo","decision":"adapt","rationale":"Match reader goal"}]}
        dest=tree.root/"receipts"
        first=intake.record_intake(request,dest,fetch=fetch)
        before=first.read_bytes()
        rec=json.loads(before)
        require(first==intake.record_intake(request,dest,fetch=fetch),"non-idempotent receipt")
        require(rec["candidates"][0]["state"]=="review-required" and rec["candidates"][0]["evidence"]["commit"]==tree.commit,"candidate provenance")
        require(rec["recommendations"][0]["catalog_record"]["steps"]==["sample","another"],"combination")
        require(rec["target"]["commit"]==tree.commit and rec["target"]["audience"]=="developer","target identity")
        wrong=copy.deepcopy(request); wrong["target"]["anchor"]="nonexistent"
        reject(lambda:intake.record_intake(wrong,dest,fetch=fetch),"anchor does not match")
        wrong=copy.deepcopy(request); wrong["findings"][0]["candidate"]["copied_material"]=True
        reject(lambda:intake.record_intake(wrong,dest,fetch=fetch),"rights review")
        require(len(list(dest.glob("*.json")))==1,"invalid input wrote a receipt")
        tree.git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","--allow-empty","-qm","Move HEAD")
        after=intake.record_intake(request,dest,fetch=fetch)
        require(first!=after and first.read_bytes()==before,"moving HEAD changed frozen receipt")
        require(json.loads(after.read_bytes())["sources"][0]["commit"]==GitTree(tree.root).commit,"new pin")
        return {"idempotent":True,"candidate_history":True,"target_negative":True,"copied_material_rejected":True,
                "moving_head_preserves_original":True,"old_sha256":hashlib.sha256(before).hexdigest(),"new_sha256":hashlib.sha256(after.read_bytes()).hexdigest()}

def json_keys():
    bad=b'{"outer":{"x":1,"x":2}}'
    for name in ("registry.json","archive.json","catalog.json"):
        reject(lambda:parse_json(bad,name),name+": repeated JSON key 'x'")
    if platform.system() != "Windows":
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"manifest.json"
            path.write_bytes(bad)
            reject(lambda:read_manifest(path),"duplicate object key 'x'")
    return {"nested_duplicate_rejected":True,"graphify_manifest_checked":platform.system() != "Windows"}

def history():
    source=GitTree(ROOT)
    paths={name:source.read(name) for name,(mode,_) in source.entries().items() if name.startswith("history/") and mode=="100644"}
    # Preserve the independent inventory, then remove a real archived WebP and its manifest entry.
    inv=json.loads(paths["history/source-inventory.json"])
    snapshot=next(row for row in inv["snapshots"] if any(x["path"].endswith(".webp") for x in row["files"]))
    image=next(x for x in snapshot["files"] if x["path"].endswith(".webp"))
    removed=snapshot["directory"]+"/"+image["path"]
    del paths[removed]
    manifest=json.loads(paths["history/sources.json"])
    matching=next(row for row in manifest["snapshots"] if row["directory"]==snapshot["directory"])
    matching["files"]=[x for x in matching["files"] if x["path"]!=image["path"]]
    paths["history/sources.json"]=json.dumps(manifest).encode()
    # Use actual Git tree with its original modes, including executable historical files.
    with tempfile.TemporaryDirectory() as folder:
        dest=Path(folder)/"repo"
        subprocess.run(["git","clone","-q","--no-local",str(ROOT),str(dest)],check=True)
        tree=GitTree(dest)
        errors=[]
        check_history(errors,tree)
        require(not errors,repr(errors))
        (dest/removed).unlink()
        (dest/"history/sources.json").write_bytes(paths["history/sources.json"])
        tree.git("add","-A")
        tree.git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","Coordinated deletion")
        errors=[]
        check_history(errors,GitTree(dest))
        require(any(removed in e for e in errors) and any("source manifest" in e for e in errors),repr(errors))
    return {"removed_path":removed,"coordinated_deletion_rejected":True}

def plan():
    baseline=verify_plan.read_json(verify_plan.GRAPH/"manifest.json")
    for field,value in [("label","Unrelated title"),("changed_in",baseline["features"][1]["changed_in"]),("tested_by",baseline["features"][1]["tested_by"])]:
        altered=copy.deepcopy(baseline)
        altered["features"][0][field]=value
        if altered==baseline: continue
        original=verify_plan.read_json
        with patch.object(verify_plan,"read_json",side_effect=lambda p:altered if p==verify_plan.GRAPH/"manifest.json" else original(p)):
            reject(lambda:verify_plan.verify(False),"unrelated label")
    original=Path.read_text
    index=verify_plan.GRAPH/"README.md"
    for bad in ("missing.json","assurance/graph.json"):
        with patch.object(Path,"read_text",lambda p,*a,**kw:original(p,*a,**kw).replace("](graph.json)","]("+bad+")",1) if p==index else original(p,*a,**kw)):
            reject(lambda:verify_plan.verify(False),"index does not link")
    verify_plan.verify(False)
    return {"canonical_fields_and_index_negative_controls":True}

def anchors():
    lines=["```md","# Fake","```","    # Indented","# Real","## v0.0.6"]
    require(maps.heading_rows("README.md",lines)==[4,5],"fenced or indented heading selected")
    for name in ("_docs","_docs/nested","release/next"):
        require(valid_branch(name),name)
    for name in ("docs/../nested","bad..ref","bad ref"):
        require(not valid_branch(name),name)
    return {"rendered_headings_only":True,"git_valid_names":True}

controls={"10":table,"13":homepage,"16":tracked,"29":malformed,"21,22,30,55":learning,"37":json_keys,"39":history,"50,51":plan,"26,49":anchors}
if platform.system() == "Windows":
    for key in ("10","26,49"):
        controls.pop(key)
report={"candidate":PIN,"os":platform.system(),"python":sys.version.split()[0],"run":os.environ.get("GITHUB_RUN_ID"),"attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),"cases":{},"skipped":["10","26,49","Graphify manifest"] if platform.system()=="Windows" else []}
for key,fn in controls.items():
    try:
        report["cases"][key]={"status":"passed",**fn()}
    except Exception as e:
        report["cases"][key]={"status":"failed","diagnostic":type(e).__name__+": "+str(e)}
    print(json.dumps({key:report["cases"][key]},ensure_ascii=False),flush=True)
report["source_sha256"]={p:hashlib.sha256(GitTree(ROOT).read(p)).hexdigest() for p in ["tools/check_readme_hq.py","tools/hq_data.py","tools/hq_navigation.py","learning/intake.py","tools/verify_plan.py","graphify-hq/version_maps.py","graphify-hq/template/v0.0.8/evidence_map.py"]}
report["result"]="passed" if all(x["status"]=="passed" for x in report["cases"].values()) else "failed"
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print("V007_REVIEW_RECEIPT "+json.dumps(report,ensure_ascii=True),flush=True)
sys.exit(0 if report["result"]=="passed" else 1)
