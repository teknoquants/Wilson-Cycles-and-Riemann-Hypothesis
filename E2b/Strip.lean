/-
Licence. MIT License Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.
Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software.
THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.
Previously released W2 materials retain their own attribution.
-/

import Mathlib

open Finset Filter Asymptotics MeasureTheory
open scoped BigOperators Topology Matrix
set_option maxHeartbeats 1600000

namespace WilsonExample










def scatter (a b c : ℂ) : Matrix (Fin 3) (Fin 3) ℂ := !![0,b,c; a,0,c; a,b,0]

noncomputable def edgePoly (e z u : ℂ) : ℂ :=
 (1-scatter u (z⁻¹*u^3) (e*z*u^3)*scatter u (z*u^3) (e*z⁻¹*u^3)).det

def alignedPoly (a u : ℂ) : ℂ :=
  1-4*a*u^4+(2-4*a^2)*u^6+4*a^2*u^8+4*a*u^10+u^12-4*u^14

def balancedPoly (a u : ℂ) : ℂ :=
  1+(4*a^2-2)*u^6+(4-4*a^2)*u^8+u^12-4*u^14

theorem stripDetAligned (z u : ℂ) (hz : z≠0) : edgePoly 1 z u = alignedPoly ((z+z⁻¹)/2) u := by
  simp [edgePoly,scatter,alignedPoly,Matrix.det_fin_three,Matrix.mul_apply,Fin.sum_univ_three]
  field_simp
  <;> ring

theorem stripDetBalanced (z u : ℂ) (hz : z≠0) : edgePoly (-1) z u = balancedPoly ((z+z⁻¹)/2) u := by
  simp [edgePoly,scatter,balancedPoly,Matrix.det_fin_three,Matrix.mul_apply,Fin.sum_univ_three]
  field_simp
  <;> ring

theorem scalarFactorization (u : ℂ) :
    alignedPoly 1 u = (1-u^6)*(1-u^3-2*u^4)*(1+u^3-2*u^4) := by unfold alignedPoly; ring

theorem firstFourCoefficient (a : ℝ) : -4*a= -(2*(2*a)) := by ring

end WilsonExample

/-
MIT License

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
-/
