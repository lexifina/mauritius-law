"""Recreate the Constitution (Amendment) Act 2025 commit on constitution/ (the Constitution of Mauritius).

Run from the repository root, with standard-library Python only:

    python tools/constitution/append.py --src DIR            # fetch and hash the sources, show the change
    python tools/constitution/append.py --src DIR --commit   # commit the change on HEAD (fast-forward)
    python tools/constitution/append.py --src DIR --check    # check constitution/ against the sources

What it does:

1. Fetches into DIR (unless already there) the official texts listed in SOURCES and prints
   their sha256 next to the values recorded in constitution/README.md: the Constitution
   (Amendment) Act 2025 (Act No. 10 of 2025) as published in the Government Gazette No. 40 of
   14 May 2025 and its Reprint No. 1 of 2025 (Government Gazette No. 62 of 26 July 2025), both
   from the Supreme Court's legislation database; the National Assembly's copies of the same; the
   Attorney General's Revised Laws consolidation the constitution/ text was first built from; and
   the Constitution (Amendment) Acts 2015 and 2016 (National Assembly).
2. Reads the Act's operative words from acts/2025/10-constitution-amendment-act-2025/s-002.md,
   this repository's as-published text of the Act: "Section 7 of the Constitution is amended by
   repealing subsection (2)." With pdftotext (poppler) on PATH it also finds those words in the
   Gazette PDF and in the Reprint.
3. Applies them to constitution/s-007.md as the Revised Laws show a repealed provision (the
   label kept, the words replaced by an em dash, as in s-089.md "(g) —"), and updates
   constitution/README.md (version count, the s. 7 row and the "Text in force" section).
4. --commit: writes one commit on HEAD with git plumbing (LF text, no working-tree filters) and
   fast-forwards the current branch to it. Author: Act No. 10 of 2025, the repository's style
   for Constitution amendments; author date 2025-05-14 12:00 Indian/Mauritius (+04:00), the
   day of publication (Constitution s. 46(4); the Act has no commencement provision);
   committer: Lexifina, now (never earlier than the parent's committer date). Nothing is
   committed if HEAD already holds the change.
5. --check: (a) constitution/s-007.md and the README equal what step 3 produces from the
   version before the 2025 commit; (b) with pdftotext on PATH, every paragraph of every
   constitution/ file is found, whitespace, dashes, quotes and page furniture normalised, in the
   Attorney General's consolidation or in the amending Acts of 2015, 2016 and 2025; the few
   known differences (footnote markers the consolidation prints, a line break) are listed in
   KNOWN and reported, not failed.
6. foreign/united-kingdom/1889-interpretation-act/ (a reference text, not built by this script): the
   Interpretation Act 1889 (52 & 53 Vict. c. 63) as enacted, named in s. 111(2). legislation.gov.uk publishes it only
   as a page scan; the text was transcribed from that scan and proof-read: tools/constitution/ukscan.py checks it
   word by word against a fresh OCR.
"""
import argparse, datetime as dt, hashlib, os, re, shutil, subprocess, sys, tempfile, unicodedata, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SC = "https://supremecourt.govmu.org/system/files/legislation/"
NA = "https://mauritiusassembly.govmu.org/mauritiusassembly/wp-content/uploads/"
AGO = ("https://attorneygeneral.govmu.org/Documents/Laws%20of%20Mauritius/Constitutions/"
       "THE%20CONSTITUTION,%20GN%2054%20of%201968.pdf")
