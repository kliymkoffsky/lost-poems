"""Reproduce the corpus test with Python 3.10+ and the ORAEC ZIP linked in the reading.
Usage: python3 check_signs.py /path/to/corpus_raw_data-b83a0ee5fae27a40d4c0a2a9a8c9c2973d45e9cd.zip

No medical directions are extracted. Locations and sign encodings only.
"""

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

REVISION = "b83a0ee5fae27a40d4c0a2a9a8c9c2973d45e9cd"
ARCHIVE_SHA256 = "394a82d1551ed18627e7892546ae9f53092672d0f606219d2a0f45e817f6ae43"
FORM = "𓉐𓂋𓏏𓍁𓈒𓏥"
LEMMA = "60310"


def check(path):
    with path.open("rb") as src:
        sha = hashlib.sha256()
        for block in iter(lambda: src.read(1048576), b""):
            sha.update(block)
    if sha.hexdigest() != ARCHIVE_SHA256:
        raise ValueError(
            "Expected the original ZIP linked in the reading. Check the revision and checksum."
        )
    hits = []
    terms = 0
    docs = set()
    seen = set()
    with zipfile.ZipFile(path) as archive:
        if not any(
            n.startswith("corpus_raw_data-" + REVISION + "/")
            for n in archive.namelist()
        ):
            raise ValueError(
                "Expected the pinned GitHub ZIP for ORAEC corpus_raw_data."
            )
        for name in archive.namelist():
            if not re.fullmatch(r"oraec\d+\.json", Path(name).name):
                continue
            root = json.loads(archive.read(name))
            if len(root) != 1:
                raise ValueError("Unexpected document structure in " + name)
            docid, doc = next(iter(root.items()))
            if docid in seen:
                raise ValueError("Repeated document identifier " + docid)
            seen.add(docid)
            for sentence in doc.get("sentences", []):
                for token in sentence.get("token") or []:
                    if token.get("lemmaID") != LEMMA:
                        continue
                    docs.add(docid)
                    terms += 1
                    if token.get("hiero") == FORM:
                        hits.append(
                            (
                                token["token"],
                                token["lineCount"].strip(),
                                token["written_form"],
                                token["hiero"],
                            )
                        )
    assert len({x[0] for x in hits}) == len(hits)
    assert (len(seen), terms, len(docs), len(hits)) == (13026, 246, 87, 10)
    print(
        f"{len(seen)} records | {terms} tokens of {LEMMA} across {len(docs)} records | {len(hits)} exact encodings"
    )
    for tok, loc, form, glyphs in sorted(hits):
        print(
            tok,
            loc,
            form,
            glyphs,
            "https://oraec.github.io/corpus/" + tok.rsplit("-", 1)[0] + ".html",
            sep="\t",
        )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Pass the ORAEC ZIP file as the only argument.")
    check(Path(sys.argv[1]))
