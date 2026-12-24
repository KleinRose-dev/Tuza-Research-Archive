from pathlib import Path
HERE = Path(__file__).resolve().parent
import json,gzip
from itertools import combinations as choose,product
from collections import Counter
if not __debug__:raise RuntimeError('enable assertions')
def pairs(a):return set(choose(sorted(a),2))
def edges(a):return set(map(tuple,a))
def tri(a):
 assert len(a)==len(set(a))==3
 return pairs(a)
def witness(E,W):
 U=set()
 for a in W:
  T=tri(a)
  assert T<=E and not T&U
  U.update(T)
 return U
def cover(E,C,b):
 assert len(C)<=b and edges(C)<=E
 H=E-edges(C)
 for u,v in H:
  assert not any((u,w) in H and (v,w) in H for w in range(v+1,1+max(map(max,E))))
def tree():
 D={}
 counts=Counter()
 for line in gzip.open(HERE / "augmentation_tree.jsonl.gz"):
  i,L,W,*args=json.loads(line)
  E=edges(L)
  n=max(map(max,E))+1
  assert i not in D and E<=pairs(range(n))
  U=witness(E,W)
  counts[len(args)]+=1
  if not args:assert len(W)==5
  elif len(args)==1:
   a=args[0]
   assert tri(a)<=E and sum(all(tuple(sorted([x,y])) in E for y in a) for x in range(n))>=7
  else:
   e,C,R=args
   H=edges(C)
   if e:
    assert tuple(e) in E and sum(tuple(e) in pairs(a) and pairs(a)<=E for a in choose(range(n),3))==1
   else:cover(E,C,7)
   B={tuple(a):z for a,z in R}
   assert len(B)==len(R)
   for a in choose(range(n+1),3):
    T=pairs(a)
    if T<=E or not T&E:continue
    if e and tuple(e) not in T:continue
    if len(W)==4 and (not T&U or (not e and T&H)):continue
    j,p=B.pop(a)
    assert sorted(p)==list(range(max(n,max(a)+1)))
    assert {tuple(sorted([p[x],p[y]])) for x,y in E|T}==D[j]
   assert not B
  D[i]=E
 assert D[0]==pairs(range(4))
 print('tree',len(D),counts)
if __name__=='__main__':tree()
def core():
 f=iter(gzip.open(HERE / "augmentation_core.jsonl.gz"))
 cnt=Counter()
 for A in [[(0,1,2),(0,3,4),(1,5,6)],[(0,1,2),(0,3,4),(0,5,6)],[(0,1,3),(0,2,4),(1,2,5)]]:
  P=list(map(pairs,A))
  V=sorted(set().union(*A))
  n=len(V)
  base=set.union(*P)
  free=sorted(pairs(V)-base)
  for m in range(2**len(free)):
   E=base|{e for j,e in enumerate(free) if m&(1<<(len(free)-1-j))}
   if any(pairs(a)<=E for a in choose(V,4)):continue
   t=[pairs(a) for a in choose(V,3) if pairs(a)<=E]
   if not all(a&base for a in t):continue
   choices=[set.intersection(*(a for a in t if a&base<=p)) for p in P]
   expected=set(product(*choices))
   for _ in range(len(expected)):
    N,L,B,R=json.loads(next(f))
    assert n==N and E==edges(L)
    expected.remove(tuple(map(tuple,B)))
    types={}
    for h in range(1,1<<n):
     S=[x for x in V if h>>x&1]
     J=pairs(S)&E
     if not J or J-edges(B) or set().union(*J)!=set(S) or any(a<=J for a in t):continue
     types[sum(1<<i for i,b in enumerate(B) if tuple(b) in J)]=S
    r=len(types)
    pos=0
    for prefix,mode,w in R:
     assert len(prefix)<=r and set(prefix)<={0,1,2}
     assert pos==sum(v*3**(r-1-j) for j,v in enumerate(prefix))
     pos+=3**(r-len(prefix))
     G=E.copy()
     for j,b in enumerate(sorted(types)):
      for l in range(prefix[j] if j<len(prefix) else (2 if mode=='c' else 0)):
       G.update((v,n+2*j+l) for v in types[b])
     if mode=='c':cover(G,w,4)
     else:
      assert mode=='p' and len(w)==4
      witness(G,w)
     cnt[mode]+=1
    assert pos==3**r
    cnt['rows']+=1
 assert next(f,None)==None
 print('core',cnt)
if __name__=='__main__':core()
