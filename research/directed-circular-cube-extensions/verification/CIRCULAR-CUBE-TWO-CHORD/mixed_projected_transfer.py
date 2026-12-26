"""S50. A marked three-vertex cut and the negative unmarked sector in one scan."""
from functools import lru_cache
from itertools import product

# (old-neighbours, forward old->new mask, survivors among old+new)
HEAD=((0,0,(0,)),(1,1,(0,1)),(3,3,(0,1,2)),(6,6,(0,1,2,3)),(14,14,(0,3,4)))
STEP=(6,6,(0,2,3))
GADGET=((6,6,(0,1,2,3)),(14,14,(0,3,4)),(6,6,(0,1,2,3)),(14,14,(0,3,4)))
END=((7,6,(0,2,3)),(7,6,()))
ZERO=((),0,0,0,0,0)

@lru_cache(36000)
def edges(s,op):
    rows,colour,out,m,k0,k1=s
    nb,fw,keep=op
    n=len(rows);bit=1<<n;full=2*bit-1
    kept=sum(1<<i for i in keep);gone=full^kept
    def pack(x):return sum((x>>j&1)<<i for i,j in enumerate(keep))
    ret=[]
    for flag in (0,1):
        if m+flag>3:continue
        cr=colour+bit*flag;other=nb&(colour if flag==0 else ~colour)
        # Every cross edge is directed marked -> unmarked, and is not
        # an internal out-edge when certifying the two induced single sinks.
        forced_pred=other if not flag else 0
        same=nb^other
        pred=same
        while True:
            succ=same^pred;after=succ
            for i,r in enumerate(rows):
                if succ>>i&1:after|=r
            if not after&pred:
                rr=tuple(r|after|bit if (r|1<<i)&pred else r for i,r in enumerate(rows))+(after,)
                oo=out|pred|(bit if succ else 0)
                sinks=gone&~oo
                z=k0+(sinks&~cr).bit_count();o=k1+(sinks&cr).bit_count()
                if z<=1 and o<=1:
                    # Once all marks disappear from the frontier no future
                    # marked vertex can connect to them.
                    if not (0<m+flag<3 and not cr&kept):
                        nk=(tuple(pack(rr[i]) for i in keep),pack(cr),pack(oo),m+flag,z,o)
                        inc=forced_pred|pred
                        w=(inc&fw).bit_count()+((nb^inc)&~fw).bit_count()
                        ret.append((nk,w))
            if pred==0:break
            pred=(pred-1)&same
    return tuple(ret)

def kernel(states,ops):
    for op in ops:
        states={t for s in states for t,w in edges(s,op)}
    return states

def build():
    starts=kernel({ZERO},HEAD)
    mid=set(starts)
    while True:
        nn=mid|kernel(mid,(STEP,))|kernel(mid,GADGET)
        if mid==nn:break
        mid=nn
        assert len(mid)<2400
    return tuple(sorted(mid))

def apply(tab,ops,q):
    for op in ops:
        new={}
        for s,v in tab.items():
            for t,w in edges(s,op):new[t]=new.get(t,0)+v*q**w
        tab=new
    return tab

def terminal(s):
    _,_,_,m,k0,k1=s
    if (k0,k1,m)==(1,1,3):return 1
    if (k0,k1,m)==(1,0,0):return -1
    return 0

def val(u,v,q):
    h=apply({ZERO:1},HEAD+(STEP,)*(6*u-3)+GADGET+(STEP,)*(6*v-6)+END,q)
    return sum(terminal(s)*x for s,x in h.items())

if __name__=='__main__':
    states=build()
    print(len(states),edges.cache_info(),flush=True)
    print(val(1,1,2)%1000003)
