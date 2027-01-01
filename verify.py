"""Exact upper bounds on risk ratios. Python 3, no external packages."""
from fractions import Fraction as F
from math import factorial as fac

if not __debug__:
    raise RuntimeError("Enable assertions")


def check_moments():
    # Centered count difference. Its log MGF has zero constant and
    # linear terms. Even coefficients have S and odd ones have mu.
    # Keys record powers of t, S and mu.
    k = {(i,1-i%2,i%2): F(1,fac(i)) for i in range(2,7)}
    c = {(0,0,0): F(1)}
    terms = {}
    for j in range(1,4):
        d = {}
        for (i,a,b),v in c.items():
            for (r,h,l),w in k.items():
                if i+r <= 6:
                    key = i+r,a+h,b+l
                    d[key] = d.get(key,0)+v*w
        for key,v in d.items():
            terms[key] = terms.get(key,0)+v/fac(j)
        c = d
    def moment(i):
        return {(a,b):v*fac(i) for (r,a,b),v in terms.items() if r == i}
    assert moment(2) == {(1,0):1}
    assert moment(6) == {(1,0):1,(2,0):15,(0,2):10,(3,0):15}
    print("PASS: second and sixth central moments of the pilot difference")


def certificate(N,M,V,R,e,rho0,target):
    # K=1, a=pi/3, eta in [e,1], rho in [rho0,1].
    assert 1 < V and 0 < e <= 1 and 0 < rho0 <= 1 and R > 0
    h2 = F(1,2*V)
    g2 = V
    n = (V*(h2+1/h2)-2)/4
    J = (V*(g2+F(1,g2))-2)/4
    assert n == F(4*V**2-3,8) and J == F(V**2-1,4)
    assert 0 < M < N-n and h2*V == F(1,2)
    w = V-1
    assert w*w < V*V-1
    # C2 <= b/eta, C6 <= k*(b/eta)^3. Only exact rationals below.
    b = F(1,M)+F(1,R)
    k = 15+F(25,R)+F(1,R**2)
    c = 2*h2/(V+w)+h2/g2*(1/rho0-1+J/R)+F(N-M,R)
    assert 0 < c < 1
    var = (N+9/(4*e))/(N-M-n)*(1-(1-c)*e+V/h2*b)
    bias = (4*N+9/e)*k*b**3/(36*e**2)
    total = var+bias
    assert total < target < 1
    print(f"PASS: N={N}, M={M}, V={V}, R={R}, eta >= {e}, rho >= {rho0}")
    print(f"  source n={n}, stored idler J={J}, initial reference cap at rho0={3*R/rho0+J}")
    print(f"  exact comparison bound {total} < {target}")


if __name__ == "__main__":
    check_moments()
    for d,k in [(50,999),(20,974),(2,590)]:
        certificate(10**6,10**4,3,10**8,F(1,d),F(1,2),F(k,1000))
    certificate(10**8,10**5,5,10**10,F(1,100),F(1,2),F(994,1000))
