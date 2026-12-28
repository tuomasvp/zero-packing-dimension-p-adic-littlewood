#!/usr/bin/env python3
"""Independent tests of the covering and dynamical calculations. No floating point."""
from fractions import Fraction as F
from itertools import product
from math import gcd
assert __debug__, 'Run with assertions enabled.'

def padic(x,p):
    x=F(x)
    if x==0:return F(0)
    a,b=x.numerator,x.denominator
    y=F(1)
    while a%p==0:a//=p;y/=p
    while b%p==0:b//=p;y*=p
    return y

def realcover():
    # Sweep open intervals with rational endpoints. This does not use the
    # 577-cell discretization. Keep endpoint ties strict.
    for p,m,Q in ((2,32,47),(3,27,100),(5,125,251)):
        margin=F(1);steps=0
        for kappa in range(m):
            arcs=[]
            for q in range(-Q,Q+1):
                if abs(q)<2:continue
                radius=F(1,10)/(abs(q)+F(1,2))/max(padic(q+kappa,p),F(1,m))
                assert radius==F(gcd(q+kappa,m),5*(2*abs(q)+1))
                center=F(-239*q,577)%1
                for j in (-1,0,1):
                    l,r=center+j-radius,center+j+radius
                    if l<1 and r>0:arcs.append((l,r))
            right=0
            for a,b in sorted(arcs):
                if b<=right:continue
                assert a<right,(p,m,Q,kappa,right,a,b)
                margin=min(margin,right-a);steps+=1
                right=b
                if right>1:break
            assert right>1
            margin=min(margin,right-1)
        print(f'Open circle cover p={p}, residues={m}, sweep advances={steps}, minimum positive overlap or excess={margin}.')

def mat(a,b,c,d):return (F(a),F(b),F(c),F(d))
def L(x):return mat(1,0,x,1)
def d(a,b):return mat(a,0,0,b)
def dot(A,B):
    a,b,c,d=A;e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def times(*args):
    a=args[0]
    for v in args[1:]:a=dot(a,v)
    return a
W=mat(0,1,-1,0)
def exact_actions():
    totals=0
    for p in (2,3,5,7):
        b=p*p
        a=d(F(1,p),p);h=d(p,F(1,p))
        for t in range(b):
            for tail,z in product([F(0),F(1,13),F(12,13),F(1)],[0,-1,3,47]):
                x=(t+tail)/b
                # Same simultaneous right factor at both places.
                right=times(h,L(t))
                assert times(a,L(-x),right)==L(-tail)
                assert times(h,W,L(z),right)==times(W,L(b*z+t))
                totals+=1
    print('Two-place digit conjugacies',totals)
    c=0
    for p,i,A,r,x,y in product((2,3,5),range(7),(0,1,4,11),(0,7),
                                  (F(1,3),F(4,7)),(F(3,11),F(5,13))):
        b=p**2
        g=d(F(1,p**i),p**i)
        old=times(g,L(-(A+x)/b**i))
        new=times(g,L(-(A+y)/b**i))
        assert times(L(x-y),old)==new
        j=d(p**r,F(1,p**r))
        assert times(j,L(x-y),d(F(1,p**r),p**r))==L((x-y)/p**(2*r))
        c+=1
    print('Conditional-future shears and backward contraction identities',c)

def windows():
    count=freq=0
    for p,n in product((2,3,5),range(5)):
        B=p**(2*n)
        for kappa in (-18,-1,0,8,23):
            r=(-kappa)%B
            for j in (-7,-2,2,9):
                q=j*B+r
                X=F(239,577)
                delta=F(2,13)
                nearest=lambda v: min(v%1,1-v%1)
                a=abs(q)*nearest(q*X+delta)*padic(q+kappa,p)
                c=abs(j)*nearest(j*(X*B%1)+delta+X*r)*padic(j+F(kappa+r,B),p)
                assert a==F(abs(q),B*abs(j))*c
                assert a<=F(3,2)*c and B<=abs(q)<=10*B
                freq+=1
            for a0 in (-2,1,7):
                q=a0*B+r
                for time in (1,F(p+1,2),p**2):
                    for v in (-4,0,3):
                        err=v-F(q*17,29)-F(1,17)
                        u=F(q,p**n*time)
                        w=time*err/p**n
                        assert abs(u*w)*padic(F(-(q+kappa),B),p)==abs(q*err)*padic(q+kappa,p)
                        assert padic(F(q+kappa,B),p)<=1
                        count+=1
    print('Product cancellations',count,'and residue-restricted replacements',freq)

def shortest(x,p,i):
    # Exact two-dimensional Gauss reduction on the columns, with scale restored.
    A=(F(1,p**i),-p**i*x)
    B=(F(0),F(p**i))
    norm=lambda v:v[0]**2+v[1]**2
    for _ in range(200):
        if norm(B)<norm(A):A,B=B,A
        k=round((A[0]*B[0]+A[1]*B[1])/norm(A))
        if k==0:return A,norm(A)
        B=(B[0]-k*A[0],B[1]-k*A[1])
    raise ArithmeticError

def drift():
    # With H=-log(length) in the cusp, exponentiate twice to test the
    # three inequalities in (5) using rational arithmetic.
    counter=deep=down=tiny=0
    for p,J in ((2,5),(3,4),(5,3)):
        b=p*p;d=F(1,4)
        assert p**J*d*d>=1+d*d
        threshold=16*p**(4*J)
        for small in (0,1,7,13):
            for t in (25,39,58):
                x=F(3,11)+F(small,p**(2*t))
                data=[shortest(x,p,i) for i in range(2*t+J+1)]
                def expF(i):return max(1,1/(threshold*data[i][1]))
                for i in range(2*t+1):
                    (a,b0),norm=data[i]
                    near=norm<=F(1,16) and abs(b0)<=d*abs(a)
                    desc=norm*threshold*p**(2*J)<1
                    change=expF(i+J)/expF(i)
                    upper=F(p)**(3*J*int(near)-J*int(desc))
                    assert change<=upper
                    counter+=1
                    deep+=desc
                    down+=change<1
                    tiny+=near
                    if near:
                        assert a
                        q=a*p**i
                        r=b0/p**i+q*x
                        assert q.denominator==r.denominator==1
                        assert 4*abs(q)<=p**i and abs(x-r/q)*b**i<=d
    assert min(deep,down,tiny)>0
    print(f'Height comparisons {counter}, deep cases {deep}, actual descents {down}, narrow-direction cases {tiny}.')
if __name__=='__main__':
    realcover()
    exact_actions()
    windows()
    drift()

