"""Ramanujan's second formula for the perimeter of an ellipse and the improved formula P_star.

Exact perimeter P = 4 a E(e) by the arithmetic-geometric mean, in 60-digit decimal arithmetic (a = 1, b = r).
  python3 ramanujan_ellipse.py           table of relative errors (%) for p = 6..12, and the series in h
  python3 ramanujan_ellipse.py curves    writes errors.dat (the data of the two figures, p = 6)
No dependency beyond the Python standard library.
"""
import sys
from decimal import Decimal as Dm, getcontext
from fractions import Fraction as F
getcontext().prec = 60
def pi():
    getcontext().prec += 2
    three = Dm(3); lasts, t, s, n, na, d, da = 0, three, 3, 1, 0, 0, 24
    while s != lasts:
        lasts = s; n, na = n+na, na+8; d, da = d+da, da+32; t = (t*n)/d; s += t
    getcontext().prec -= 2
    return +s
PI = pi()
def E_of(r):            # complete elliptic integral E(e) with b/a = r, a = 1, by AGM
    a, b = Dm(1), Dm(r); c2 = 1 - b*b      # c0^2 = e^2
    s = c2 / 2; k = Dm(1)                   # sum 2^(n-1) c_n^2, n = 0 term = c0^2/2
    while True:
        an, bn = (a+b)/2, (a*b).sqrt(); cn = (a-b)/2
        k *= 2; term = k/2*cn*cn
        s += term; a, b = an, bn
        if term < Dm(10)**-55: break
    K = PI/(2*a)
    return K*(1 - s)
def P_exact(r): return 4*E_of(r)
def h_of(r): r = Dm(r); return ((1-r)/(1+r))**2
def R2(r):
    r = Dm(r); h = h_of(r); return PI*(1+r)*(1 + 3*h/(10 + (4-3*h).sqrt()))
C = 4/PI - Dm(14)/11; B = -1/(8*PI)
def Pstar(r, p):
    r = Dm(r); h = h_of(r); s = (4-3*h).sqrt(); t = s - 2
    L = (1-h)**2*(1-h).ln() if h < 1 else Dm(0)
    return PI*(1+r)*(1 + 3*h/(10+s) + C*t**6 + B*h**p*L)
def curves(fn='errors.dat', N=241):
    out = ['r eR2 eStar ratio']
    for i in range(N):
        r = Dm(10) ** Dm(-4 + i * (4 - 0.004321) / (N - 1))
        P = P_exact(r); a = abs((R2(r) - P) / P); b = abs((Pstar(r, 6) - P) / P)
        out.append('%.6e %.6e %.6e %.6e' % (float(r), float(a), float(b), float(b / a)))
    open(fn, 'w').write('\n'.join(out) + '\n')
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'curves':
    curves()
elif __name__ == '__main__':
    print('C =', float(C), ' B =', float(B))
    rs = ['0.10','0.25','0.50','0.75','0.90','0.99','0.01','0.001','0.0001']
    for p in range(6, 13):
        row = []
        for r in rs:
            P = P_exact(r); row.append('%.2e' % float((Pstar(r,p)-P)/P*100))
        print('p=%2d' % p, ' '.join(row))
    print('R2  ', ' '.join('%.2e' % float((R2(r)-P_exact(r))/P_exact(r)*100) for r in rs))
    # series in h: exact coefficients binom(1/2,n)^2 vs R2
    N = 8
    def binom_half(n):
        c = F(1)
        for i in range(n): c *= (F(1,2) - i) / (i + 1)
        return c
    ex = [binom_half(n)**2 for n in range(N)]
    # sqrt(4-3h) = 2 sqrt(1 - 3h/4) series
    sq = [2*binom_half(n)*F(-3,4)**n for n in range(N)]
    den = sq[:]; den[0] += 10          # 10 + sqrt(4-3h)
    inv = [F(0)]*N; inv[0] = 1/den[0]
    for n in range(1, N): inv[n] = -sum(den[k]*inv[n-k] for k in range(1, n+1))/den[0]
    r2 = [F(0)]*N; r2[0] = F(1)
    for n in range(1, N): r2[n] += 3*inv[n-1]
    for n in range(N): print(n, ex[n], r2[n], ex[n]-r2[n])
