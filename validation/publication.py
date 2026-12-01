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

"""Verify the publication against its Lean sources, result cross-references and release metadata."""
from bisect import bisect_right
from pathlib import Path
import json
import re
import unicodedata

import pymupdf

from source_map import PAPER, ROOT

TITLE = "From Wilson Cycles to Chebyshev’s ψ(x) — Bounds on |ψ(x) − ψ̂_W(x)| and |ψ̂_W(x) − x| — and the Riemann Hypothesis"


def compact(text):
    return "".join(unicodedata.normalize("NFKC", text).split())


def proof_listings(doc, ledger):
    listings = {}
    last = None
    for i in range(42, 86):
        for block in doc[i].get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                spans = line["spans"]
                if "Independent verification programs" in "".join(s["text"] for s in spans):
                    last = None
                if "Mono" not in spans[0]["font"]:
                    continue
                text = "".join(s["text"] for s in spans if "Mono" in s["font"])
                starts = re.match(r"^theorem\s+(\w+)", text)
                if starts:
                    last = starts[1]
                    if last in listings:
                        raise ValueError(f"Duplicate proof in PDF: {last}")
                    listings[last] = []
                if last:
                    listings[last].append(text)
    if set(listings) != set(ledger):
        raise ValueError("The PDF and Lean proof inventories differ")
    neighbourhoods = 0
    for name, fragments in listings.items():
        row = ledger[name]
        source = (ROOT / row["path"]).read_text(encoding="utf-8").splitlines()[row["start"]-1:row["end"]]
        text = "".join(source)
        # The five neighbourhood symbols are a separate font on the PDF line.
        neighbourhoods += text.count("𝓝")
        if compact(text.replace("𝓝", "")) != compact("".join(fragments)):
            raise ValueError(f"Printed proof differs from its Lean source: {name}")
    all_symbols = sum(doc[i].get_text().count("𝓝") for i in range(42, 86))
    if all_symbols != neighbourhoods:
        raise ValueError("Neighbourhood symbols in the analytic proof appendix differ")
    return len(listings)


def result_links(doc, ledger):
    destinations = sorted(
        (v["page"] + 1, 720 - v["to"][1], k)
        for k, v in doc.resolve_names().items()
        if re.fullmatch(r"subsubsection\.23\.[1-9]\d*\.\d+", k)
    )
    if len(destinations) != len(ledger):
        raise ValueError("The number of proof links differs from the ledger")
    names = {}
    for (page, y, target), name in zip(destinations, ledger, strict=True):
        heading = doc[page - 1].get_textbox(pymupdf.Rect(43, y-1, 471, min(y+40, 676)))
        if compact(name) not in compact(heading):
            raise ValueError(f"Link for {name} has the wrong destination heading")
        names[target] = name
    numbered = [(page, 720 - dest["to"].y, title) for _, title, page, dest in doc.get_toc(False)
                if re.match(r"^(Lemma|Theorem|Corollary|Proposition) \d+\.\d+\.", title)]
    positions = [(page, y) for page, y, _ in numbered]
    result = [dict(result=title, page=page, lean=[]) for page, _, title in numbered]
    for i in range(4, 24):
        for link in doc[i].get_links():
            name = names.get(link.get("nameddest", ""))
            if not name:
                continue
            j = bisect_right(positions, (i+1, link["from"].y0)) - 1
            if j < 0:
                raise ValueError("Proof reference precedes the first result")
            if name not in result[j]["lean"]:
                result[j]["lean"].append(name)
    if len(result) != 33 or any(not row["lean"] for row in result):
        raise ValueError("The 33 numbered results must each cite their Lean evidence")
    return result


def page_layout(doc):
    if len(doc) != 90 or doc.metadata["title"] != TITLE:
        raise ValueError("Unexpected page count or PDF title")
    toc = {heading: no for _, heading, no in doc.get_toc()}
    if toc.get("References and repository") != 89 or toc.get("MIT License") != 90:
        raise ValueError("A back-matter bookmark moved")
    for number, page in enumerate(doc, 1):
        for a, b in [(1, 39), (681, 701)]:
            if TITLE not in page.get_textbox(pymupdf.Rect(2, a, 509, b)):
                raise ValueError(f"Running title missing on page {number}")
        for x, y in [(1, 1), (255, 2), (509, 2), (2, 360), (509, 718)]:
            pix = page.get_pixmap(clip=pymupdf.Rect(x,y,x+1,y+1), alpha=False)
            if set(pix.samples) != {0}:
                raise ValueError(f"Page {number} background differs from black")
    for i in [0, 88]:
        page = doc[i].get_text()
        if not all(token in page for token in ("https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis", "https://doi.org/10.5281/zenodo.24723822")):
            raise ValueError(f"Missing publication identifiers on page {i+1}")
    if not all(x in doc[89].get_text() for x in ("MIT License", "Permission is hereby granted", "NONINFRINGEMENT")):
        raise ValueError("The full MIT licence is missing")
    if doc.embfile_get("LICENSE.txt") != (ROOT / "LICENSE").read_bytes():
        raise ValueError("Embedded PDF licence differs from the repository licence")


def main():
    ledger = json.loads((ROOT / "records/proof-index.json").read_text())
    with pymupdf.open(PAPER) as doc:
        page_layout(doc)
        count = proof_listings(doc, ledger)
        links = result_links(doc, ledger)
    if links != json.loads((ROOT / "records/result-links.json").read_text()):
        raise ValueError("The numbered-result crosswalk differs from its PDF links")
    print(f"Verified 90 black pages with full running titles, {len(links)} result cross-references and {count} printed proof bodies.")


if __name__ == "__main__":
    main()

# Licence. MIT License Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V. Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software. THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE. Previously released W2 materials retain their own attribution.
