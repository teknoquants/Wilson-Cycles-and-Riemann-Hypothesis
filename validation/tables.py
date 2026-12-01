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

"""Check every printed numerical row on pages 29–34 against the model and released records."""
from collections import defaultdict
from decimal import Decimal
from fractions import Fraction
from itertools import islice
from math import sqrt
import csv
import json
import re
import unicodedata

import pymupdf

from certify import SCALE, moments
from source_map import PAPER, ROOT


def table(doc, page, width):
    by_y = defaultdict(list)
    for x, y, _, _, word, *_ in doc[page-1].get_text("words", clip=pymupdf.Rect(40,40,472,675)):
        by_y[round(y, 1)].append((x, unicodedata.normalize("NFKC", word).replace("−", "-")))
    rows = []
    for _, cells in sorted(by_y.items()):
        words = [v for _, v in sorted(cells)]
        if len(words) == width and all(re.fullmatch(r"[0-9e+./\-]+", w) for w in words):
            rows.append(words)
    return rows


def outward(value, places, upper=False):
    factor = 10**places
    units = -((-value*factor)//SCALE) if upper else value*factor//SCALE
    return f"{Decimal(units) / Decimal(factor):.{places}f}"


def main():
    with (ROOT / "records/finite-certificate.csv").open(newline="") as stream:
        cells = {int(r["n"]): {k: int(v) for k, v in r.items()} for r in csv.DictReader(stream)}
    radial = {(d["s"], d["k"]): d["mean"] for d in json.loads((ROOT/"records/radial-moments.json").read_text())}
    with pymupdf.open(PAPER) as doc:
        tests = {}
        tests[29] = [[str(n), outward(cells[n]["cycles_lo"], 3),
                      outward(cells[n]["B_hi"],3,True), outward(cells[n]["A_upper"],3,True)]
                     for n in (2**k for k in range(1,13))]
        def ranked(key):
            return sorted(cells, key=lambda n: Fraction(cells[n][key]**2, n), reverse=True)[:8]
        tests[30] = []
        for rank, (a, b) in enumerate(zip(ranked("A_upper"),ranked("B_hi")),1):
            tests[30].append([str(rank), str(a), f"{cells[a]['A_upper'] / SCALE / sqrt(a):.6f}",
                              str(b), f"{cells[b]['B_hi'] / SCALE / sqrt(b):.6f}"])
        tests[31] = [[str(p), str(2*p*p), *map(str,islice(moments(p),3))] for p in (2,3,5,7,11,13,17,19)]
        tests[32] = [[str(n), outward(cells[n]["theta_lo"],2), outward(cells[n]["opposed_lo"],2),
                      outward(cells[n]["B_hi"],2,True)] for n in (4,16,64,256,1024,4096)]
        tests[34] = []
        for p in (2,3,4,8,16,32,64,128,256):
            delta = Fraction(2*(2*p+1),(p*p+1)*((p+1)**2+1))
            tests[34].append([str(p),str(delta), f"{float(delta/2):.5g}"])
        for page, expected in tests.items():
            got = table(doc, page, len(expected[0]))
            if got != expected:
                raise ValueError(f"Numerical table mismatch on page {page}: {[(a,b) for a,b in zip(got,expected) if a!=b][:2]}")
        quadrature = table(doc, 33, 6)
        if [int(row[0]) for row in quadrature] != [0,1,2,4,8,18,50]:
            raise ValueError("Angular table grid differs")
        for s, *values in quadrature:
            for k, value in zip((1,2,3,4,8), values, strict=True):
                if abs(float(value)-radial[int(s),k]) > 0.0000050001:
                    raise ValueError(f"Rounded angular moment differs at {(s,k)}")
    print("Verified all 50 numerical rows in the six tables on pages 29–34.")


if __name__ == "__main__":
    main()

# Licence. MIT License Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V. Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software. THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE. Previously released W2 materials retain their own attribution.
