"""Remaining exact v0.0.7 acceptance controls; all mutation is disposable."""
import base64, copy, hashlib, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit, unquote
from unittest.mock import patch

ROOT=Path(sys.argv[1]).resolve()
OUT=Path(sys.argv[2]).resolve()
PIN="87e29a8327c41486713d1f8a40a74543d4a4c399"
sys.path[:0]=[str(ROOT/"tests"),str(ROOT/"tools"),str(ROOT/"graphify-hq/template/v0.0.8")]
from test_readme_repairs import repository
from hq_data import GitTree, physical_lines
from check_readme_hq import target_readme, check_registry
import check_readme_hq as reader

def need(ok,message):
    if not ok: raise ValueError(message)

def command(*args, cwd=ROOT):
    return subprocess.run([str(a) for a in args],cwd=cwd,text=True,capture_output=True,check=False)

def api(route):
    req=Request("https://api.github.com/"+route,headers={"User-Agent":"README-HQ-v007-acceptance","Accept":"application/vnd.github+json"})
    with urlopen(req,timeout=25) as response:
        return json.load(response)

def quality():
    cases=[
        ("empty","", "application","meaningful project description"),
        ("title-only","# Fixture\n","application","meaningful project description"),
        ("placeholder","# Fixture\n\nTODO: Explain the actual implementation.\n","application","placeholder"),
        ("no-action","# Fixture\n\nA meaningful project description that explains its purpose.\n","application","no discoverable first action"),
        ("over-limit","# Fixture\n\n"+("Description of the fixture.\n\n"*20000),"reference","500 KiB"),
        ("valid-reference","# Fixture\n\nA meaningful project description for reference readers.\n","reference",None),
        ("valid-application","# Fixture\n\nA meaningful project description for application readers.\n\n## Quickstart\n\n```sh\npython run.py\n```\n","application",None),
    ]
    result={}
    for name,body,profile,expected in cases:
        with repository({"README.md":body}) as tree:
            errors,gaps=[],[]
            target_readme(tree,".",errors,gaps,profile)
            need(any("editorial quality and material claims" in g for g in gaps),name+" no editorial gap")
            need(any(expected in e for e in errors) if expected else not errors,repr((name,errors)))
            result[name]=errors
    for p in ("README-GUIDE.md","distribution/README-GUIDE.md"):
        guide=GitTree(ROOT).read(p).decode().casefold()
        need("prerequisites" in guide and ("claims" in guide or "claim" in guide),p)
    return {"cases":result,"prerequisites_and_claims":"human/agent review explicitly required, not automated truth verification"}

def mechanisms():
    tree=GitTree(ROOT)
    source=tree.read
    registry=json.loads(source("techniques/registry.json"))
    errors=[];check_registry(errors,tree);need(not errors,repr(errors))
    cases={}
    for status in ("active","retired"):
        data=copy.deepcopy(registry)
        duplicate=copy.deepcopy(data["techniques"][0])
        duplicate.update(id="synthetic-alternate-mechanism",title="Synthetic alternate title",outcome_key="synthetic-alternate-outcome",outcome="Synthetic alternate result wording.",aliases=["synthetic alternate alias"],status=status)
        data["techniques"].append(duplicate)
        errors=[]
        with patch.object(tree,"read",side_effect=lambda p,*a,**k:json.dumps(data).encode() if p=="techniques/registry.json" else source(p,*a,**k)):
            check_registry(errors,tree)
        need(any("mechanism duplicates" in e and "synthetic-alternate-mechanism" in e for e in errors),repr(errors))
        cases[status]=errors
    guide=source("techniques/README.md").decode()
    agent=source("AGENTS.md").decode()
    need("semantic overlap requires review" in guide and "Add evidence and aliases to an existing record" in agent,"semantic disposition instructions missing")
    return {"baseline_valid":True,"duplicate_active_and_retired":cases,"semantic_review":"manual; existing canonical ID and aliases retained"}

def inventory():
    tree=GitTree(ROOT)
    raw=tree.read
    inv=json.loads(raw("techniques/public-source-inventory.json"))
    reg=json.loads(raw("techniques/registry.json"))
    repo=api("repos/vixttha/README-HQ")
    need(repo["private"] is False and repo["visibility"]=="public" and repo["full_name"].casefold()=="vixttha/readme-hq","public identity")
    item=api("repos/vixttha/README-HQ/contents/README.md?ref="+PIN)
    data=base64.b64decode(item["content"])
    blob=hashlib.sha1(("blob "+str(len(data))+"\0").encode()+data).hexdigest()
    need(item["type"]=="file" and item["sha"]==blob==tree.entries()["README.md"][1] and data==raw("README.md"),"independent public content mismatch")
    row=["vixttha/readme-hq",PIN,"README.md",blob,hashlib.sha256(data).hexdigest(),len(physical_lines(data.decode()))]
    need(tuple(row[:3]) not in {tuple(x[:3]) for x in inv},"already in snapshot")
    inv.append(row)
    reg["techniques"][0]["evidence"].append({"url":"https://github.com/vixttha/README-HQ/blob/"+PIN+"/README.md#L1","status":"observed"})
    proposed=json.dumps(inv).encode()
    def modified(p,*args,**kwargs):
        if p=="techniques/public-source-inventory.json":return proposed
        if p=="techniques/registry.json":return json.dumps(reg).encode()
        return raw(p,*args,**kwargs)
    with patch.object(tree,"read",side_effect=modified):
        try:check_registry([],tree)
        except ValueError as e:need("independently reviewed snapshot" in str(e),str(e))
        else:raise ValueError("unapproved snapshot passed")
        # Test-only substitution of the reviewed digest after independently checking public bytes.
        # No actual catalog or validator constant is changed.
        with patch.object(reader,"PUBLIC_INVENTORY_SHA256",hashlib.sha256(proposed).hexdigest()):
            errors=[];check_registry(errors,tree);need(not errors,repr(errors))
    return {"public_row":row,"unapproved_addition_rejected":True,"independently_checked_fixture_accepted_after_test_only_digest_review":True,"archive_unchanged":True}

