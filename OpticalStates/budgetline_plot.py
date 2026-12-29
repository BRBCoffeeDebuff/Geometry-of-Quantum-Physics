"""40A. A measured comparison at a fixed blank budget."""
from common import read,style,blue,orange,green,ROOT,gray
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.0,5.43))
fig.subplots_adjust(top=.731,bottom=.238,left=.07,right=.96,wspace=.31)
fig.text(.034,.912,"How often can a signal leave the line empty?",fontsize=19,weight="bold")
fig.text(.034,.836,"Use the same photon and time window. Count success only when the meter signals and the entire outgoing field is in vacuum.",color=gray)
z=read("budgetline-curve")
def c(key):
    return np.array([float(v[key]) for v in z])
t=read("budgetline-same")[0]
u=read("budgetline-bound")[0]
v=100*np.array([c("carrier")[4],float(t["new"]),c("smooth")[4],np.ceil(float(u["upper"])*10000)/10000])
a.bar([0,1,2,3],v,color=[orange,green,blue,gray],width=.69)
a.set(xticks=range(4),xticklabels=["Earlier\ncarrier","Matched\ncost","Smooth\nfilter","Proved\nceiling"],
    ylabel="Joint successes per 100 photon trials",ylim=(0,25))
for i,y in enumerate(v):
    a.text(i,y+.6,f"{y:.2f}",ha="center",weight="bold")
a.set_title("At one false signal per 10,000 blanks",weight="bold",pad=11,fontsize=12)
x=-np.log10(c("d"))
b.plot(x,100*c("smooth")/c("upper"),color=blue,lw=2.5)
b.plot(x,100*c("carrier")/c("upper"),color=orange,lw=2.5)
b.text(11,86,"Smooth filter",color=blue,weight="bold")
b.text(11,27,"Earlier carrier",color=orange,weight="bold")
b.set(xlim=(2,32),xticks=[2,4,8,16,24,32],xlabel="Blank budget   10⁻ⁿ     (horizontal axis shows n)",
      ylabel="Share of numerical upper bound  (%)",ylim=(0,105))
b.set_title("Tighten the blank budget",weight="bold",pad=11,fontsize=12)
fig.text(.034,.05,"Matched cost equates a physical frequency measure for the two sampling waves. Building and resetting the meter may cost more.",color=gray,fontsize=9.6)
fig.savefig(ROOT/"budgetline.png",dpi=180)
