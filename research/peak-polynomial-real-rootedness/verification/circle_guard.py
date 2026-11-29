"""Exact rational unit-circle inequalities; no numerical roots or sampling."""
from math import comb
from sympy import I, Poly, QQ, Rational as R, symbols

x = symbols("x")
def P(c): return Poly(c, x, domain=QQ.algebraic_field(I))
one = P(1)
z = P(-7+5*I/2+x/2)
w = z+8
A = w
for j in range(2, 8): A *= z+j
A = A.mul_ground(R(1,40320))
B = -w
for j in range(4, 8): B *= z+j
B = B.mul_ground(R(1,720))
C = (w*(z+6)*(z+7)).mul_ground(R(1,24))
ref = 17*A+3*B+C-w.mul_ground(R(1,2))+1
d = [P(0) for _ in range(13)]
bc = one
for j in range(1,13):
    bc = (bc*(w-j+1)).mul_ground(-R(1,j))
    d[j] = bc.mul_ground(R(1,j+1))
for j,add in enumerate([0,w.mul_ground(R(1,2)),-28*A-5*B-2*C,C,14*A+3*B,-B,-4*A,A]):
    d[j] += add

# Strict linear-term dominance for the comparison polynomial at |x|=1.
ceil1000 = [232,1505,856,221,34,4,1,1]
for j,v in enumerate(ceil1000):
    c = ref.nth(j)
    assert (c*c.conjugate()).expand() < R(v,1000)**2
assert (ref.nth(1)*ref.nth(1).conjugate()).expand() > R(3,2)**2
assert sum(ceil1000)-ceil1000[1] < 1500

# For t in [0,1], x=i^q (1+it)/(1-it), covers the q-th quadrant.
def arc(p,q):
    return sum(((one+P(I*x))**j * (one-P(I*x))**(12-j)).mul_ground(
        p.nth(j)*I**(q*j)) for j in range(13))
def normpoly(p):
    bar = Poly.from_list([v.conjugate() for v in p.all_coeffs()], x,domain=p.domain)
    return (p*bar).set_domain(QQ)
def positive(b,depth=0):
    if min(b)>0: return depth
    if depth>=10: raise ValueError("unresolved Bernstein cell")
    layers=[b]
    while len(layers[-1])>1:
        t=layers[-1]
        layers.append([(a+c)/2 for a,c in zip(t,t[1:])])
    return max(positive([r[0] for r in layers],depth+1),
               positive([r[-1] for r in layers[::-1]],depth+1))
den=Poly((1+x*x)**12,x,domain=QQ)
depths=[]
for q in range(4):
    refnorm=normpoly(arc(ref,q))
    for i in range(13):
        h=sum((d[j].mul_ground(R(comb(i,j),2**j*comb(12,j))) for j in range(i+1)),P(0))
        f=refnorm-2*normpoly(arc(h,q))-den.mul_ground(2*R(9,25)**2)
        coeff=[sum(f.nth(j)*R(comb(n,j),comb(24,j)) for j in range(n+1)) for n in range(25)]
        depths.append(positive(coeff))
print("PASS: comparison has one zero; 52 strict rational arc inequalities; max depth",max(depths))
