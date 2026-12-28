#!/usr/bin/env python3
"""Prove the small finite cover by closed cells contained in open arcs."""
from math import gcd
CASES=[(2,32,47),(3,27,100),(5,125,251)]
def test(p,M,Q,B):
    L=577*B
    worst=2*Q
    for a in range(M):
        changes=[0]*(L+1)
        for j in range(2,Q+1):
            for q in (-j,j):
                c=(-239*q*B)%L
                d=(L*gcd(a+q,M)-1)//(5*(2*j+1))
                lo=(c-d)%L
                width=min(2*d,L)
                n=min(lo+width,L)
                changes[lo]+=1
                changes[n]-=1
                if lo+width>L:
                    changes[0]+=1
                    changes[lo+width-L]-=1
        k=0
        for v in changes[:-1]:
            k+=v
            if k<=0:return False
            if k<worst:worst=k
    return worst
if __name__=='__main__':
    for p,M,Q in CASES:
        for B in [1,2,4,8,16,32,64,128,256]:
            r=test(p,M,Q,B)
            if r:
                print(f'p={p} modulus={M} upper={Q} B={B} cells={M*577*B} minimum={r} ratio={p*(Q+1)}')
                break
        else:raise ArithmeticError('No exact cover')
