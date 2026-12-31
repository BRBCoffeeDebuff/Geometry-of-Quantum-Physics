"""42U. Lossless phase changes, fixed variance and a changing distribution."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray
from onefilter import gate

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.9,4.8))
fig.subplots_adjust(left=.072,right=.973,bottom=.17,top=.77,wspace=.30)
fig.text(.048,.91,"A lossless filter keeps the power. Does it keep the statistics?",fontsize=16.5,color=ink,weight="bold")
t=np.linspace(0,9,550)
ax.axhline(0,lw=1,color=gray)
for c,label,col in [(0,"Bypass",blue),(1,"Filtered",orange)]:
    ax.plot(t,gate(t,c)[0],color=col,label=label,lw=2.5)
ax.set_xlim(0,9)
ax.set_xlabel("Time in units of the pulse width")
ax.set_ylabel("Weight given to this instant")
ax.set_title("Two tests with equal vacuum variance",fontsize=12,pad=12)
ax.legend(frameon=False,loc="upper right",fontsize=10)
for a,col,label in [("0",gray,"Gaussian"),("1",green,"Jump 1"),("3",blue,"Jump 3"),("5",orange,"Jump 5")]:
    r=[d for d in read("onefilter-score") if d["jump"]==a]
    ay.semilogx([float(d["rate"]) for d in r],[1000*float(d["contrast"]) for d in r],
                base=2,color=col,lw=2.2,marker="o",ms=5,label=label)
ay.set_xticks([.25,.5,1,2,4],["0.25","0.5","1","2","4"])
ay.set_ylim(-34,1.9)
ay.set_xlabel("Filter rate × pulse width")
ay.set_ylabel("Change in mean cosine × 1,000")
ay.set_title("Paired drive plus a vacuum input",fontsize=12,pad=12)
ay.legend(frameon=False,loc="lower center",ncol=4,fontsize=8.5,handlelength=1.5,columnspacing=.95)
fig.savefig(ROOT/"onefilter.png",dpi=180)