def provenance():
    tree=GitTree(ROOT)
    source=tree.read("README.md").decode().splitlines()[0]
    spec={"repository":"vixttha/README-HQ","source_commit":PIN,"title":"Acceptance fixture","features":[{"id":"demo","label":"Demo","documented_in":[{"path":"README.md","anchor":source}],"changed_in":[{"path":"README.md","anchor":source}],"tested_by":[{"path":"README.md","anchor":source}]}]}
    kit=ROOT/"graphify-hq/template/v0.0.8/evidence_map.py"
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp);manifest=folder/"manifest.json";manifest.write_text(json.dumps(spec))
        local=command(sys.executable,kit,manifest,folder/"local")
        need(local.returncode==0,local.stderr[-1000:])
        local_receipt=json.loads((folder/"local"/"receipt.json").read_bytes())
        need(local_receipt["repository_provenance"]=="unverified-local-source" and local_receipt["mcp_verified"],repr(local_receipt))
        live=command(sys.executable,kit,manifest,folder/"remote","--verify-repository")
        need(live.returncode==0,live.stderr[-1000:])
        remote=json.loads((folder/"remote"/"receipt.json").read_bytes())
        need(remote["repository_provenance"]=="github-commit-visible-through-repository" and remote["mcp_verified"],repr(remote))
        spec["repository"]="example/other-repository";manifest.write_text(json.dumps(spec))
        wrong=command(sys.executable,kit,manifest,folder/"wrong","--verify-repository")
        need(wrong.returncode!=0 and "manifest repository disagrees" in wrong.stderr and not (folder/"wrong").exists(),wrong.stderr)
    return {"local_mcp":local_receipt["repository_provenance"],"remote_observation":remote["repository_provenance"],"unrelated_origin_rejected":True,"limit":"GitHub commit visibility is not branch membership"}

def line_view():
    tree=GitTree(ROOT)
    source=tree.read("graphify-hq/maps/v0.0.6/README.md").decode()
    url=next(u for u in re.findall(r"https://github\.com/[^) ]+",source) if "/versions/v0.0.6/README.md?plain=1#L1" in u and "/history/" not in u)
    parts=urlsplit(url); tokens=unquote(parts.path).strip("/").split("/",4)
    need(parts.query=="plain=1" and parts.fragment=="L1" and tokens[:3]==["vixttha","README-HQ","blob"],url)
    expected=tree.read(tokens[4],tokens[3])
    item=api("repos/vixttha/README-HQ/contents/"+tokens[4]+"?ref="+tokens[3])
    need(base64.b64decode(item["content"])==expected and item["sha"]==tree.entries(tokens[3])[tokens[4]][1],"remote line source differs")
    request=Request(url.split("#")[0],headers={"User-Agent":"README-HQ-v007-acceptance"})
    with urlopen(request,timeout=25) as response:
        page=response.read(3_000_000).decode("utf-8","replace")
        status=response.status
        destination=response.geturl()
    need(status==200 and "plain=1" in destination,"source view did not respond")
    # Server evidence does not prove client-side selection/highlighting.
    line1=physical_lines(expected.decode())[0]
    return {"url":url,"http_status":status,"source_blob":item["sha"],"physical_line_1":line1,"html_line_id_present":bool(re.search(r'id=["\'](?:L1|LC1)["\']',page)),"limit":"browser-side highlighting not directly observed"}

def plan():
    # The job has installed the exact hashed dependencies before these commands.
    w=GitTree(ROOT).read(".github/workflows/verify-repair-plan.yml").decode()
    need(w.index("pip install --require-hashes -r tools/requirements.txt")<w.index("python tools/check_readme_hq.py")<w.index("python tools/verify_plan.py --mcp"),"dependency order")
    result={}
    for args in ((sys.executable,"tools/check_readme_hq.py"),(sys.executable,"audit/check_plan_capacity.py"),(sys.executable,"tools/verify_plan.py","--mcp")):
        run=command(*args);need(run.returncode==0,run.stderr[-1200:]+run.stdout[-1200:])
        result[args[1]]=run.stdout[-1000:]
    tree=GitTree(ROOT)
    need(tree.read("plans/v0.0.6-repairs/README.md")==tree.read("plans/v0.0.6-repairs/README.md","562d278ad49d0b4f34c742f0c87e9c63cd8dd664"),"published plan bytes changed")
    return {"commands":result,"published_plan_pin":True,"scope":"retained workflow commands replayed on clean public runner, not reactivated historical planning lane"}

need(GitTree(ROOT).commit==PIN,"candidate drift")
results={}
for key,fn in (("14",quality),("20",mechanisms),("70",inventory),("35",provenance),("25",line_view),("122",plan)):
    try:results[key]={"status":"passed",**fn()}
    except Exception as e:results[key]={"status":"failed","detail":type(e).__name__+": "+str(e)}
    print(json.dumps({key:results[key]},ensure_ascii=True),flush=True)
receipt={"candidate":PIN,"run":os.environ.get("GITHUB_RUN_ID"),"attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),"cases":results,"result":"passed" if all(x["status"]=="passed" for x in results.values()) else "failed"}
OUT.write_text(json.dumps(receipt,indent=2)+"\n")
print("V007_LAST_ACCEPTANCE "+json.dumps(receipt,ensure_ascii=True),flush=True)
sys.exit(0 if receipt["result"]=="passed" else 1)
