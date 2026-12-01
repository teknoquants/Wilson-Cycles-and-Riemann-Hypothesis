# MIT License
#
# Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the “Software”), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
# Previously released W2 materials retain their own attribution.

"""Verify the dossier of 26 citations transcribed from the predecessor paper."""
from pathlib import Path
import json
import re
import unicodedata

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper/Wilson-Cycles-and-the-Riemann-Hypothesis.pdf"
DOSSIER = ROOT / "records/source-map.json"


def clean_text(text):
    return " ".join(unicodedata.normalize("NFKC", text).split())


def dossier_entries(document):
    rows = []
    coordinates = re.compile(
        r"Original declaration\.\s*(WilsonPaper\.[A-Za-z0-9_]+)\s*·\s*"
        r"(WilsonPaper/\w+\.lean)\s*·\s*statement\s*(\d+)[–-](\d+)\s*"
        r"·\s*proof\s*(\d+)[–-](\d+)"
    )
    heading = re.compile(r"(Lemma|Theorem|Corollary|Proposition)\s+([A-G]\.\d+[a-z]?)\.")
    for page_idx in range(34, 40):
        text = clean_text(document[page_idx].get_textbox(pymupdf.Rect(43, 45, 469, 676)))
        matches = list(heading.finditer(text))
        for i, match in enumerate(matches):
            end = matches[i+1].start() if i+1 < len(matches) else len(text)
            part = text[match.start():end]
            source_page = re.search(r"\(p\.\s*(\d+)\)", part)
            refs = coordinates.search(part)
            if not refs or not source_page:
                raise ValueError(f"Incomplete source citation at {match.group(2)}, page {page_idx+1}: {part}")
            name, path, start, divider, proof_start, last = refs.groups()
            rows.append(dict(label=match.group(2), kind=match.group(1),
                             dossier_page=page_idx + 1, parent_page=int(source_page.group(1)),
                             declaration=name, file=path, statement=[int(start), int(divider)],
                             proof=[int(proof_start), int(last)]))
    if len(rows) != 26 or len({r["label"] for r in rows}) != 26:
        raise ValueError(f"Expected 26 distinct dossier results, found {len(rows)}")
    if any(not (0 < r["statement"][0] <= r["statement"][1] <= r["proof"][1]
               and r["statement"][0] <= r["proof"][0] <= r["proof"][1]) for r in rows):
        raise ValueError("Invalid source line coordinates")
    return rows


def main():
    with pymupdf.open(PAPER) as document:
        rows = dossier_entries(document)
    if rows != json.loads(DOSSIER.read_text(encoding="utf-8")):
        raise ValueError("The PDF dossier and its source index differ")
    print("Verified 26 parent-paper citations and their printed source coordinates.")


if __name__ == "__main__":
    main()

# Licence. MIT License Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V. Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software. THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE. Previously released W2 materials retain their own attribution.
