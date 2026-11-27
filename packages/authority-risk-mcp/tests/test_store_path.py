"""The path check of manifest handling (authority-risk-mcp 0.1.1): a manifest path is written or read only if it is a plain relative name that stays under its folder.
Witnesses: the 23 cases of n38_cases.py (16 dangerous, 7 legitimate) all conform with this store.py: a dangerous path is refused or ignored and nothing is written outside the folder ; direct cases of _plain_rel ; the names of a real manifest pass.
    python3 -m unittest tests.test_store_path"""
import glob, json, os, shutil, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.join(HERE, "..")
sys.path.insert(0, os.environ.get("ARO_MCP_SRC") or os.path.join(PKG, "src"))
from authority_risk_mcp import store  # noqa: E402


def run_cases(store_py):
    d = tempfile.mkdtemp(); shutil.copy(store_py, os.path.join(d, "store.py")); shutil.copy(os.path.join(PKG, "src", "authority_risk_mcp", "ed25519.py"), os.path.join(d, "ed25519.py"))
    out = os.path.join(d, "out.json"); r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "n38_cases.py"), os.path.join(d, "store.py"), out], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-300:]
    return json.load(open(out, encoding="utf-8"))


class TestPathCheck(unittest.TestCase):
    def test_the_fixed_store_conforms_on_all_23_cases(self):
        r = run_cases(os.path.join(PKG, "src", "authority_risk_mcp", "store.py"))
        self.assertEqual((r["dangerous_ok"], r["dangerous"], r["legitimate_ok"], r["legitimate"]), (16, 16, 7, 7), [c["case"] for c in r["cases"] if not c["conforming"]])
        self.assertFalse(any(x["reads_outside"] for x in r["data_dir"]))

    def test_plain_names_only(self):
        for good in ("scores/base-sepolia.json", "latest.json", "scores/solana-devnet.json"): self.assertTrue(store._plain_rel(good), good)
        for bad in ("", "/etc/x", "../x", "scores/../x", "scores/..", "scores//x", "scores/./x", "a\\b", "a\x00b", "a\nb", "scores/a./x", "scores/a /x", "C:/x", "scores/x:stream", "scores/a|b", "scores/a*", "scores/\u00e9.json", "scores/\uff45.json"):
            self.assertFalse(store._plain_rel(bad), repr(bad))

    def test_two_paths_that_differ_only_by_case_are_refused(self):
        s = store.Store(data_dir=None, bases=["https://example.invalid/"])
        with self.assertRaises(store.IntegrityFailed): s._wanted({"files": {"scores/Base.json": "0" * 64, "scores/base.json": "1" * 64}})

    def test_a_doubtful_name_listed_with_a_wrong_hash_is_not_read_from_the_local_folder(self):
        # 27/11 review: a name the package ignores (non ASCII) must not be readable from a local folder either, listed or not
        d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "scores")); name = "scores/\u00e9.json"
        with open(os.path.join(d, name), "w", encoding="utf-8") as f: f.write("{}")
        s = store.Store(data_dir=d, bases=["https://example.invalid/"])
        with self.assertRaises(store.IntegrityFailed): s._check_local({"files": {name: "0" * 64}})
        s.close()

    def test_every_name_of_a_real_manifest_passes(self):
        sigs = glob.glob(os.environ.get("ARO_REAL_MANIFEST", "")) or []
        if not sigs: self.skipTest("set ARO_REAL_MANIFEST to a signature.json of the Watch")
        names = json.load(open(sigs[0]))["manifest"]["files"]
        bad = [n for n in names if not store._plain_rel(n)]
        self.assertEqual(bad, [])


if __name__ == "__main__": unittest.main()
