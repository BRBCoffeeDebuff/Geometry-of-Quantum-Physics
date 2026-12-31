"""52R. Relative order as a projection."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,blue,green,orange,style
import numpy as np
from scipy.special import eval_jacobi

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),layout="constrained")
t=np.linspace(0,1,501)
for j,c in [(1,green),(2,orange),(3,blue)]:
    a.plot(t,2*t*t*eval_jacobi(j-1,0,2,2*t-1),label=f"Spin {j}",color=c)
a.axhline(0,color="gray",lw=.8)
a.set(xlabel="Transmission",ylabel="Weighted interference score",title="Signed areas cancel for other spins")
a.legend(frameon=False)
N=np.array([2,4,6,8,10,12,34])
rows=read("spinread-data")
for name,shift,color,label in [("weighted",-.19,green,"Weighted splitter"),("flat",.19,orange,"Uniform splitter")]:
    chosen=[r for r in rows if int(r["N"]) in N and r["mode"]==name]
    b.bar(np.arange(len(N))+shift,[50*(float(r["low"])+float(r["high"])) for r in chosen],
          width=.38,color=color,label=label)
b.axhline(0,color="gray",lw=.8)
b.set_xticks(range(len(N)),N//2)
b.set(xlabel="Spin at fixed relative order",ylabel="Bright rate minus 50% (points)",title="Only spin one survives the weighted test")
b.legend(frameon=False)
fig.savefig(ROOT/"spinread.png",dpi=180)
