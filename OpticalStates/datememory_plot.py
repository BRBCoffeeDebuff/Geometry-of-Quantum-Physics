import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("datememory-data") if .6<float(r["q"])<.7 and r["kind"]=="exp"]
v=lambda key:np.array([float(r[key]) for r in D])
fig,(a,b)=plt.subplots(1,2,figsize=(9.35,3.8),layout="constrained")
N=10
for i in range(1,N+1):
    a.scatter(np.arange(i,N+1),[i]*(N-i+1),color=blue,s=19)
a.scatter(np.arange(1,N+1),np.zeros(N),color=orange,s=19)
a.set_xlabel("Tick")
a.set_ylabel("Date displayed")
a.set_yticks([0,2,4,6,8,10],["Blank","2","4","6","8","10"])
a.set_xticks([1,2,4,6,8,10])
a.set_title("Ten dates require 65 dimensions",fontsize=11)
b.plot(v("N"),v("size"),"o-",color=blue,label="Closed system",ms=4)
b.plot(v("N"),v("display"),"o-",color=orange,label="Visible labels",ms=4)
b.legend(frameon=False,fontsize=9)
b.set_xlabel("Possible report dates")
b.set_ylabel("Dimensions or labels")
b.set_title("The hidden state keeps changing",fontsize=11)
b.grid(alpha=.15)
fig.suptitle("Each blue dot needs a different internal state",fontsize=13)
fig.savefig(ROOT/"datememory.png",dpi=155)
