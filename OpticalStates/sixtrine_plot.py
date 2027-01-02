import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
data=read("sixtrine-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
v=[r for r in data if r["case"]=="density"]
t=np.degrees([float(r["v"]) for r in v])
z=[]
for c,key,i in [(orange,"value",1),(green,"reference",2),(blue,"extra",3)]:
    f=np.array([float(r[key]) for r in v])
    z.append(f)
    a.plot(t,np.minimum(0,f),c=c,lw=2,label=f"Label {i}")
a.fill_between(t,0,np.max(z,axis=0),color=gray,alpha=.22,label="Best available")
a.set(xlim=(0,360),xticks=range(0,361,60),xlabel="Angle of the stored direction (degrees)",
      ylabel="Score per radian",title="Two labels tie for the best score")
a.plot(t,np.max(z,axis=0),color=gray,lw=2)
for j in range(6):
    txt=", ".join(str(i+1) for i,f in enumerate(z) if f[30+60*j]>0)
    a.text(30+60*j,.018,txt,ha="center",fontsize=9)
a.set_ylim(-.19,.085)
a.legend(frameon=False,ncol=4,fontsize=8.5,loc="lower center")
v=[r for r in data if r["case"]=="curve"]
b.plot([float(r["v"]) for r in v],[float(r["value"]) for r in v],lw=2.5,color=blue,label="Three-output analyzer")
b.axhline(.25,color=orange,lw=2,ls="--",label="Any reader of the sphere")
b.axhline(float(v[0]["extra"]),color=green,ls=":",lw=2,label="Rejection line with allowances")
b.axvline(np.sqrt(3)/2,color=gray,lw=1,ls=":")
b.set(xlim=(.72,1.),ylim=(.2,.306),xlabel="Visibility",ylabel="Mean score per launch",title="Six input choices suffice")
b.legend(frameon=False,loc="upper left",fontsize=9)
fig.savefig(ROOT/"sixtrine.png",dpi=180)
