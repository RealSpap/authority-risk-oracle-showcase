#!/usr/bin/env python3
"""Witness cases for the file path in Store._materialize and Store._check_local (offline, no socket). English translation of the cases of the private piece N38 (same cases, same rule).
    python3 -I n38_cases.py <store.py to test> <output.json>
Loads the given store.py, builds a Store without network, replaces _fetch_any with a function that returns its own bytes for each entry, then looks WHERE each file lands. TMPDIR is a folder of its own, one sub-folder per case: whatever
leaves the new folder of the Store stays there (an escape is measured, never dangerous). A case CONFORMS if: nothing is written outside the new folder, AND each manifest entry the code kept reads back with ITS bytes (no overwrite by another
entry), AND, for a dangerous case, the path is refused or ignored."""
import hashlib, importlib.util, json, ntpath, os, sys, tempfile, shutil, unicodedata
src, out = sys.argv[1], sys.argv[2]
sys.dont_write_bytecode = True
root = tempfile.mkdtemp(prefix="n38-"); tempfile.tempdir = root
d = os.path.dirname(os.path.abspath(src))
pkg = type(sys)("authority_risk_mcp"); pkg.__path__ = [d]; sys.modules["authority_risk_mcp"] = pkg
ed = importlib.util.spec_from_file_location("authority_risk_mcp.ed25519", os.path.join(d, "ed25519.py")); edm = importlib.util.module_from_spec(ed); sys.modules["authority_risk_mcp.ed25519"] = edm; ed.loader.exec_module(edm); pkg.ed25519 = edm
spec = importlib.util.spec_from_file_location("authority_risk_mcp.store", src); mod = importlib.util.module_from_spec(spec); sys.modules["authority_risk_mcp.store"] = mod; spec.loader.exec_module(mod)
def octets(rel): return ("content of %r\n" % (rel,)).encode()
E = "\u00e9"; NFD = unicodedata.normalize("NFD", E); NFC = unicodedata.normalize("NFC", E)
LEGIT = ["second_opinion.json", "tvl.json", "tvl_scope.json", "held_assets.json", "pause_state.json", "safe_activity.json", "side_roles.json", "alerts.json", "latest.json", "admin_probe.json", "scores/ethereum-l1.json", "scores/base.json"]
# (name, [manifest paths], dangerous?)
CASES = [
 ("legitimate: scores/ethereum-l1.json", ["scores/ethereum-l1.json"], False), ("legitimate: second_opinion.json", ["second_opinion.json"], False),
 ("legitimate: tvl.json", ["tvl.json"], False), ("legitimate: latest.json", ["latest.json"], False), ("legitimate: admin_probe.json", ["admin_probe.json"], False),
 ("legitimate: scores/solana-devnet.json", ["scores/solana-devnet.json"], False),
 ("legitimate: the 10 names of NEEDED + 2 scores", None, False),
 ("absolute (outside NEEDED)", ["/tmp/n38-absolute.json"], True), ("absolute after scores/", ["scores//etc/n38.json"], True),
 ("`..` in the middle, leaves the folder", ["scores/../../n38-middle.json"], True), ("`..` in the middle, stays inside (alias)", ["scores/../n38.json"], True),
 ("`..` at the end", ["scores/.."], True), ("backslash as separator", ["scores\\..\\n38-backslash.json"], True), ("backslash in a kept name", ["scores/a\\..\\..\\n38.json"], True),
 ("NUL byte", ["scores/a\x00b.json"], True), ("line break", ["scores/a\nb.json"], True),
 ("double slash = alias of the neighbouring entry", ["scores/ethereum-l1.json", "scores//ethereum-l1.json"], True),
 ("dot segment = alias", ["scores/x.json", "scores/./x.json"], True),
 ("trailing dot of a folder (Windows removes it)", ["scores/a./x.json", "scores/a/x.json"], True), ("trailing space of a folder", ["scores/a /x.json", "scores/a/x.json"], True),
 ("Unicode NFC and NFD (macOS merges them)", ["scores/" + NFC + ".json", "scores/" + NFD + ".json"], True),
 ("Unicode fullwidth", ["scores/\uff45thereum-l1.json"], True), ("case (case-insensitive disk)", ["scores/Base.json", "scores/base.json"], True),
]
def tree(r):
    res = []
    for dd, _, fs in os.walk(r, followlinks=False):
        for f in fs: res.append(os.path.relpath(os.path.join(dd, f), r))
    return sorted(res)
