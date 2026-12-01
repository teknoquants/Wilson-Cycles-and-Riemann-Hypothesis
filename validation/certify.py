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

"""Certify both E.2b inputs at every real cutoff in [2,4096] with outward rational bounds."""
from argparse import ArgumentParser
import csv, io, json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CUTOFF=4096
SCALE=10**12
TERMS=20
def down(v):return v.numerator//v.denominator
def up(v):return -down(-v)
def log_near_one(y):
    t=(y-1)/(y+1)
    a=sum(2*t**(2*j+1)/(2*j+1) for j in range(TERMS))
    b=a+2*t**(2*TERMS+1)/((2*TERMS+1)*(1-t*t))
    return a,b
def log_interval(p):
    d=p.bit_length()-1
    a,b=log_near_one(F(2));u,v=log_near_one(F(p,2**d))
    return down(SCALE*(d*a+u)),up(SCALE*(d*b+v))
def interval_times(c,l):
    a,b=sorted(c*v for v in l)
    return down(a),up(b)
def primes(n):
    flags=[True]*(n+1);flags[:2]=[False,False]
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            for k in range(p*p,n+1,p):flags[k]=False
    return [p for p in range(2,n+1) if flags[p]]
def moments(p):
    a=F(p*p-1,p*p+1);prior,c=F(1),a
    while True:
        yield c
        prior,c=c,2*a*c-prior
def compute():
    entries={};ps=primes(CUTOFF)
    for p in ps:
        l=log_interval(p);n=p
        for k,w in enumerate(moments(p),1):
            if n>CUTOFF:break
            if n in entries:raise ValueError("Double-counted prime power")
            entries[n]=(p,k,w,l);n*=p
    if (entries[2][2],entries[3][2],entries[4][2])!=(F(3,5),F(4,5),F(-7,25)):raise ValueError("Phase anchors")
    psi=[0,0];cycles=[0,0];mismatch=[0,0];opposed=[0,0];theta=[0,0];rows=[]
    for n in range(2,CUTOFF+1):
        if n in entries:
            p,k,w,l=entries[n];q=(0,-1,0,1)[(k-1)%4]
            for total,delta in [(psi,l),(cycles,interval_times(w,l)),(mismatch,interval_times(1-w,l)),(opposed,interval_times(1-q,l))]:
                total[0]+=delta[0];total[1]+=delta[1]
            if k==1:theta[0]+=l[0];theta[1]+=l[1]
        right=n+1 if n<CUTOFF else n
        A=max(abs(y-e*SCALE) for y in cycles for e in (n,right));B=mismatch[1]
        if (5*A)**2>121*n*SCALE**2 or (5*B)**2>49*n*SCALE**2:raise ValueError(f"Finite envelope at {n}")
        if mismatch[0]<0 or psi[0]-cycles[1]>B or psi[1]-cycles[0]<mismatch[0] or opposed[1]<theta[0]:raise ValueError(f"Independent rows at {n}")
        rows.append((n,*psi,*cycles,*mismatch,*opposed,*theta,A))
    names=("n","psi_lo","psi_hi","cycles_lo","cycles_hi","B_lo","B_hi","opposed_lo","opposed_hi","theta_lo","theta_hi","A_upper")
    details=dict(cutoff=CUTOFF,interval_scale=SCALE,log_series_terms=TERMS,primes=len(ps),prime_powers=len(entries),real_cutoff_cells=len(rows),sharpened_A="11/5",sharpened_B="7/5")
    return names,rows,details
def main():
    ap=ArgumentParser(description=__doc__);ap.add_argument("--write",action="store_true");args=ap.parse_args()
    keys,rows,d=compute();buf=io.StringIO(newline="");writer=csv.writer(buf,lineterminator="\n");writer.writerow(keys);writer.writerows(rows)
    for key,s in [("finite-certificate.csv",buf.getvalue()),("finite-summary.json",json.dumps(d,indent=2)+"\n")]:
        p=ROOT/"records"/key
        if args.write:p.write_text(s)
        elif p.read_text()!=s:raise ValueError("Stale record "+key)
    print(f"Verified {len(rows)} real-cutoff cells and {d['prime_powers']} prime powers drawn from {d['primes']} primes.")
if __name__=="__main__":main()

# Licence. MIT License Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V. Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software. THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE. Previously released W2 materials retain their own attribution.
