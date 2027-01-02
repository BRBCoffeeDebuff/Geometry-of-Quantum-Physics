import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
data=read("copyblank-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.45),layout="constrained")
rows=[r for r in data if r["d"]=="2" and r["threshold"]=="2"]
x=[r for r in rows if r["case"]=="curve"]
g=np.array([[float(r[key]) for key in ("left","value","right")] for r in x])
a.plot(g[:,0],g[:,1],label="Best pulse response",lw=2.3,color=blue)
a.plot(g[:,0],g[:,2],label="Quadratic upper bound",lw=2.,color=orange)
c=rows[0]
for k in ["left","right"]:
    r=float(c[k])
    a.scatter(r,np.interp(r,g[:,0],g[:,1]),s=60,color=green,zorder=5)
a.set(title="Two amplitudes reach the bound",xlabel="Amplitude in blank noise units",
      ylabel="Probability of two or more",xlim=(0,4.7),ylim=(0,1.04))
a.legend(frameon=False,loc="upper left")
x=[r for r in rows if r["case"] in ("independent","common","hidden_independent") and r["trials"]=="200000"]
b.axvline(0,color=gray,lw=1)
b.barh([2,1,0],[float(r["value"]) for r in x],color=[blue,orange,green],height=.42,
       xerr=[2*float(r["se"]) for r in x],capsize=3)
b.set(yticks=[2,1,0],yticklabels=["Independent","Hidden axis","Shared signal"],
      xlabel="Excess mean square in the difference port",title="A dark port tests independence and coverage",xlim=(-.05,.94))
fig.savefig(ROOT/"copyblank.png",dpi=180)
