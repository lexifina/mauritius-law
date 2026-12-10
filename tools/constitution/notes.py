"""Write constitution/notes.json: the amendment notes the official Revised Laws text prints under each section.

    python -X utf8 tools/constitution/notes.py --src DIR      # needs `pdftotext` (poppler) on PATH; else stdlib

What it does:

1. Downloads the Revised Laws of Mauritius text of the Constitution from the Attorney General's Office (SOURCE) into
   DIR (unless already there) and checks its sha256 (SHA256, the file named in constitution/README.md).
2. Reads Part I (the Constitution, pages 1-95) with `pdftotext -enc UTF-8` and takes every bracketed note that
   records an amendment ("[S. 5 amended by Act 26 of 1994; ...]", "[Chapter VIA ... inserted by ...]",
   "[Second Sch. amended by ...]"), word for word (line breaks joined, hyphenation as printed), in page order, each distinct note once.
3. Writes them as {"status": [], "notes": [{"provision", "note", "source"}]}; "provision" is the words of the note
   before its verb ("S. 5", "Second Sch."). The notes run to the amendments of 2011, the date of that revised text.
"""
import argparse
import hashlib
import json
import re
import subprocess
import urllib.request
from pathlib import Path

SOURCE = ('https://attorneygeneral.govmu.org/Documents/Laws%20of%20Mauritius/Constitutions/'
          'THE%20CONSTITUTION,%20GN%2054%20of%201968.pdf')
SHA256 = 'b2c94e397d8e08aa'  # prefix of the sha256 recorded in constitution/README.md
VERBS = r'(?:amended|added|repealed|inserted|replaced|substituted)'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    a = ap.parse_args()
    pdf = Path(a.src) / 'constitution-revised-laws.pdf'
    if not pdf.exists():
        req = urllib.request.Request(SOURCE, headers={'User-Agent': 'Mozilla/5.0'})
        pdf.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    assert digest.startswith(SHA256), digest
    txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-l', '95', str(pdf), '-'], capture_output=True,
                         check=True).stdout.decode('utf-8')
    flat = re.sub(r'\s+', ' ', txt)
    notes = []
    for m in re.finditer(r'\[([^\[\]]{0,300}?)\b%s\b[^\[\]]{0,300}?\]' % VERBS, flat, re.I):
        note = m.group(0)
        prov = re.match(r'\[(.*?)\s+%s\b' % VERBS, note, re.I).group(1)
        if all(n['note'] != note for n in notes):   # a note the text prints more than once is kept once
            notes.append({"provision": prov, "note": note, "source": SOURCE})
    assert all(n['note'] in flat for n in notes)
    out = Path('constitution') / 'notes.json'
    out.write_text(json.dumps({"status": [], "notes": notes}, ensure_ascii=False, indent=2) + '\n',
                   encoding='utf-8', newline='\n')
    print('%d/%d notes found verbatim in the source text; sha256 %s' % (
        sum(n['note'] in flat for n in notes), len(notes), digest[:16]))


if __name__ == '__main__':
    main()
