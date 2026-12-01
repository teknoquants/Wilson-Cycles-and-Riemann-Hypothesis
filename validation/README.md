# From Wilson Cycles to Chebyshev’s $\psi(x)$ — Bounds on $\lvert\psi(x)-\widehat{\psi}_W(x)\rvert$ and $\lvert\widehat{\psi}_W(x)-x\rvert$ — and the Riemann Hypothesis

GitHub · [https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis](https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis)  
DOI · [https://doi.org/10.5281/zenodo.24723822](https://doi.org/10.5281/zenodo.24723822)

## Run the validation programs

From the repository root, install [requirements.txt](../requirements.txt) and run `python validation/replay.py --lean`. Removing `--lean` replays the archived kernel record in addition to the Python calculations.

| Program | What it checks |
| --- | --- |
| [replay.py](replay.py) | Checks release digests and runs the six component validators. |
| [certify.py](certify.py) | Recomputes outward rational intervals on 4,095 real-cutoff cells, using 604 prime powers from 564 primes. It checks both square-root constants using integer inequalities. |
| [model_checks.py](model_checks.py) | Computes both symbolic 14-state characteristic polynomials, two rooted traces, one factorization and 56 diagnostic angular moments. |
| [tables.py](tables.py) | Compares all 50 rows in the paper’s six numerical tables with recomputed values or the certified records. |
| [source_map.py](source_map.py) | Checks 26 parent-paper references, statement ranges and proof ranges against the printed dossier. |
| [proofs.py](proofs.py) | Checks the 95 source digests, line ranges and axiom report. Pass `--lean` for fresh kernel queries. |
| [publication.py](publication.py) | Checks both running titles and black background on every page, the MIT licence, all 95 printed proofs, and the proof destinations used by the 33 numbered results. |

The two mathematical programs are transcribed from the manuscript. The other five programs accompany this edition. `certify.py` uses fractions and directed integer rounding. The angular quadratures in `model_checks.py` are numerical diagnostics. Numerical certification is independent of the archived Lean transcript.

To regenerate the two sets of numerical records after an intentional model change, run `python validation/certify.py --write` and `python validation/model_checks.py --write`. Normal replay compares the existing records without writing them. The original release digests identify the published snapshot.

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
