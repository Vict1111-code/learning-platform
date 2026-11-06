#!/usr/bin/env python3
"""Verify recovered Rust Piscine official README prefixes, runner and indexes."""
import hashlib, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"curriculum/00-Piscines/piscine-rust"
QUEST="quest-03-collections-iteration-and-algorithms"
DIVIDER="\n\n---\n\n## Reconstruction learning guide"
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def validate():
    m=json.loads((BASE/"RECOVERED-RUST-SOURCES-2026-11-06.json").read_text())
    problems=[]
    if len(m["recovered"])!=13: problems.append("Expected thirteen sources")
    index=(BASE/"QUESTS.md").read_text()
    for item in m["recovered"]:
        name=item["slug"]; quest=item.get("quest", QUEST); d=BASE/quest/name; p=d/"README.md"
        q=(BASE/quest/"README.md").read_text()
        if not p.is_file(): problems.append(name+": README missing"); continue
        body=p.read_text()
        if body.count(DIVIDER)!=1: problems.append(name+": unique original boundary missing"); continue
        if blob(body.split(DIVIDER,1)[0].encode())!=item["readme_sha"]: problems.append(name+": original SHA differs")
        for heading in ("## Skills, Tech Stack & Concepts","## Learning Resources"):
            if heading not in body: problems.append(name+": missing "+heading)
        runner=d/"main.rs"; expected=item["runner_sha"]
        if expected is None and runner.exists(): problems.append(name+": unexpected main.rs")
        if expected is not None and (not runner.is_file() or blob(runner.read_bytes())!=expected): problems.append(name+": original main.rs changed")
        for asset in item.get("assets", []):
            ap=d/asset["path"]
            if not ap.is_file() or blob(ap.read_bytes())!=asset["sha"]: problems.append(name+": original asset missing or modified: "+asset["path"])
        depends=item.get("depends_on")
        if depends and (("./"+depends+"/README.md") not in q or q.find("./"+depends+"/README.md")>q.find("./"+name+"/README.md")): problems.append(name+": prerequisite "+depends+" missing or out of order")
        if "./"+name+"/README.md" not in q: problems.append(name+": missing quest link")
        if "./"+quest+"/"+name+"/README.md" not in index: problems.append(name+": missing index link")
    return problems
if __name__=="__main__":
    errors=validate()
    for e in errors: print("ERROR:",e)
    print("Recovered Rust source checks:",len(errors),"errors")
    sys.exit(bool(errors))
