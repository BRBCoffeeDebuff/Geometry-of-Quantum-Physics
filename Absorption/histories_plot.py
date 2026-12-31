"""A single reserve coordinate and a bound on the entropy of the observed sequence."""
import matplotlib.pyplot as plt
import numpy as np
from histories import theory
from common import ROOT,style,blue,green,orange,ink,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.4,4.9))
fig.subplots_adjust(left=.095,right=.97,top=.72,bottom=.17,wspace=.30)
for i in range(8):
    for j in ([.5] if not i%2 else [0,1]):
        for k in [j-.5,j+.5]:
            if 0<=k<=1:
                a.plot([i,i+1],[j,k],color=gray,lw=1.4,alpha=.5)
a.plot([0,1,2,3],[1,.5,0,-.5],color=orange,ls="--",lw=2)
a.scatter([3],[-.5],c=orange,marker="x",s=68,lw=2.4)
a.text(3.32,-.5,"Three wins at A",va="center",c=orange)
a.axhspan(-.75,-.001,color=orange,alpha=.055)
a.plot(range(9),[.5,0,.5,1,.5,1,.5,0,.5],color=blue,lw=2.8,marker="o")
a.set(xlim=(-.15,8.15),ylim=(-.68,1.17),xlabel="Launch number",ylabel="Reserve at A",yticks=[-.5,0,.5,1])
a.set_title("Each step moves half a unit",loc="left",pad=12,fontsize=12)
for m,c in [(1,gray),(2,blue),(4,green)]:
    rows=[theory(m,w) for w in np.linspace(0,1,120)]
    x=[r["flow"] for r in rows]
    y=[r["bits_per_gate"] for r in rows]
    b.plot(x+[.25],y+[1],lw=2.5,color=c,label=("%g"%(m/2))+" stored per site")
    b.scatter([x[0],x[-1]],[y[0],1],color=c,s=45,zorder=5,ec="white")
b.set(xlim=(-.009,.26),ylim=(-.05,1.07),xlabel="Gross traffic budget per launch",ylabel="Bits per launch")
b.set_title("Most possible randomness",loc="left",pad=12,fontsize=12)
b.legend(frameon=False,loc="lower right",fontsize=10)
fig.text(.05,.91,"Minimizing movement restricts the sequence of wins",weight="bold",size=17)
fig.text(.05,.83,"Left, a store of size one. Right, the maximum long-run entropy of the visible record.",c=gray)
fig.savefig(ROOT/"histories.png",dpi=180)
