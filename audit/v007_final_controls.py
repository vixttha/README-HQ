"""Bounded remaining controls; no changes to the selected release tree."""
import asyncio, copy, hashlib, importlib.util, json, os, platform, re, subprocess, sys, tempfile
from pathlib import Path
from unittest.mock import patch
ROOT=Path(sys.argv[1]).resolve()
ORG=Path(sys.argv[2]).resolve()
OUT=Path(sys.argv[3]).resolve()
PIN="87e29a8327c41486713d1f8a40a74543d4a4c399"
sys.path[:0]=[str(ROOT/"tests"),str(ROOT/"tools"),str(ROOT/"graphify-hq"),str(ROOT/"graphify-hq/template/v0.0.8")]
from test_readme_repairs import repository
from hq_data import GitTree
from check_readme_hq import check_registry,target_readme
from hq_navigation import parse_markdown
from hq_smoke import clean_git_environment
import evidence_map as em
from github_provenance import verify_pull_request,Page

def require(x,msg):
    if not x: raise ValueError(msg)

def reject(fn,phrase):
    try: fn()
    except ValueError as e: require(phrase in str(e),str(e))
    else: raise ValueError("expected rejection: "+phrase)

def git(path,*args):
    return subprocess.check_output(["git","-C",str(path),*args],env=clean_git_environment(),text=True).strip()

def provenance():
    repo="example/project"; source="a"*40; head="b"*40
    meta={"number":3,"state":"open","draft":False,"merged":False,"base":{"repo":{"full_name":repo},"ref":"main","sha":"c"*40},"head":{"repo":{"full_name":repo},"ref":"topic","sha":head},"merge_commit_sha":None}
    expected={"number":3,"source_branch":"topic"}
    def fetch(route):
        if route=="pulls/3": return meta
        if "/reviews?" in route:return Page([],False)
        if "/commits?" in route:return Page([{"sha":source},{"sha":head}],False)
        raise ValueError(route)
    require(verify_pull_request(repo,source,expected,fetch)["source_relation"]=="historical PR commit","history")
    require(verify_pull_request(repo,head,expected,fetch)["source_relation"]=="current head","head")
    def capped(route):
        if "/commits?" in route:
            page=int(route.rsplit("=",1)[1])
            return Page([{"sha":"d"*40}]* (50 if page==3 else 100),page<3)
        return fetch(route)
    reject(lambda:verify_pull_request(repo,source,expected,capped),"history may be truncated")
    changed=copy.deepcopy(meta);changed["head"]["sha"]="e"*40
    reads=iter((meta,changed))
    def moving(route):return next(reads) if route=="pulls/3" else fetch(route)
    reject(lambda:verify_pull_request(repo,head,expected,moving),"changed during provenance")
    bad=copy.deepcopy(meta);bad["head"]["repo"]["full_name"]="other/project"
    reject(lambda:verify_pull_request(repo,head,expected,lambda r:bad if r=="pulls/3" else fetch(r)),"source repository and branch")
    return {"cap_250_explicitly_unverified":True,"moving_head_rejected":True,"historical_vs_head":True,"unrelated_repository_rejected":True}

def feature_edges():
    with tempfile.TemporaryDirectory() as folder, repository({"README.md":"# One\n# Two\n# Three"}) as tree:
        cwd=Path.cwd()
        try:
            os.chdir(tree.root)
            spec={"repository":"example/project","source_commit":tree.commit,"title":"Control",
                  "features":[{"id":"demo","label":"Demo","documented_in":[{"path":"README.md","anchor":"# One"}],
                               "changed_in":[{"path":"README.md","anchor":"# Two"}],"tested_by":[{"path":"README.md","anchor":"# Three"}]}]}
            graph,receipt=em.build(em.validate_manifest(spec),Path(folder))
            asyncio.run(em.verify_mcp(graph,receipt))
            data=json.loads(graph.read_bytes())
            edge=next(x for x in data["links"] if x["relation"]=="documented_in")
            other=next(x for x in data["links"] if x["relation"]=="changed_in")
            edge["target"]=other["target"]
            graph.write_text(json.dumps(data),encoding="utf-8")
            changed={**receipt,"graph_sha256":hashlib.sha256(graph.read_bytes()).hexdigest()}
            reject(lambda:asyncio.run(em.verify_mcp(graph,changed)),"destinations differ")
        finally:os.chdir(cwd)
    return {"valid_feature_graph":True,"count_preserving_wrong_feature_destination_rejected":True}

def evidence_alias():
    tree=GitTree(ROOT)
    original=tree.read
    registry=json.loads(original("techniques/registry.json"))
    first=registry["techniques"][0]
    evidence=copy.deepcopy(first["evidence"][0])
    from urllib.parse import urlsplit,urlunsplit
    u=urlsplit(evidence["url"])
    evidence["url"]=urlunsplit((u.scheme,u.netloc,u.path,"plain=1",u.fragment))
    first["evidence"].append(evidence)
    errors=[]
    with patch.object(tree,"read",side_effect=lambda p,*a,**kw:json.dumps(registry).encode() if p=="techniques/registry.json" else original(p,*a,**kw)):
        check_registry(errors,tree)
    require(any("duplicate evidence content" in e for e in errors),repr(errors))
    baseline=[];check_registry(baseline,GitTree(ROOT));require(not baseline,repr(baseline))
    return {"same_blob_query_alias_cannot_inflate_corroboration":True,"baseline_valid":True}

