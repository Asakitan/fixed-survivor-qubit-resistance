"""Exact moment and separability certificates for the k=6,7 examples."""
from fractions import Fraction as F
from math import prod

def fall(t,j):
    return prod(t-i for i in range(j))

def positive_weights(nodes,m):
    size=len(nodes)
    a=[[t**j for t in nodes]+[m[j]] for j in range(size)]
    for j in range(size):
        p=next(i for i in range(j,size) if a[i][j])
        a[j],a[p]=a[p],a[j]
        a[j]=[v/a[j][j] for v in a[j]]
        for i in range(size):
            if i!=j:
                f=a[i][j]
                a[i]=[s-f*t for s,t in zip(a[i],a[j])]
    weights=[r[-1] for r in a]
    if min(weights)<=0 or any(sum(w*t**j for t,w in zip(nodes,weights))!=m[j]
                                for j in range(size)):
        raise ArithmeticError("lower moment certificate failed")
    return weights

def example(k, labels, expected):
    N=256; h=k//2
    t=([F(0)] if k%2 else [])+[F(j,h+1) for j in range(1,h+1)]
    W=[int(N*x) for x in t]
    assert all(v-u>k for u,v in zip(W,W[1:]))
    m=[sum(F(fall(w,j),fall(N,j)) for w in W)/len(W) for j in range(k+1)]
    support=[F(i,200) for i in labels]
    positive_weights(support,m)
    q=[F(1)]
    for node in t:
        for _ in range(1 if node==0 else 2):
            q=[a-node*b for a,b in zip([F(0)]+q,q+[F(0)])]
    witness=sum(a*b for a,b in zip(q,m))
    if len(q)!=k+1 or witness!=expected or witness>=0:
        raise ArithmeticError("upper moment witness failed")
    print(f"N={N}, k={k}: positive moment measure on {len(support)} "
          f"nodes through degree {k-1}; degree-{k} witness = {witness}.")

if __name__=='__main__':
    example(6,[16,56,87,131,158,165],F(-53889131,6317705180160))
    example(7,[1,2,56,73,131,144,200],F(-53889131,16847213813760))