ACT_PDF = SC + "14624565/no-10-constitution-amendment-act-2025_2.pdf"
ACT_RECORD = "https://supremecourt.govmu.org/legislation/14624565"
REPRINT_PDF = SC + "15634230/no-1-reprint-constitution-amendment-act-2025.pdf"
# file name -> (url, sha256 as retrieved on 2026-12-10)
SOURCES = {
    "act-2025-10.pdf": (ACT_PDF, "b54a5d3b839b396af6d418122d8fb85c5dba1390258034f2fb56c3a0e45d5418"),
    "reprint-2025-1.pdf": (REPRINT_PDF, "9a6fc8fbc759e9d83a9cbf30c6e2de9883492dd369158912380382b294eff31b"),
    "na-act1025.pdf": (NA + "2025/05/act1025.pdf", "a82735815589a8c3bb10083944317253dfbfc91e02622480616ac94385625490"),
    "na-act1025-reprint.pdf": (NA + "2025/07/act1025Reprint2025.pdf", "bb528aaf2897b3a76cb709c14c7950f8efbc8d30d0f4c3418942894edfbe08c7"),
    "ago-constitution.pdf": (AGO, "b2c94e397d8e08aabb41421660b6d8e7d9f8312eab47050b1fc48f5360f7feb2"),
    "na-act3015.pdf": (NA + "2023/03/act3015.pdf", "e5099d665bd40b43d62ffe31b6ca9ef1ff3b057df081e9e17c45023b06b50115"),
    "na-act2816.pdf": (NA + "2023/03/act2816.pdf", "257b7540af04a698b84528cc80bc7bb10586451d612676e9d88cbc53c8097b85"),
    "na-act3016.pdf": (NA + "2023/03/act3016.pdf", "b682acaeb938a2d319e50de7a8341c43d02263f9522fe39f07ef15c4bcf75bce"),
}
ACT_FILE = "acts/2025/10-constitution-amendment-act-2025/s-002.md"
SECTION_FILE = "constitution/s-007.md"
README = "constitution/README.md"
LAW = "Act No. 10 of 2025"
IN_FORCE = "2025-05-14"
AUTHOR = (LAW, "act-2025-10@attorneygeneral.invalid", IN_FORCE + "T12:00:00+04:00")
COMMITTER = ("Lexifina", "mauritius-law@lexifina.com")
RETRIEVED = "2026-12-10"
# Paragraphs that differ from the consolidation's text layer only by what the printer adds.
KNOWN = {
    "constitution/s-015.md": "Act No. 28 of 2016 inserts words into paras (a) and (b) of subsection (3)",
    "constitution/s-025.md": "footnote markers 2 and 3 printed after 'British Nationality Act 1948'",
    "constitution/s-027.md": "footnote marker 4 printed in the consolidation",
    "constitution/s-111.md": "subsection (2) carries a line break before 'Act 1889'; footnote marker '*'",
}

MESSAGE = """Constitution: s. 7 (Act No. 10 of 2025)

The Constitution (Amendment) Act 2025

Constitution, changed: s. 7

Section 2 of the Act repeals section 7(2), which had saved any law authorising a
punishment that was lawful in Mauritius on 11 March 1964 from being held inconsistent
with section 7. The subsection is shown as the Revised Laws show a repealed provision,
"(2) —". The Act has no commencement provision, so it came into operation on
publication in the Government Gazette (No. 40 of 14 May 2025, Legal Supplement;
Constitution s. 46(4)). Reprint No. 1 of 2025 (Government Gazette No. 62 of 26 July
2025) reprints the Act with the same words. No later Act amending the Constitution
is published to 2026-12-10.

Law: Act No. 10 of 2025
Kind: constitution
Enacted: 2025-05-14
Published: 2025-05-14
In-force: 2025-05-14
In-force-evidence: published in the Government Gazette on 2025-05-14 (Constitution s. 46(4)); the Act has no commencement provision
Source: {act}
Record: {record}
Words-changed: yes
Affecting: Constitution s. 7
""".format(act=ACT_PDF, record=ACT_RECORD)


