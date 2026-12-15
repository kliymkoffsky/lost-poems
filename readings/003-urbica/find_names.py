"""Find names repeated vertically in a Latin digital corpus.

Run with Python 3.10+ and the EDB XML ZIP from https://doi.org/10.5281/zenodo.3575485
    python3 find_names.py /path/to/edb.zip

This narrow, reproducible second pass tests the initial observation. It is
restricted to metrical entries in EDB. It does not infer a writer's intent.
"""

import collections
import hashlib
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

EDB_SHA256 = "4a3d7536510bb648b79fbb0171c9a581273184e1a1f93e7cf9b293492e745aa4"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"


def raw_text(node):
    """Keep written letters. Gaps and editorial supplies break a match."""
    name = node.tag.rsplit("}", 1)[-1]
    if name == "lb":
        return "\n"
    if name in {"gap", "supplied", "unclear", "choice", "app", "del", "subst"}:
        return "?"
    if name in {"note", "head", "ex"}:
        return ""
    return (node.text or "") + "".join(raw_text(c) + (c.tail or "") for c in node)


def normalize(s):
    return s.upper().replace("V", "U").replace("J", "I")


def initial(s):
    m = re.search("[A-Za-z?]", s)
    return normalize(m[0]) if m else "?"


def inspect(block):
    rows = [s.strip() for s in raw_text(block).strip().split("\n")]
    if len(rows) < 5:
        return
    letters = "".join(map(initial, rows))
    for j, line in enumerate(rows):
        if line.startswith("(("):
            continue
        for word in re.findall(r"(?<![A-Za-z?])[A-Za-z]{5,}(?![A-Za-z?])", line):
            key = normalize(word)
            pos = letters.find(key)
            if pos >= 0 and pos + len(key) <= j:
                yield j + 1, word, pos + 1, pos + len(key), letters[:j]


def scan(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != EDB_SHA256:
        raise ValueError(
            "This test expects the cited EDB archive. Check the file and version."
        )
    counts = collections.Counter()
    with zipfile.ZipFile(path) as z:
        for member in sorted(z.namelist()):
            if not member.endswith(".xml"):
                continue
            counts["XML records"] += 1
            doc = ET.fromstring(z.read(member))
            if doc.findtext('.//{*}rs[@type="metre"]') != "Metrical":
                continue
            for edition in doc.findall('.//{*}div[@type="edition"]'):
                if edition.get(XML_LANG) not in ("la", "lat"):
                    continue
                for block in edition.findall(".//{*}ab"):
                    counts["Latin metrical blocks"] += 1
                    for line, word, start, end, letters in inspect(block):
                        counts["matches"] += 1
                        print(
                            member,
                            word,
                            "on line",
                            line,
                            "matches initials",
                            start,
                            "to",
                            end,
                            "| preceding initials",
                            letters,
                        )
    print(dict(counts))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Provide the path to the Epigraphic Database Bari archive.")
    scan(Path(sys.argv[1]))
