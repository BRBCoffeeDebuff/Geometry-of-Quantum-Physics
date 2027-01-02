"""Independent reader of the actual integers in sortrays-data.csv. No floating point."""
import csv
from pathlib import Path
from math import isqrt
import numpy as np

with (Path(__file__).resolve().parents[1]/'sortrays-data.csv').open() as f:
    rows=list(csv.DictReader(f))
N=2048
assert len(rows)==N
A=np.array([[int(e[c]) for c in ('nx','ny','nz')] for e in rows],dtype=np.int64)
num=np.array([int(e['numerator']) for e in rows],dtype=np.int64)
assert all(int(e['denominator'])==1964000 for e in rows)
assert (num==1964000-num[::-1]).all() and num.min()==0 and np.all(np.diff(num)>=0)
# Every exact axis is the listed triple divided by its own norm.
A2=(A*A).sum(1)
assert A2.min()>=99998**2 and A2.max()<=100002**2
for i in range(1,N):
    assert np.min(np.sum((A[:i]-A[i])**2,axis=1))>=5004**2
# Cell centers of a different cube grid. All six faces enter by reflection.
# Floor the direction components at scale 10,000. The generated dot-product
# errors are <= 2/100000 + 2/10000, the fraction error <= .00011.
k=512
x,y=np.meshgrid(np.arange(-k+1,k,2,dtype=np.int64),np.arange(-k+1,k,2,dtype=np.int64))
r2=k*k+x*x+y*y
g=[]
for t in [x,y,np.full_like(x,k)]:
    a=t*t*10000**2//r2
    v=np.fromiter((isqrt(int(j)) for j in a.flat),dtype=np.int64).reshape(x.shape)
    assert np.all(v*v<=a) and np.all(a<(v+1)**2)
    g.append((v*np.sign(t)).ravel())
V=np.stack(g,axis=1).astype(np.int32)
# Sorted dot products scaled by 10^9. Cauchy bounds partial sums by
# 100002 * 10000 < 2^31. Other arithmetic below uses signed int64.
B=A.astype(np.int32)
required=num*1000-10**9
# Fraction error <= sqrt(2)/1024+.00011+.0004+.982*.0001 < .002.
# Thus every nonzero target needs a dot-product margin of .004.
minimum=10**10
idx=num>0
for face in range(3):
    for chunk in np.array_split(V,512):
        dots=chunk@B.T
        dots.sort(axis=1)
        lo=np.minimum(dots.min(axis=0),-dots.max(axis=0)[::-1]).astype(np.int64)
        minimum=min(minimum,int(np.min((lo-required)[idx])))
    V=np.roll(V,1,axis=1).copy()
assert minimum>=4000000,minimum
print("Validated",N,"axes on",6*k*k,"cells. Minimum nonzero margin in billionths of dot product",minimum)
