"""精确检验重叠耳能否在两个端点不收缩时写成普通路径与一次切开。"""
from itertools import product,combinations
from functools import cache
from collections import Counter
from math import prod
import sympy as sp

@cache
def parts(n,lo=1):
    if n==0:return ((),)
    return tuple((i,)+p for i in range(lo,n+1) for p in parts(n-i,i))

def words(L):
    return [(s,w) for l in range(1,L+1) for w in (('T'*l,)+tuple('T'*i+'J'+'T'*(l-i-1) for i in range(l))) for s in parts(L-l)]

def polys(k,x):
    es=[1]+[0]*k
    for a in x:
        for i in range(k,0,-1):es[i]+=a*es[i-1]
    return es
def matrix_data(L,x,q,gadgets):
    r=len(x);T=sp.Matrix(r,r,lambda a,b:x[b]*(q if a<b else 1 if a>b else 0));J=sp.Matrix(r,r,lambda a,b:x[b])
    e=polys(L,x);I=sp.eye(r);P=[I]
    for i in range(L):P.append(P[-1]*T)
    cols=[]
    for s,w in words(L):
        v=prod(e[h] for h in s)
        M=P[len(w)] if 'J' not in w else P[w.index('J')]*J*P[len(w)-w.index('J')-1]
        cols.append(list(v*M))
    for E in gadgets:
        a=[0]*(r*r)
        for c in product(range(r),repeat=L+1):
            if any(c[i]==c[j] for i,j in E):continue
            a[c[0]*r+c[-1]]+=prod(x[v] for v in c[1:])*q**sum(c[i]<c[j] for i,j in E)
        cols.append(a)
    return list(zip(*cols))

def edges(L,extra):return tuple((i,i+1) for i in range(L))+tuple(extra)
def clauses(name,q):
    d=q+1;h=q*q+q+1;b=q*q+3*q+1
    if name in ('D','K'):
        c=d if name=='K' else 1
        out={((), 'TTT'):d*h if name=='K' else d*d,((1,),'TT'):q*d*c,((2,),'J'):q*q*d*c}
        for w in ('TTJ','TJT','JTT'):out[(),w]=-q*d*c
        if name=='K':out[(2,),'T']=q*q*d
    elif name=='G':
        out={((), 'TTTT'):d**3, ((1,),'TTT'):q*b,((2,),'TT'):q*q*d,((3,),'J'):q*q*d*h}
        for w in ('TJ','JT'):out[(2,),w]=q*q*d*d
        for w in ('JTTT','TTTJ'):out[(),w]=-q*d*d
        for w in ('TJTT','TTJT'):out[(),w]=-q*b
    elif name=='H':
        out={((1,3),'J'):q**4*d,((4,),'J'):q**2*d**3*(q*q+1),
             ((1,1),'TTT'):q**3,((2,),'TTT'):q**2*d*d,((1,),'TTTT'):q*d*(q*q+4*q+1),((),'TTTTT'):d**4}
        for w in ('JT','TJ'):
            out[(1,2),w]=q**4;out[(3,),w]=q**2*h*b
        for i in range(3):out[(2,),'T'*i+'J'+'T'*(2-i)]=q**2*d*(b if i==1 else d*d)
        for i in range(4):out[(1,),'T'*i+'J'+'T'*(3-i)]=-q**3
        for i in range(5):out[(),'T'*i+'J'+'T'*(4-i)]=-q*d*(d*d if i in (0,4) else b)
    elif name=='B':
        out={((),'TT'):d,((1,),'T'):q,((),'TJ'):-q,((),'JT'):-q}
    return out

def certify(name,L,E):
    # 比较每个端点及每个内部颜色多重集的完整 q 多项式。
    r=L+1
    for q in range(len(E)+1):
        exp=Counter();rhs=Counter()
        for c in product(range(r),repeat=L+1):
            if all(c[i]!=c[j] for i,j in E):
                exp[c[0],c[-1],tuple(sorted(c[1:-1]))]+=q**sum(c[i]<c[j] for i,j in E)
        for (s,w),weight in clauses(name,q).items():
            for c in product(range(r),repeat=len(w)+1):
                if any(t=='T' and c[i]==c[i+1] for i,t in enumerate(w)):continue
                v=weight*q**sum(t=='T' and c[i]<c[i+1] for i,t in enumerate(w))
                for hh in product(*(combinations(range(r),a) for a in s)):
                    rhs[c[0],c[-1],tuple(sorted(c[1:-1]+sum(hh,())))]+=v
        assert all(exp[k]==rhs[k] for k in exp.keys()|rhs.keys())
    print(name,'all ordered types, q degree <=',len(E),': PASS')
def solve(L,gs,q):
    ns=len(words(L));A=[]
    for x in [[1,3,4,7,8],[2,6,1,3],[3,1,4,2,5]]+([[3,1,7,5,9,2],[5,3,7,11,2,1],[1,3,8,6,2,9]] if L>=5 else []):
        A+=matrix_data(L,x,q,gs)
    B=sp.Matrix(A).to_DM().to_field()
    R,p=B.rref()
    print('q',q,'cols',ns,'pivots',p)
    R=R.to_Matrix()
    if all(i<ns for i in p):
        return [{words(L)[j]:R[i,ns+t] for i,j in enumerate(p) if R[i,ns+t]} for t in range(len(gs))]
if __name__=='__main__':
    for name,L,ch in [('B',2,[(0,2)]),('D',3,[(0,2),(1,3)]),('K',3,[(0,2),(1,3),(0,3)]),('G',4,[(0,2),(1,3),(2,4)]),('H',5,[(i,i+2) for i in range(4)])]:
        certify(name,L,edges(L,ch))