def git(*args, inp=None, env=None):
    r = subprocess.run(["git", "-C", ROOT, *args], input=inp, capture_output=True,
                       env={**os.environ, **(env or {})})
    if r.returncode:
        sys.exit(f"git {' '.join(args)}: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout


def show(rev, path):
    return git("show", f"{rev}:{path}").decode("utf-8")


def fetch(src):
    os.makedirs(src, exist_ok=True)
    out = {}
    for name, (url, want) in SOURCES.items():
        p = os.path.join(src, name)
        if not os.path.exists(p):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (law-text rebuild)"})
            with urllib.request.urlopen(req, timeout=120) as r, open(p, "wb") as f:
                shutil.copyfileobj(r, f)
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
        flag = "" if want is None else (" ok" if got == want else f" DIFFERS (recorded {want})")
        print(f"{name}: sha256 {got}{flag}")
        out[name] = p
    return out


def pdftext(path):
    if not shutil.which("pdftotext"):
        return None
    return subprocess.run(["pdftotext", path, "-"], capture_output=True).stdout.decode("utf-8", "replace")


def operative(base):
    text = show(base, ACT_FILE)
    m = re.search(r"Section (\d+) of the Constitution is amended by repealing subsection \((\w+)\)\.", text)
    if not m or m.group(1) != "7":
        sys.exit(f"{ACT_FILE}: operative words not found")
    return m.group(0), m.group(1), m.group(2)


def apply(section_text, sub):
    out, skipping = [], False
    for line in section_text.split("\n"):
        if line.startswith(f"({sub}) "):
            out.append(f"({sub}) —")
            skipping = True
            continue
        if skipping and (re.match(r"\(\d+[A-Z]*\) ", line) or line == ""):
            skipping = False
        if not skipping:
            out.append(line)
    return "\n".join(out)


def readme(text, hashes):
    text = re.sub(r"(\d+) versions, from (\S+) \(latest in force: (\S+)\)",
                  lambda m: f"{int(m.group(1)) + 1} versions, from {m.group(2)} (latest in force: {IN_FORCE})", text, count=1)
    text = re.sub(r"^\| s\. 7 \| \[s-007\.md\]\(s-007\.md\) \| (\d+) \|[^|\n]*\|$",
                  lambda m: f"| s. 7 | [s-007.md](s-007.md) | {int(m.group(1)) + 1} | {IN_FORCE} |", text, count=1, flags=re.M)
    rows = [("Act No. 10 of 2025, Government Gazette No. 40 of 14 May 2025", ACT_PDF, hashes["act-2025-10.pdf"]),
            ("Reprint No. 1 of 2025, Government Gazette No. 62 of 26 July 2025", REPRINT_PDF, hashes["reprint-2025-1.pdf"]),
            ("Revised Laws consolidation (the text to 2011-12-12)", AGO, hashes["ago-constitution.pdf"])]
    section = ("## Text in force\n\n"
               "As amended to the Constitution (Amendment) Act 2025 (Act No. 10 of 2025), in force from 2025-05-14, "
               "which repeals section 7(2). The National Assembly's table of Acts (2011 to Act No. 19 of 2026) and the "
               "Supreme Court's legislation database list no other Act amending the Constitution since 2016; the "
               "Constitution (Amendment) Bill (No. XVI of 2026) had not been published as an Act on 2026-12-10. "
               "`tools/constitution/append.py` recreates the 2025 commit from these official texts, retrieved "
               f"{RETRIEVED}:\n\n| Source | sha256 |\n| --- | --- |\n"
               + "".join(f"| {label}: <{url}> | `{h}` |\n" for label, url, h in rows))
    text = re.sub(r"\n## Text in force\n.*\Z", "", text, flags=re.S).rstrip("\n") + "\n"
    return text + "\n" + section


def build(base, hashes):
    words, _, sub = operative(base)
    return words, apply(show(base, SECTION_FILE), sub), readme(show(base, README), hashes)


def amendment_commit():
    out = git("log", "--format=%H", "--fixed-strings", f"--grep=Law: {LAW}", "HEAD", "--", SECTION_FILE).decode().split()
    return out[0] if out else None


def commit(base, files):
    if amendment_commit():
        print("HEAD already holds the 2025 commit; nothing to do")
        return
    idx = tempfile.mktemp(prefix="constitution-index-")
    env = {"GIT_INDEX_FILE": idx}
    try:
        git("read-tree", base, env=env)
        for path, text in files.items():
            blob = git("hash-object", "-w", "--stdin", inp=text.encode("utf-8")).decode().strip()
            git("update-index", "--cacheinfo", f"100644,{blob},{path}", env=env)
        tree = git("write-tree", env=env).decode().strip()
    finally:
        if os.path.exists(idx):
            os.remove(idx)
    parent_ct = int(git("log", "-1", "--format=%ct", base).decode())
    now = max(int(dt.datetime.now(dt.timezone.utc).timestamp()), parent_ct)
    env = {"GIT_AUTHOR_NAME": AUTHOR[0], "GIT_AUTHOR_EMAIL": AUTHOR[1], "GIT_AUTHOR_DATE": AUTHOR[2],
           "GIT_COMMITTER_NAME": COMMITTER[0], "GIT_COMMITTER_EMAIL": COMMITTER[1],
           "GIT_COMMITTER_DATE": f"{now} +0400"}
    sha = git("-c", f"user.name={COMMITTER[0]}", "-c", f"user.email={COMMITTER[1]}",
              "commit-tree", tree, "-p", base, inp=MESSAGE.encode("utf-8"), env=env).decode().strip()
    git("merge", "--ff-only", "-q", sha)
    print(f"committed {sha}")


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("�", "-")
    s = re.sub(r"[‐-―−]", "-", s)
    s = re.sub(r"[‘’`']", "'", s)
    s = re.sub(r"[“”\"]", '"', s)
    return re.sub(r"\s+|-", "", s).lower()


def check(paths, hashes):
    ok = True
    c = amendment_commit()
    before = f"{c}^" if c else "HEAD"
    words, s7, rd = build(before, hashes)
    head_s7, head_rd = show("HEAD", SECTION_FILE), show("HEAD", README)
    for name, want, got in ((SECTION_FILE, s7, head_s7), (README, rd, head_rd)):
        same = (want == got) if c else None
        print(f"{name}: {'equals the Act applied' if same else 'differs' if c else 'not yet committed'}")
        ok &= same is not False
    for name in ("act-2025-10.pdf", "reprint-2025-1.pdf", "na-act1025.pdf"):
        t = pdftext(paths[name])
        if t is not None:
            found = norm(words) in norm(t)
            print(f"{name}: operative words {'found' if found else 'NOT FOUND'}")
            ok &= found
    ago = pdftext(paths["ago-constitution.pdf"])
    if ago is None:
        print("pdftotext not on PATH: paragraph check skipped")
        return ok
    ago = ago[:ago.find("ELECTORAL BOUNDARIES COMMISSION REGULATIONS")]
    ago = "\n".join(l for l in ago.split("\n") if not re.fullmatch(
        r"[\s\f]*(\[Issue \d+\]|CON\W{0,3}\d+|Revised Laws of Mauritius|The Constitution)\s*", l))
    ago = re.sub(r"\[[^\]]*(?:amended|inserted|repealed|added|replaced)[^\]]*\]", " ", ago, flags=re.S)
    ago = re.sub(r"(?<=[a-z,;.])\d(?=\s)", "", ago)
    pool = [norm(ago)] + [norm(pdftext(paths[n]) or "") for n in
                          ("na-act3015.pdf", "na-act2816.pdf", "na-act3016.pdf", "act-2025-10.pdf")]
    files = [f for f in git("ls-tree", "--name-only", "HEAD", "constitution/").decode().split()
             if f.endswith(".md") and not f.endswith("README.md")]
    good, known = 0, []
    for f in files:
        paras = [l for l in show("HEAD", f).split("\n")[1:] if l.strip()]
        miss = [l for l in paras if not re.fullmatch(r"\(\w+\)(\s*—)?", l.strip())
                and not any(norm(l) in p for p in pool)]
        if not miss:
            good += 1
        elif f in KNOWN:
            known.append(f"{f}: {KNOWN[f]}")
        else:
            ok = False
            print(f"{f}: not found in the sources: {miss[0][:80]}")
    print(f"{good}/{len(files)} files: every paragraph found in the sources; {len(known)} known differences")
    for k in known:
        print("  " + k)
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--src", required=True, help="directory for the downloaded sources")
    ap.add_argument("--commit", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    paths = fetch(a.src)
    hashes = {n: hashlib.sha256(open(p, "rb").read()).hexdigest() for n, p in paths.items()}
    if a.check:
        sys.exit(0 if check(paths, hashes) else 1)
    words, s7, rd = build("HEAD", hashes)
    print(f"{ACT_FILE}: {words}")
    if a.commit:
        commit("HEAD", {SECTION_FILE: s7, README: rd})
    else:
        sys.stdout.buffer.write(s7.encode("utf-8"))


if __name__ == "__main__":
    main()