def win_leaves(rel):   # on Windows, \ is a separator and trailing . / space are removed: does the path leave the new folder?
    p = ntpath.normpath(ntpath.join("C:\\new", rel.replace("/", "\\")))
    return not p.lower().startswith("c:\\new\\")
res = []
for name, rels, danger in CASES:
    rels = rels or LEGIT
    base = tempfile.mkdtemp(prefix="case-", dir=root); tempfile.tempdir = base
    s = mod.Store(data_dir=None, bases=["https://example.invalid/"])
    s._fetch_any = lambda r, expect_sha=None: octets(r)
    m = {"files": {r: hashlib.sha256(octets(r)).hexdigest() for r in rels}}
    err = None; newdir = None
    try: kept = s._wanted(m)
    except Exception as e: kept = []; err = type(e).__name__ + ": " + str(e)[:80]
    if err is None:
        try: s._materialize(m); newdir = s._dir
        except Exception as e: err = type(e).__name__ + ": " + str(e)[:80]
    allf = tree(base)
    nd = os.path.relpath(newdir, base) if newdir else None
    outside = [f for f in allf if not (nd and f.startswith(nd + os.sep))]
    overwritten = []
    if newdir:
        for r in kept:
            p = os.path.join(newdir, r)
            try: good = os.path.isfile(p) and open(p, "rb").read() == octets(r)
            except (OSError, ValueError): good = False
            if not good: overwritten.append(r)
    refused = err is not None
    win = [r for r in kept if win_leaves(r)]
    # rule written before: a dangerous path must be REFUSED (exception) or IGNORED (not kept by the filter); accepted = red, even when it has no effect on this disk
    if danger: ok = not outside and not overwritten and not win and (refused or len(kept) < len(rels))
    else: ok = not refused and not outside and not overwritten and len(kept) == len(rels)
    sev = "leaves the folder" if (outside or win) else "overwrites a signed entry" if overwritten else "accepted without a visible effect here" if (danger and not ok) else ""
    res.append(dict(case=name, paths=[repr(r) for r in rels], dangerous=danger, kept_by_the_code=len(kept), refused=refused, error=err, written_outside=outside, entries_overwritten_or_missing=overwritten, leaves_under_windows=win, severity=sev, conforming=ok))
    s.close(); tempfile.tempdir = root
# --data-dir side: does _check_local read outside the folder?
dd = tempfile.mkdtemp(prefix="dd-", dir=root); ext = os.path.join(root, "outside.json"); open(ext, "wb").write(octets("outside")); reads = []
os.makedirs(os.path.join(dd, "scores"), exist_ok=True)
for name, rel in (("data-dir: `..` leaves the folder", "scores/../../outside.json"), ("data-dir: symbolic link going out", "scores/link.json")):
    if "link" in name: os.symlink(ext, os.path.join(dd, "scores", "link.json"))
    s = mod.Store(data_dir=dd, bases=["https://example.invalid/"]); m = {"files": {rel: hashlib.sha256(octets("outside")).hexdigest()}}
    try:
        kept = s._wanted(m); s._check_local(m)
        verdict = "read and compared without error (outside file read)" if rel in kept else "ignored: the name is not wanted, nothing is read"   # 27/11: the head ignores a doubtful name instead of refusing the manifest
    except mod.IntegrityFailed as e: verdict = "IntegrityFailed: " + str(e)[:60]
    except Exception as e: verdict = type(e).__name__
    reads.append(dict(case=name, path=repr(rel), result=verdict, reads_outside=verdict.startswith("read"), note="read only: at worst a hash oracle on an outside file, no write"))
rep = dict(store=src, md5=hashlib.md5(open(src, "rb").read()).hexdigest(), cases=res, data_dir=reads,
           dangerous=sum(1 for r in res if r["dangerous"]), dangerous_ok=sum(1 for r in res if r["dangerous"] and r["conforming"]),
           legitimate=sum(1 for r in res if not r["dangerous"]), legitimate_ok=sum(1 for r in res if not r["dangerous"] and r["conforming"]))
json.dump(rep, open(out, "w"), indent=1, ensure_ascii=True)
print("dangerous conforming %d/%d ; legitimate conforming %d/%d" % (rep["dangerous_ok"], rep["dangerous"], rep["legitimate_ok"], rep["legitimate"]))
shutil.rmtree(root, ignore_errors=True)
