"""Temporary repositories only; prove snapshot verification, not receipt authenticity."""
import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path
from copy import deepcopy
spec=importlib.util.spec_from_file_location("freeze",Path(__file__).parents[1]/"eval"/"freeze.py")
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)

class TestFreeze(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.repo=Path(self.tmp.name)
        def run(*args):return subprocess.check_output(["git","-C",str(self.repo),*args],stderr=subprocess.STDOUT,text=True).strip()
        self.run_git=run
        run("init","-b","main");run("config","user.name","Synthetic");run("config","user.email","synthetic@example.invalid")
        self.path=self.repo/"profile.md";self.path.write_text("# Profile\n- B1 Evidence before assumptions.\n")
        run("add","profile.md");run("commit","-m","original");self.start=run("rev-parse","HEAD")
        self.receipt={"receipt_id":"fictional-claim","observed_at":"2026-01-01T00:00:00Z","task_started_at":"2026-01-01T00:00:01Z","start_main_sha":self.start,"profile_path":"profile.md","profile_sha256":f.profile_at(self.repo,self.start,"profile.md")["sha256"]}
        self.decision={"start_main_sha":self.start,"decided_at":"2026-01-01T00:01:00Z","principle_ids":["B1"]}
        self.path.write_text("# Profile\n- B1 Evidence before assumptions.\n- B2 Post hoc principle.\n")
        run("add","profile.md");run("commit","-m","later");self.new=run("rev-parse","HEAD")
    def tearDown(self):self.tmp.cleanup()
    def go(self,receipt=None,decision=None):return f.verify(self.repo,receipt or self.receipt,decision or self.decision,"refs/heads/main")
    def test_preexisting_id(self):self.assertEqual(self.go()["status"],"snapshot_citations_valid")
    def test_posthoc_id(self):
        d=deepcopy(self.decision);d["principle_ids"]=["B2"]
        with self.assertRaisesRegex(ValueError,"unknown"):self.go(decision=d)
    def test_changed_revision(self):
        d=deepcopy(self.decision);d["start_main_sha"]=self.new
        with self.assertRaisesRegex(ValueError,"different snapshot"):self.go(decision=d)
    def test_late_receipt(self):
        r=deepcopy(self.receipt);r["observed_at"]="2026-01-01T00:02:00Z"
        with self.assertRaisesRegex(ValueError,"timing"):self.go(receipt=r)
    def test_content_digest(self):
        r=deepcopy(self.receipt);r["profile_sha256"]="0"*64
        with self.assertRaisesRegex(ValueError,"digest"):self.go(receipt=r)
    def test_no_citation(self):
        d=deepcopy(self.decision);d["principle_ids"]=[]
        with self.assertRaisesRegex(ValueError,"citation"):self.go(decision=d)
    def test_not_main_ancestor(self):
        self.run_git("checkout","-b","side",self.start)
        self.path.write_text("# Profile\n- B3 Side-branch rule.\n")
        self.run_git("add","profile.md");self.run_git("commit","-m","side")
        other=self.run_git("rev-parse","HEAD");r=deepcopy(self.receipt);r["start_main_sha"]=other
        r["profile_sha256"]=f.profile_at(self.repo,other,"profile.md")["sha256"]
        d=deepcopy(self.decision);d["start_main_sha"]=other;d["principle_ids"]=["B3"]
        with self.assertRaises(subprocess.CalledProcessError): self.go(receipt=r,decision=d)
    def test_path_escape_refused(self):
        r=deepcopy(self.receipt);r["profile_path"]="../AGENTS.md"
        with self.assertRaisesRegex(ValueError,"unsafe"):self.go(receipt=r)
