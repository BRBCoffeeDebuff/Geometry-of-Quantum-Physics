"""30I. Number of clock energies and the two kinds of recorded outcome."""
from common import ROOT,read,style,ink,blue,green,orange,gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.65))
g=read("comb-limits")
t=read("comb-control")
def series(beta,key):
    d=[z for z in g if float(z["beta"])==beta and int(z["n"])<=4096]
    return np.array([int(z["n"]) for z in d]),np.array([float(z[key]) for z in d])
for beta,col in ((0,gray),(16,green),(128,blue),(256,orange)):
    x,y=series(beta,"score")
    a.plot(x,y,"o-",ms=4.5,color=col,label=r"$\beta = "+str(beta)+"$")
a.axhline(float(g[0]["continuous"]),lw=1,ls=":",color=ink)
a.axhline(0,color=gray,lw=.7)
a.set(xscale="log",xticks=[2,8,32,128,512,2048],xticklabels=["2","8","32","128","512","2,048"],
      ylim=(-.014,.12),ylabel="Correct minus wrong per launch",xlabel="Initially occupied clock energies")
a.set_title("Finer spacing restores the time signal",loc="left",fontweight="bold",pad=13)
a.legend(ncol=2,frameon=False,loc="lower right",bbox_to_anchor=(1,.14),fontsize=10)
modes=["pair","fixed","dephase"]
for idx,(key,col,title) in enumerate([("correct",blue,"Correct"),("wrong",orange,"Wrong")]):
    y=[float(next(z[key] for z in t if int(z["n"])==1024 and z["control"]==m))*100 for m in modes]
    bars=b.bar(np.arange(3)+.18*(2*idx-1),y,width=.36,color=col,label=title)
    b.bar_label(bars,labels=[("%.2f" if v>.01 else "%.4f")%v for v in y],padding=3,fontsize=9)
b.set(xticks=[0,1,2],xticklabels=["Matched to\neach total","One fixed\npairing","Incoherent\nclock"],
      ylim=(0,16.8),ylabel="Reports per 100 launches")
b.set_title(r"1,024 levels at $\beta=256$",loc="left",fontweight="bold",pad=13)
b.legend(frameon=False,ncol=2,loc="upper center")
fig.subplots_adjust(left=.075,right=.985,wspace=.25,top=.865,bottom=.18)
fig.savefig(ROOT/"comb.png",dpi=180)
