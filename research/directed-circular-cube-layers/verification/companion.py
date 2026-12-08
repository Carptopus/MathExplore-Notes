"""普通圈组成矩阵 L 和排段起点 M；直接检验局部矩阵的初等条目。"""
from collections import Counter
from local_words import clauses
Q=1<<72
def dec(x):
    a=[]
    while x:
        y=(x+Q//2)%Q-Q//2;a.append(y);x=(x-y)//Q
    return a
def entry(name,i,R):
    U=Counter()
    for (s,w),c in clauses(name,Q).items():
        V={(i,s):c}
        for t in w:
            W=Counter()
            for (j,k),v in V.items():
                if j:
                    if t=='T':W[j-1,k]+=v
                else:
                    for l in range(1+(t=='T'),R+1):
                        h=(Q**l-Q)//(Q-1) if t=='T' else (Q**l-1)//(Q-1)
                        W[l-1,tuple(sorted(k+(l,)))]+=v*h
            V=W
        U.update(V)
    return {k:v for k,v in U.items() if v}
def decompose(v,s):
    a=dec(v);a += [0]*(s+1-len(a))
    assert len(a)==s+1 and a==a[::-1]
    l=[b-c for b,c in zip(a[:s//2+1],[0]+a)]
    assert all(c>=0 for c in l)
    return l
def extend(v,s):
    return sum(c*Q**i*((Q**(s+2-2*i)-1)//(Q-1)) for i,c in enumerate(decompose(v,s)))
def normalized(U,j):
    return {(k[:-1],k[-1]-j):v for (h,k),v in U.items() if h==j}
if __name__=='__main__':
    Z=16;R=Z+7
    for name,E,L in [('B',3,2),('D',5,3),('G',7,4),('K',6,3),('H',9,5)]:
        count=tails=0
        for i in range(L+1):
            U=entry(name,i,R)
            for (j,k),v in U.items():
                if j<=Z:
                    decompose(v,E+j-i);count+=1
            if i<L:
                lhs=normalized(U,Z+1)
                rhs={k:extend(v,E+Z-i) for k,v in normalized(U,Z).items()}
                assert lhs==rhs;tails+=len(rhs)
        print(name,'local coefficients',count,'interval tails',tails)
