# From Wilson Cycles to Chebyshev’s $\psi(x)$ — Bounds on $\lvert\psi(x)-\widehat{\psi}_W(x)\rvert$ and $\lvert\widehat{\psi}_W(x)-x\rvert$ — and the Riemann Hypothesis

GitHub · [https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis](https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis)  
DOI · [https://doi.org/10.5281/zenodo.24723822](https://doi.org/10.5281/zenodo.24723822)

## Reading the evidence

| File | Interpretation |
| --- | --- |
| [finite-certificate.csv](finite-certificate.csv) | One row for $[n,n+1)$ for $2\le n<4096$, followed by the singleton $\{4096\}$. All endpoints and the column `A_upper` are integers in units of $10^{-12}$. |
| [finite-summary.json](finite-summary.json) | Parameters, counts and constants used for the finite certificate. |
| [radial-moments.json](radial-moments.json) | 56 rounded diagnostic means for seven strengths and eight windings. |
| [proof-index.json](proof-index.json) | All 95 qualified names, files, inclusive line ranges, first listing pages and SHA-256 digests. Both source ranges contain the assignment line. |
| [result-links.json](result-links.json) | Named Lean evidence associated with each of the 33 numbered results. |
| [source-map.json](source-map.json) | 26 citations transcribed from the paper’s dossier, with the original page and Lean coordinates. |
| [lean-audit.txt](lean-audit.txt) | Per-declaration output of Lean’s `#print axioms` command. |
| [verification.txt](verification.txt) | Software versions and the release verification summary. |

In the CSV, `psi` is the weighted tally of prime powers, `cycles` is the rational-field projection and `B` is the signed mismatch accumulated directly. The `opposed` columns describe a deterministic opposed-point field. The independent `theta` columns sum the first-winding prime weights. Computation of `A_upper` includes the far endpoint of each half-open cell as a limiting case.

<details>
<summary>MIT License</summary>

MIT License

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Previously released W2 materials retain their own attribution.

</details>
