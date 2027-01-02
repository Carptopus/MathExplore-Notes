"""Finite rational enclosures for B3. No third-party dependencies or file I/O."""
from math import isqrt
from fractions import Fraction as R

S = 10**22


class I:
    def __init__(self, x, y=None):
        if y is None:
            x = R(x)*S
            self.l, self.u = x//1, -((-x)//1)
        else:
            self.l, self.u = x, y
        assert self.l <= self.u

    def __add__(self, y):
        y = box(y)
        return I(self.l+y.l, self.u+y.u)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.u, -self.l)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return (-self) + y

    def __mul__(self, y):
        y = box(y)
        ends = [a*b for a in (self.l, self.u) for b in (y.l, y.u)]
        return I(min(ends)//S, -((-max(ends))//S))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        if y.u < 0:
            return (-self)/(-y)
        assert y.l > 0
        return self*I(S*S//y.u, -((-S*S)//y.l))

    def __rtruediv__(self, y):
        return box(y)/self

    def __pow__(self, n):
        assert n >= 0
        v = I(1)
        for _ in range(n):
            v = v*self
        return v

    def sqrt(self):
        assert self.l >= 0
        return I(isqrt(self.l*S), isqrt(self.u*S)+1)

    def inside(self, a, b):
        return self.l > box(a).u and self.u < box(b).l

    def check(self, a, b):
        assert self.inside(a, b), (self.l, self.u, a, b)


def box(x):
    return x if isinstance(x, I) else I(x)


def step(s):
    b = 5*s-s/(1-s)
    return 8/(6+b+(20-4*b+b*b).sqrt())


def data(s, n):
    u, v, w, c, d, e = s, I(1), I(0), 1+s, I(1), I(0)
    for i in range(3, n+1):
        # F decreasing at the first inputs below 3/8; increasing after.
        if u.u <= I('0.375').u:
            y = I(step(I(u.u, u.u)).l, step(I(u.l, u.l)).u)
        else:
            assert u.l > I('.55').u + I('.003').u
            y = I(step(I(u.l, u.l)).l, step(I(u.u, u.u)).u)
        ap = -4/y**2 - 1/(1-y)**2
        fp = (5-1/(1-u)**2)/ap
        fpp = (-2/(1-u)**3-(8/y**3-2/(1-y)**3)*fp**2)/ap
        u, v, w = y, fp*v, fpp*v*v+fp*w
        c, d, e = 1+u*c, v*c+u*d, w*c+2*v*d+u*e
    return u, v, w, c, d, e


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    assert not I(2).sqrt().inside('1.415', '1.416')  # negative control
    (I(2).sqrt()**2).check('1.99999', '2.00001')
    for j in range(15):
        s = I(j*S//40, (j+1)*S//40)
        u, v, w, c, d, e = data(s, 6)
        for val, l, h in [(u,'.716','.721'), (v,'-.019','-.005'),
                          (w,'.022','.053'), (c,'2.91','2.96'),
                          (d,'.009','.121'), (e,'.058','.485')]:
            val.check(l, h)
    print('15/15 cells: r6, C6 and derivatives through order two')
    r = 4/(1+I(21).sqrt())
    C = 1/(1-r)
    for s, lo, hi, dlo, dhi in [('0','1.2397','1.2398','.074','.075'),
                                ('.11','1.24404','1.24406','.003','.004'),
                                ('.12','1.24404','1.24407','-.003','-.002'),
                                ('.25','1.2379','1.2381','-.094','-.093'),
                                ('.76','.9000','.9002','-2.94','-2.93')]:
        u, v, _, c, d, _ = data(I(s), 22)
        den = C*r**22
        c.check(3, 4)
        d.check(-1, 1)
        ((u-r)/den).check('-.0000003', '.0000003')
        (v/den).check('-.000003', '.000003')
        ((C-c)/den).check(lo, hi)
        (-d/den).check(dlo, dhi)
        print('G22, derivative and residuals:', s, 'OK')
    print('controls OK')


if __name__ == '__main__':
    main()
