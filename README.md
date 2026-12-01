# From Wilson Cycles to Chebyshev’s $\psi(x)$ — Bounds on $\lvert\psi(x)-\widehat{\psi}_W(x)\rvert$ and $\lvert\widehat{\psi}_W(x)-x\rvert$ — and the Riemann Hypothesis

GitHub · [https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis](https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis)  
DOI · [https://doi.org/10.5281/zenodo.24723822](https://doi.org/10.5281/zenodo.24723822)

Roger Cooperman and A.E. Petrunina V.V. · XISOSIS · Vienna · 1 December 2026.

[Read the 90-page white paper](paper/Wilson-Cycles-and-the-Riemann-Hypothesis.pdf)

## The mathematical result

Each prime $p$ labels a marked face on a strip of $2p^2$ squares. Each power $p^k$ contributes the normalized trace of the $k$th winding, weighted by $\log p$. The paper denotes the resulting rational-field sum by $S(x)$. The cover writes $\widehat{\psi}_W(x)=S(x)$.

For every real $2\le x\le4096$ the rational strip satisfies

$$
0\le \psi(x)-S(x)\le \tfrac75\sqrt{x},\qquad
|S(x)-x|\le \tfrac{11}5\sqrt{x}.
$$

The rational construction also gives $0\le\psi(x)-S(x)\le2(\log x)^3/(\log2)^2$ for every $x\ge2$. The remaining all-scale hypothesis concerns $|S(x)-x|$. If it is bounded eventually by a fixed multiple of $\sqrt{x}(\log x)^2$, Theorem 11.1 implies the ordinary Riemann hypothesis. The example uses an explicitly supplied prime labelling.

## Reproduce the results

Use Python 3.12 and Elan with the version in [lean-toolchain](lean-toolchain). Run these commands from the repository root.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
lake exe cache get
python validation/replay.py --lean
```

On Windows use the virtual environment’s Python executable in place of the activation command. For a Python-only replay, run `python validation/replay.py`. That mode compares the recorded axiom audit with the sources. The `--lean` option builds the project and runs the audit again. A first Lean build needs access to the pinned public dependencies.

| Where | Contents |
| --- | --- |
| [White paper](paper/README.md) | Formal exposition, numerical tables, code listings and citations |
| [Lean proof guide](E2b/README.md) | Twelve mathematical modules and direct source links for the 33 numbered results |
| [Python validation guide](validation/README.md) | Seven programs for numerical replay, proof and publication checks |
| [Evidence records](records/README.md) | Interval census, radial moments, statement/proof coordinates, citations and axiom report |
| [MIT License](LICENSE) | Licence and copyright for this edition |

The 95 Lean declarations comprise 86 declarations in `WilsonExample` and nine attributed reconstructions in `WilsonParent`. Each result’s “Formal scope” paragraph explains which parts of its proof are handled by Lean, analysis on the page, or numerical certification. [Full declaration index](records/proof-index.json)

## Related publication

The predecessor is *Wilson Cycles and the Riemann Hypothesis*. Its Theorem E.2b supplies the transfer inequality, and its own repository and DOI are recorded on page 89. [Parent repository](https://github.com/teknoquants/W2c-Z-Integrated) · [Parent DOI](https://doi.org/10.5281/zenodo.24647933)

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
