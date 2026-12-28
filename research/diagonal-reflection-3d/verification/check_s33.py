"""Exact finite certificate for S33; only Python's standard library."""
from fractions import Fraction as F
from math import comb

C = F(41, 50)
rows = [
    [1, 0, 1, [[32, 25, 100, -63], [56, 25, 53, -28]]],
    [1, 0, 2, [[32, 25, 100, -50], [56, 25, 53, -22]]],
    [1, 0, 3, [[32, 25, 100, -38], [56, 25, 49, -13]]],
    [1, 1, 0, [[14, 100, 25, -73], [56, 25, 25, -38]]],
    [1, 1, 1, [[20, 94, 100, -55], [56, 25, 53, -32]]],
    [1, 1, 2, [[26, 69, 100, -42], [56, 25, 52, -22]]],
    [1, 1, 3, [[26, 95, 100, -25], [32, 53, 100, -20], [44, 25, 58, -12], [56, 25, 44, -2]]],
    [2, 0, 1, [[44, 25, 70, -78], [56, 25, 71, -47]]],
    [2, 0, 2, [[38, 25, 100, -69], [56, 25, 61, -38]]],
    [2, 1, 0, [[20, 100, 25, -97], [56, 32, 25, -69]]],
    [2, 1, 1, [[26, 88, 100, -77], [56, 25, 63, -54]]],
    [2, 1, 2, [[32, 98, 100, -59], [56, 25, 59, -39]]],
    [2, 2, 0, [[20, 100, 25, -85], [25, 62, 25, -75], [56, 25, 25, -54]]],
    [2, 2, 1, [[26, 89, 100, -75], [38, 39, 85, -55], [56, 25, 62, -40]]],
    [2, 2, 2, [[26, 70, 100, -55], [35, 46, 100, -45], [36, 25, 77, -34], [41, 25, 73, -34], [56, 25, 60, -30]]],
    [3, 0, 1, [[56, 25, 66, -95]]],
    [3, 1, 0, [[26, 100, 25, -119], [56, 34, 25, -85]]],
    [3, 1, 1, [[38, 50, 100, -97], [56, 33, 57, -75]]],
    [3, 2, 0, [[26, 100, 25, -108], [56, 33, 25, -80]]],
    [3, 2, 1, [[32, 86, 100, -90], [56, 31, 68, -70]]],
    [3, 3, 0, [[26, 100, 25, -97], [31, 66, 25, -85], [56, 30, 25, -73]]],
    [3, 3, 1, [[26, 98, 100, -82], [38, 41, 91, -68], [53, 33, 69, -64], [56, 25, 70, -50]]],
]


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def positive_integral(a, t):
    # Confluent divided differences of (u-t)_+^4 at the four knots.
    knots = sorted(a)
    d = [max(z-t, 0)**4 for z in knots]
    for n in range(1, 4):
        d = [(d[i+1]-d[i])/(y-x) if y != x
             else comb(4, n)*max(x-t, 0)**(4-n)
             for i, (x, y) in enumerate(zip(knots, knots[n:]))]
    return d[0]


def product(b, x, y):
    # Bernstein coefficients of b(z)*z on the interval [x,y].
    n = len(b)
    return [((n-i)*x*(b[i] if i < n else 0)
             + i*y*(b[i-1] if i else 0))/n for i in range(n+1)]


def lower(cost, a, f, m):
    low = cost*m + max(0, a+f/2)/F(8)
    for i in range(16):
        x, y = F(i, 32), F(i+1, 32)
        # z^3(a+fz) by multiplication, then add cost*(1-z).
        b = [a+f*x, a+f*y]
        for _ in range(3):
            b = product(b, x, y)
        bmin = min(v + cost*(1-x-(y-x)*j/4) for j, v in enumerate(b))
        low = min(low, max(cost*(1-y), bmin))
    return low


def verify(table):
    cases = {(k,j,l) for k in (1,2,3) for j in range(k+1)
             for l in range(5-k) if j+l}
    upper = []
    for k, j, l, blocks in table:
        check((k,j,l) in cases, ('class',k,j,l))
        cases.remove((k,j,l))
        left = F(0)
        for row in blocks:
            right, w, p, t = (F(z,100) for z in row)
            check(left < right <= F(14,25), ('range',row))
            m = max(F(i,1000) for i in range(501) if F(1000-i,1000)**3 >= right)
            weights = [w]*j + [F(0)]*(k-j) + [p]*l + [F(0)]*(4-k-l)
            check(all(F(1,4) <= v <= 1 for v in (w,p)), ('dual',row))
            a = [2*v/(3*C) - int(i < k) for i,v in enumerate(weights)]
            h = positive_integral(a,t)
            for e in (left,right):
                q = 1-e
                bound = q*(k+4*t-3*e)+h
                for v, b in zip(weights,a):
                    if v:
                        bound -= lower(q*(4*v-1)/(3*C), 4*(b-t), sum(a)-4*b, m)
                item = (bound,k,j,l,row,e)
                check(bound < 0, ('sign',item))
                upper.append(item)
            left = right
        check(left == F(14,25), ('gap',k,j,l))
    check(not cases, ('missing',cases))
    return len(upper), max(upper)


if __name__ == '__main__':
    check(positive_integral([F(1)]*4,F(0)) == 4, 'constant')
    check(positive_integral(list(map(F,[0,0,0,1])),F(1,2)) == F(1,16), 'cap')
    num, worst = verify(rows)
    print('classes',len(rows),'endpoints',num,'worst',worst)
    for bad,reason in [(rows[:-1],'missing'),
                       ([[1,0,1,[[56,25,24,0]]]]+rows[1:],'dual'),
                       ([[1,0,1,[[56,25,25,200]]]]+rows[1:],'sign')]:
        try:
            verify(bad)
        except ValueError as exc:
            check(exc.args[0][0] == reason, exc)
        else:
            raise ValueError('negative control was accepted')
    print('controls: constant, cap, missing class, invalid weight, failed sign: PASS')
