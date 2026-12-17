import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/commit_generated.sh"

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

class CommitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.remote = self.base / "remote.git"
        subprocess.run(["git", "init", "--bare", "--initial-branch=main", str(self.remote)], check=True, capture_output=True)
        self.bot = self.base / "bot"
        self.editor = self.base / "editor"
        subprocess.run(["git","clone",str(self.remote),str(self.bot)],check=True,capture_output=True)
        git(self.bot,"config","user.name","Test")
        git(self.bot,"config","user.email","test@example.invalid")
        for name,value in {"published/old.md":"old","linkedin-queue/old.md":"old","data/state.json":"{}","CONTENT_INDEX.md":"index",".gitignore":"__pycache__/\n*.pyc\n"}.items():
            path=self.bot/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(value)
        git(self.bot,"add",".")
        git(self.bot,"commit","-m","seed")
        git(self.bot,"push","origin","main")
        subprocess.run(["git","clone",str(self.remote),str(self.editor)],check=True,capture_output=True)
        git(self.editor,"config","user.name","Editor")
        git(self.editor,"config","user.email","editor@example.invalid")
        self.env=dict(os.environ, GITHUB_REF_NAME="main", RUNNER_TEMP=str(self.base), GITHUB_OUTPUT=str(self.base/"output"))

    def run_bot(self):
        return subprocess.run(["bash",str(SCRIPT)],cwd=self.bot,env=self.env,capture_output=True,text=True)

    def remote_change(self,name,value):
        path=self.editor/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(value)
        git(self.editor,"add",name)
        git(self.editor,"commit","-m","concurrent edit")
        git(self.editor,"push","origin","main")

    def test_cache_only_does_not_commit(self):
        old=git(self.remote,"rev-parse","main")
        cache=self.bot/"src/__pycache__/generated.pyc"
        cache.parent.mkdir(parents=True)
        cache.write_bytes(b"cache")
        result=self.run_bot()
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertEqual(old,git(self.remote,"rev-parse","main"))
        self.assertIn("committed=false",(self.base/"output").read_text())

    def test_rebase_preserves_concurrent_nonconflicting_edit(self):
        (self.bot/"published/new.md").write_text("draft")
        self.remote_change("README.md","editor")
        result=self.run_bot()
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertEqual(git(self.remote,"show","main:README.md"),"editor")
        self.assertEqual(git(self.remote,"show","main:published/new.md"),"draft")
        self.assertIn("committed=true",(self.base/"output").read_text())
        self.assertFalse((self.base/"devpulse-unpushed.patch").exists())

    def test_conflict_fails_safely_and_preserves_patch(self):
        (self.bot/"published/old.md").write_text("bot version")
        self.remote_change("published/old.md","editor version")
        result=self.run_bot()
        self.assertNotEqual(result.returncode,0)
        self.assertEqual(git(self.remote,"show","main:published/old.md"),"editor version")
        self.assertTrue((self.base/"devpulse-unpushed.patch").is_file())
        self.assertIn("bot version",(self.base/"devpulse-unpushed.patch").read_text())

if __name__=="__main__":
    unittest.main(verbosity=2)
