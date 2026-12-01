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

"""Independent 14-state determinant and conditional-moment tests."""
from argparse import ArgumentParser
import math,json
from pathlib import Path
import sympy as sp
from scipy.integrate import quad
P=Path(__file__).resolve().parents[1]
def edge_matrix(z,e):
    edges=[(0,1),(0,2),(2,3),(3,1),(0,4),(4,5),(5,1)]
    dirs=edges+[(v,u) for u,v in edges];w=dict.fromkeys(dirs,1)
    w[2,3]=1/z;w[3,2]=z;w[4,5]=e*z;w[5,4]=e/z
    return sp.Matrix(14,14,lambda i,j:w[dirs[j]] if dirs[i][1]==dirs[j][0] and dirs[j][1]!=dirs[i][0] else 0)
def spectral_checks():
    z,u=sp.symbols('z u',nonzero=True);x=sp.symbols('x');a=(z+1/z)/2
    polys=[1-4*a*u**4+(2-4*a*a)*u**6+4*a*a*u**8+4*a*u**10+u**12-4*u**14,1+(4*a*a-2)*u**6+(4-4*a*a)*u**8+u**12-4*u**14]
    for e,poly in zip([1,-1],polys):
        B=edge_matrix(z,e)
        if sp.cancel(B.charpoly(x).as_expr()-x**14*poly.subs(u,1/x))!=0:raise ValueError("Full characteristic polynomial")
        if sp.cancel((B**4).trace()/4-2*a*(1+e))!=0:raise ValueError("Rooted fourth trace")
    if sp.expand(polys[0].subs(z,1)-(1-u**6)*(1-u**3-2*u**4)*(1+u**3-2*u**4)):raise ValueError("Trivial-field factorization")
def moment(s,k):
    def density(t):return math.sin(t)**2*math.exp(s*(math.cos(t)-1))
    z=quad(density,0,math.pi,epsabs=1e-13,epsrel=1e-13)[0]
    return quad(lambda t:math.cos(k*t)*density(t),0,math.pi,epsabs=1e-13,epsrel=1e-13)[0]/z
def main():
    ap=ArgumentParser(description=__doc__);ap.add_argument("--write",action="store_true");args=ap.parse_args();spectral_checks();rows=[]
    for s in (0,1,2,4,8,18,50):
        for k in range(1,9):
            c=moment(s,k)
            if s and not -1e-12<=1-c<=3*k*k/(2*s)+1e-12:raise ValueError("Winding bound")
            if s==0 and abs(c-(-.5 if k==2 else 0))>1e-12:raise ValueError("Haar moment")
            rows.append(dict(s=s,k=k,mean=round(c,10)))
    dest=P/"records/radial-moments.json"
    if args.write:dest.write_text(json.dumps(rows,indent=2)+"\n")
    else:
        saved=json.loads(dest.read_text())
        if len(saved)!=len(rows) or any((a["s"],a["k"])!=(b["s"],b["k"]) or abs(a["mean"]-b["mean"])>2e-10 for a,b in zip(saved,rows)):raise ValueError("Quadrature replay")
    print("Validated both symbolic edge determinants, both rooted traces, one factorization and 56 diagnostic angular moments.")
if __name__=="__main__":main()

# Licence. MIT License Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V. Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software. THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE. Previously released W2 materials retain their own attribution.
