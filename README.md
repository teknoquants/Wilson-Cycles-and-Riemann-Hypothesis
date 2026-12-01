# From Wilson Cycles to Chebyshev’s $\psi(x)$ — Bounds on $\lvert\psi(x)-\widehat{\psi}_W(x)\rvert$ and $\lvert\widehat{\psi}_W(x)-x\rvert$ — and the Riemann Hypothesis

GitHub · [https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis](https://github.com/teknoquants/Wilson-Cycles-and-Riemann-Hypothesis)  
DOI · [https://doi.org/10.5281/zenodo.24723822](https://doi.org/10.5281/zenodo.24723822)

## Lean proof guide

The formal project is pinned to Lean 4.36.0 and Mathlib v4.36.0. From the repository root, `lake build E2b` checks the entry module and `lake env lean Audit.lean` prints the axioms for each named declaration. The archived audit admits only `propext`, `Classical.choice` and `Quot.sound`.

| Module | Subject |
| --- | --- |
| [Arithmetic.lean](Arithmetic.lean) | Prime rows, cumulative coefficients and the all-scale polylogarithmic mismatch. |
| [Controls.lean](Controls.lean) | Low-cutoff values, lower bounds and indistinguishable observations. |
| [Coordinates.lean](Coordinates.lean) | Product-Haar coordinates, normalization and perturbation inequalities. |
| [Decoder.lean](Decoder.lean) | Reading the designed label and estimating adjacent trace spacing. |
| [Ensembles.lean](Ensembles.lean) | Conditional angular moments and the aligned and opposed estimates. |
| [Estimates.lean](Estimates.lean) | Bulk and repetition bounds, logarithmic tails and cutoff-cell tests. |
| [Fibre.lean](Fibre.lean) | Radial integration by parts and the first-winding deficit. |
| [Haar.lean](Haar.lean) | Exact balanced Haar moments and the prime-square projection. |
| [Parent.lean](Parent.lean) | Nine attributed analytic and transfer reconstructions, including zero exclusion. |
| [Strip.lean](Strip.lean) | Two exact strip determinants, a scalar factorization and the fourth coefficient. |
| [Transfer.lean](Transfer.lean) | Real cutoffs, square-root budgets and conditional transfer to RH. |
| [Transport.lean](Transport.lean) | Link reconstruction, signed loop words and special-unitary rational phases. |

## Numbered results and exact proof locations

Each link opens the complete Lean declaration, from its statement through its final proof line. The paper also distinguishes the statement and proof ranges separately. Its result-level scope notes specify the scope of each formalization.

| Paper result | Page | Lean declarations |
| --- | ---: | --- |
| Proposition 1.1. The signed transfer identity | 5 | [weightedTransferToPsi](Parent.lean#L246-L254), [matchingIdentity](Arithmetic.lean#L58-L60), [finiteTransfer](Arithmetic.lean#L62-L69) |
| Lemma 2.1. Reconstruction in the retained coordinates | 6 | [recoverRelative](Transport.lean#L32-L32), [reconstruct](Transport.lean#L34-L34), [changeFrame](Transport.lean#L36-L37) |
| Proposition 2.2. The canonical conditional Wilson density | 7 | [haarTest](Coordinates.lean#L30-L33), [normalizedMixture](Coordinates.lean#L35-L42), [reconstruct](Transport.lean#L34-L34) |
| Proposition 3.1. The sum of the retained transports | 8 | [groupedAction](Coordinates.lean#L44-L46), [zeroAction](Coordinates.lean#L48-L50), [changeFrame](Transport.lean#L36-L37) |
| Corollary 3.2. Every loop trace on a central fibre | 8 | [wholeLoop](Transport.lean#L41-L49), [signedLoop](Transport.lean#L39-L39), [circleCharacter](Ensembles.lean#L36-L38), [massPositive](Fibre.lean#L68-L81) |
| Lemma 4.1. A vanishing boundary flux | 9 | [fluxEndpoints](Fibre.lean#L38-L38), [fluxDerivative](Fibre.lean#L40-L50), [radialIdentity](Fibre.lean#L52-L61) |
| Proposition 4.2. The first-winding deficit | 9 | [weightNonnegative](Fibre.lean#L36-L36), [massPositive](Fibre.lean#L68-L81), [remainderNonnegative](Fibre.lean#L63-L66), [radialMeanBound](Fibre.lean#L83-L88), [alignedConstant](Fibre.lean#L90-L91) |
| Lemma 4.3. Repeated windings at one phase | 9 | [chordSquare](Transport.lean#L79-L84), [powerChord](Transport.lean#L86-L93), [powerTraceDeficit](Transport.lean#L95-L104) |
| Corollary 4.4. The full aligned moment sequence | 10 | [normalizedCharacter](Haar.lean#L41-L49), [defectIntegralBounds](Ensembles.lean#L40-L56), [expectedPower](Ensembles.lean#L58-L69), [firstMomentBalanced](Ensembles.lean#L83-L95) |
| Lemma 5.1. Floors and prime rows | 11 | [cycleZero](Arithmetic.lean#L34-L34), [coefficientSum](Arithmetic.lean#L36-L46), [psiRows](Arithmetic.lean#L48-L56), [matchingIdentity](Arithmetic.lean#L58-L60) |
| Theorem 5.2. A criterion for all-scale matching | 11 | [rowSquareBound](Arithmetic.lean#L71-L80), [integerLogBudget](Arithmetic.lean#L82-L86), [rowLogBudget](Arithmetic.lean#L88-L97), [reciprocalStep](Arithmetic.lean#L99-L102), [integerBudget](Arithmetic.lean#L104-L112), [primeBudget](Arithmetic.lean#L114-L135), [logarithmicMatching](Arithmetic.lean#L138-L167), [floorMatching](Transfer.lean#L33-L45) |
| Theorem 5.3. Matching at fixed Wilson coupling | 12 | [expectedPower](Ensembles.lean#L58-L69), [alignedMatching](Ensembles.lean#L71-L81), [alignedConstant](Fibre.lean#L90-L91), [floorMatching](Transfer.lean#L33-L45) |
| Lemma 6.1. Special unitarity and the first winding | 13 | [phaseNorm](Transport.lean#L54-L60), [phaseLoss](Transport.lean#L62-L65), [diagonalSpecialUnitary](Transport.lean#L70-L77) |
| Theorem 6.2. The deterministic all-scale mismatch | 13 | [explicitPower](Arithmetic.lean#L171-L177), [explicitMatching](Arithmetic.lean#L179-L182), [explicitRealBudget](Transfer.lean#L55-L58) |
| Corollary 6.3. Both inputs at four | 13 | [phaseAtTwo](Transport.lean#L106-L107), [phaseAtThree](Transport.lean#L109-L109), [fourCycles](Controls.lean#L46-L53), [fourMismatch](Controls.lean#L55-L62), [fourInputs](Controls.lean#L64-L71) |
| Proposition 7.1. A linear obstruction at the same coupling | 14 | [zeroAction](Coordinates.lean#L48-L50), [firstMomentBalanced](Ensembles.lean#L83-L95), [opposedLower](Ensembles.lean#L97-L111), [balancedLower](Ensembles.lean#L113-L119), [opposedPoint](Controls.lean#L31-L35) |
| Lemma 7.2. Linear growth without the prime number theorem | 14 | [binomialControl](Controls.lean#L37-L39), [balancedFiniteLower](Controls.lean#L41-L44) |
| Proposition 7.3. Stability under noncommuting perturbations | 15 | [normDirectionLoss](Coordinates.lean#L52-L55), [perturbedNumerator](Coordinates.lean#L57-L64), [powerTraceDeficit](Transport.lean#L95-L104), [logarithmicMatching](Arithmetic.lean#L138-L167) |
| Proposition 8.1. The conditional exterior measure | 16 | [diagonalSpecialUnitary](Transport.lean#L70-L77), [stripDetAligned](Strip.lean#L37-L40), [stripDetBalanced](Strip.lean#L42-L45) |
| Theorem 8.2. The two-square characteristic polynomial | 16 | [stripDetAligned](Strip.lean#L37-L40), [stripDetBalanced](Strip.lean#L42-L45), [scalarFactorization](Strip.lean#L47-L48), [firstFourCoefficient](Strip.lean#L50-L50) |
| Proposition 9.1. The bulk and repetition error | 18 | [splitBulkRepeats](Estimates.lean#L30-L33), [geometricCap](Estimates.lean#L35-L45) |
| Lemma 9.2. The endpoint test for a single length scale | 18 | [twoEndpointControl](Controls.lean#L73-L76), [sameObservationRisk](Controls.lean#L78-L81) |
| Lemma 10.1. Directed bounds for a logarithm | 19 | [intervalTailBudget](Estimates.lean#L47-L52) |
| Theorem 10.2. A finite E.2b certificate | 19 | [integerCellTest](Estimates.lean#L54-L57), [twoEndpointControl](Controls.lean#L73-L76), [fourInputs](Controls.lean#L64-L71), [finiteTransfer](Arithmetic.lean#L62-L69) |
| Theorem 11.1. Conditional transfer to the ordinary Riemann hypothesis | 20 | [logCubeToScale](Transfer.lean#L47-L53), [explicitRealBudget](Transfer.lean#L55-L58), [explicitWindowTransfer](Transfer.lean#L69-L74), [conditionalRH](Transfer.lean#L84-L93) |
| Corollary 11.2. The reverse estimate and circularity | 20 | [reverseWindowTransfer](Transfer.lean#L76-L82), [budgetScale](Transfer.lean#L60-L67), [explicitWindowTransfer](Transfer.lean#L69-L74) |
| Proposition 12.1. A common random constant for every cutoff | 21 | [powerTraceDeficit](Transport.lean#L95-L104), [rowSquareBound](Arithmetic.lean#L71-L80), [rowLogBudget](Arithmetic.lean#L88-L97), [primeBudget](Arithmetic.lean#L114-L135), [sameFieldCost](Estimates.lean#L59-L59) |
| Corollary 12.2. Dependence on strip geometry | 21 | [expectedPower](Ensembles.lean#L58-L69), [rowSquareBound](Arithmetic.lean#L71-L80), [rowLogBudget](Arithmetic.lean#L88-L97) |
| Proposition 12.3. The balanced law selects exactly the prime squares | 22 | [balancedMass](Haar.lean#L39-L39), [cosineIntegral](Haar.lean#L30-L37), [normalizedCharacter](Haar.lean#L41-L49), [sineSquareFrequency](Haar.lean#L51-L59), [balancedFrequency](Haar.lean#L61-L72), [balancedHarmonics](Haar.lean#L74-L91), [balancedRow](Haar.lean#L93-L99), [balancedSquareProjection](Haar.lean#L101-L119) |
| Proposition 12.4. A quantitative test of information loss | 22 | [sameObservationRisk](Controls.lean#L78-L81), [twoEndpointControl](Controls.lean#L73-L76) |
| Theorem 13.1. Reading the integer from one Wilson trace | 23 | [readTrace](Decoder.lean#L32-L35), [readInteger](Decoder.lean#L37-L38), [phaseLoss](Transport.lean#L62-L65) |
| Proposition 13.2. The precision needed to resolve adjacent labels | 23 | [traceSpacing](Decoder.lean#L40-L45), [decodeSeparation](Decoder.lean#L47-L50) |
| Corollary 13.3. An unbounded mismatch even in the successful family | 23 | [windSum](Decoder.lean#L52-L57), [windSumBound](Decoder.lean#L59-L64), [phaseAtTwo](Transport.lean#L106-L107), [psiRows](Arithmetic.lean#L48-L56), [regularizedEntire](Parent.lean#L38-L52), [zeroExclusionIffRH](Parent.lean#L54-L95), [mellinErrorAnalytic](Parent.lean#L97-L121), [arithmeticMellinIdentity](Parent.lean#L123-L178), [analyticODEExclusion](Parent.lean#L180-L202), [squareRootPsiRequiresRH](Parent.lean#L204-L232), [logarithmicSquareRootRequiresRH](Parent.lean#L234-L244), [wilsonTransferNecessity](Parent.lean#L256-L268) |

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
