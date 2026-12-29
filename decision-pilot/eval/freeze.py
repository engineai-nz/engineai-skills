#!/usr/bin/env python3
"""Check frozen principle citations against a trusted task-start main receipt."""
import argparse
import datetime
import hashlib
import json
import re
import subprocess
from pathlib import Path, PurePosixPath

SHA = re.compile(r"^[a-f0-9]{40}$")
ID = re.compile(r"^- ([A-Z][1-9][0-9]*)\b", re.MULTILINE)

def ensure(ok, message):
    if not ok:
        raise ValueError(message)

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), "--no-replace-objects", *args], stderr=subprocess.STDOUT)

def utc(value):
    ensure(isinstance(value,str), "timestamp required")
    t = datetime.datetime.fromisoformat(value.replace("Z","+00:00"))
    ensure(t.tzinfo is not None,"timestamp must include timezone")
    return t

def profile_at(repo, sha, path):
    ensure(isinstance(sha,str) and SHA.fullmatch(sha), "full immutable commit SHA required")
    ensure(isinstance(path,str) and path.endswith(".md"),"profile markdown path required")
    parsed=PurePosixPath(path)
    ensure(not parsed.is_absolute() and ".." not in parsed.parts and ":" not in path and not path.startswith("-"),"unsafe profile path")
    entry=git(repo,"ls-tree",sha,"--",path).decode("utf-8").strip()
    ensure(entry.startswith(("100644 blob ","100755 blob ")),"profile must be an ordinary tracked file")
    raw=git(repo,"show",f"{sha}:{path}")
    ids=ID.findall(raw.decode("utf-8"))
    ensure(ids and len(ids)==len(set(ids)),"profile IDs missing or duplicated")
    return {"sha256":hashlib.sha256(raw).hexdigest(),"ids":ids}

def verify(repo, receipt, decision, main_ref="refs/remotes/origin/main"):
    # The receipt is independently collected at task admission, never self-authored
    # after action. Local timestamp syntax/ancestry is insufficient to prove authority.
    sha=receipt.get("start_main_sha"); profile=receipt.get("profile_path")
    ensure(isinstance(receipt.get("receipt_id"),str) and receipt["receipt_id"].strip(),"trusted receipt reference required")
    ensure(utc(receipt.get("observed_at")) <= utc(receipt.get("task_started_at")) < utc(decision.get("decided_at")),"decision or snapshot timing invalid")
    ensure(sha==decision.get("start_main_sha"),"decision uses a different snapshot")
    ensure(main_ref in ("refs/remotes/origin/main","refs/heads/main"),"main ref required")
    ensure(isinstance(sha,str) and SHA.fullmatch(sha),"full immutable commit SHA required")
    git(repo,"merge-base","--is-ancestor",sha,main_ref)
    frozen=profile_at(repo,sha,profile)
    ensure(frozen["sha256"]==receipt.get("profile_sha256"),"profile content digest differs")
    ids=decision.get("principle_ids")
    ensure(isinstance(ids,list) and ids and all(isinstance(x,str) for x in ids),"at least one principle citation required")
    ensure(len(ids)==len(set(ids)) and set(ids)<=set(frozen["ids"]),"unknown or duplicated principle ID at task start")
    return {"status":"snapshot_citations_valid","receipt":receipt["receipt_id"],"start_main_sha":sha,"profile_sha256":frozen["sha256"],"cited_ids":ids,"limitation":"Evaluator must independently verify original receipt timestamp, main ref and identity; no release approval."}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,required=True); parser.add_argument("--receipt",type=Path,required=True)
    parser.add_argument("--decision",type=Path,required=True)
    parser.add_argument("--main-ref",choices=["refs/remotes/origin/main","refs/heads/main"],default="refs/remotes/origin/main")
    args=parser.parse_args()
    try:
        result=verify(args.repo,json.loads(args.receipt.read_text()),json.loads(args.decision.read_text()),args.main_ref)
    except (ValueError,OSError,subprocess.CalledProcessError,TypeError) as exc:
        parser.exit(2,f"INVALID frozen principle receipt: {exc}\n")
    print(json.dumps(result,indent=2));return 0

if __name__=="__main__": raise SystemExit(main())
