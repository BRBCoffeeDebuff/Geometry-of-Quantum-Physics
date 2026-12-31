"""39N. Read two signed numbers, replay two stored waveforms."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.3,5.55),gridspec_kw={"width_ratios":[1.28,1]})
fig.subplots_adjust(top=.727,bottom=.224,left=.064,right=.964,wspace=.29)
fig.text(.034,.902,"An ending can remember more than it needs",fontsize=19,weight="bold")
fig.text(.034,.83,"The exact optimum distinguishes every allowed past. A controller storing two signed numbers can get very close to that optimum.",color=gray)
p=read("encode-pulse")
age=np.array([float(r["start"]) for r in p])+.5/512
for key,c,lab in [("f1",blue,"First reading"),("f2",green,"Second reading")]:
    ax.plot(-age,[float(r[key]) for r in p],color=c,lw=2,label=lab)
ax.axhline(0,color=gray,lw=.7,alpha=.7)
ax.set(xlim=(-1,0),xlabel="Time before the cut",ylabel="Weight applied to the past signal")
ax.set_title("Two weighted integrals",weight="bold",pad=12,fontsize=12)
ax.legend(frameon=False,loc="upper left",fontsize=10)
rows=[z for z in read("encode-grid") if float(z["lam"])==.125 and z["n"]=="512"]
k=[0,1,2,4]
bx.axhline(1.e-4,color=orange,lw=1.7,ls="--")
bx.plot(k,[float(r["lower"]) for r in rows],marker="o",color=blue,lw=2.3)
bx.scatter([1,2],[.00015,.000031],s=95,c=green,marker="_",linewidths=3,zorder=5)
bx.annotate("One fails",xy=(1,.00015),xytext=(1.5,.0014),fontsize=10,color=green,weight="bold",
            arrowprops=dict(arrowstyle="->",color=green))
bx.annotate("Two suffice",xy=(2,.000031),xytext=(2.64,5.5e-6),fontsize=10,color=green,weight="bold",
            arrowprops=dict(arrowstyle="->",color=green))
bx.text(3.15,1.5e-4,"Goal",color=orange,weight="bold",fontsize=10)
bx.set(yscale="log",xticks=k,xlim=(-.3,4.3),ylim=(1.e-8,.03),xlabel="Stored numbers",ylabel="Worst excess cost")
bx.set_title("Memory and accuracy",weight="bold",pad=12,fontsize=12)
fig.text(.036,.06,"Blue dots give the 512-cell calculation. Green marks give a proved lower limit for one reading and a proved upper limit for two.",color=gray,fontsize=10.1)
fig.savefig(ROOT/"encode.png",dpi=180)