def org():
    pin="fb20ad9c8a9705aa05d40751682beae2d094e0fe"
    tree=GitTree(ORG,pin)
    require(tree.entries()["README.org"][1]=="4fa4d633ca22a472f07fc0f67df851d95def5936","Org blob pin")
    errors,gaps=[],[]
    source,count=target_readme(tree,".",errors,gaps,"reference")
    require(source=="README.org" and count==0 and not errors and any("require review" in x for x in gaps),repr((source,count,errors,gaps)))
    with repository({"README.md":"# Example\n\nThis is a meaningful description."}) as normal:
        errors,gaps=[],[]
        require(target_readme(normal,".",errors,gaps,"reference")[0]=="README.md" and not errors,"markdown control")
    with repository({"LICENSE":"fixture"}) as missing:
        errors=[]
        require(target_readme(missing,".",errors,[],"reference")[0] is None and bool(errors),"missing control")
    return {"repository":"alphapapa/org-super-agenda","commit":pin,"path":"README.org","source_sha256":hashlib.sha256(tree.read("README.org")).hexdigest(),"coverage":"explicit unsupported format","markdown_and_missing_controls":True}

def autocrlf():
    with tempfile.TemporaryDirectory() as folder:
        dest=Path(folder)/"crlf"
        subprocess.run(["git","clone","-q","--no-local","--no-checkout",str(ROOT),str(dest)],check=True)
        git(dest,"config","core.autocrlf","true")
        git(dest,"checkout","--detach",PIN)
        require(not git(dest,"status","--porcelain"),"dirty fixture")
        cmd=[sys.executable,"graphify-hq/version_maps.py","--check"]
        ok=subprocess.run(cmd,cwd=dest,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        require(ok.returncode==0,ok.stdout[-1500:])
        path=dest/"graphify-hq/maps/v0.0.6/README.md"
        path.write_bytes(path.read_bytes()+b"\nDrift\n")
        fail=subprocess.run(cmd,cwd=dest,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        require(fail.returncode!=0 and "drift" in fail.stdout.lower(),fail.stdout[-1500:])
    return {"clean_autocrlf_build":True,"actual_drift_failed":True,"default_checkout_already_passed":True}

def formats():
    import version_maps as maps
    examples=[("README.md",1),("README.rst",2),("README.adoc",1)]
    for path,line in examples:
        rec={"title":"Fixture","summary":"Evidence"}
        body=maps.render_outline("v0.0.6","example/project",{"source_commit":"a"*40,"nodes":2,"edges":1},[(rec,[({"path":path},line)],({"path":path},line))])
        require(f"{path}?plain=1#L{line}" in body,path)
    return {"markdown_rst_asciidoc_source_mode":True,"pinned_real_coordinates_from_original_replay":True}

def streams():
    for enc in ("ascii:strict","utf-8:strict"):
        env={**os.environ,"PYTHONIOENCODING":enc}
        result=subprocess.run([sys.executable,"tools/check_readme_hq.py","--list"],cwd=ROOT,env=env,capture_output=True)
        require(result.returncode==0 and b"exact-revision-walkthrough [active]" in result.stdout,result.stderr[-500:])
    # A broken consumer stream must not result in a false success.
    process=subprocess.Popen([sys.executable,"tools/check_readme_hq.py","--list"],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    process.stdout.close()
    require(process.wait(timeout=30)!=0,"broken output falsely succeeded")
    return {"ascii_and_utf8":True,"closed_output_nonzero":True}

require(git(ROOT,"rev-parse","HEAD")==PIN,"candidate drift")
results={}
for key,fn in {"19":evidence_alias,"34":feature_edges,"44,59":provenance,"52":autocrlf,"123":formats,"131":org,"60":streams}.items():
    try:results[key]={"status":"passed",**fn()}
    except Exception as e:results[key]={"status":"failed","detail":type(e).__name__+": "+str(e)}
    print(json.dumps({key:results[key]},ensure_ascii=True),flush=True)
receipt={"candidate":PIN,"python":sys.version.split()[0],"run":os.environ.get("GITHUB_RUN_ID"),"attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),"os":platform.system(),"cases":results,"source_sha256":{p:hashlib.sha256(GitTree(ROOT).read(p)).hexdigest() for p in ["tools/check_readme_hq.py","graphify-hq/template/v0.0.8/evidence_map.py","graphify-hq/template/v0.0.8/github_provenance.py","graphify-hq/version_maps.py"]},"result":"passed" if all(x["status"]=="passed" for x in results.values()) else "failed"}
OUT.write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8")
print("V007_FINAL_CONTROLS "+json.dumps(receipt),flush=True)
sys.exit(0 if receipt["result"]=="passed" else 1)
