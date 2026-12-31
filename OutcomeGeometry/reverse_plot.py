"""Show two-photon interference and the first missing three-way contrast."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,ink,gray

style(plt)
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.9,4.8),gridspec_kw={"width_ratios":[.83,1.21]})
fig.subplots_adjust(left=.075,right=.98,bottom=.19,top=.77,wspace=.28)
fig.suptitle("Once both inputs are occupied, joint readings matter",
             x=.03,y=.96,ha="left",fontsize=17,weight="bold")
p = np.linspace(0,1,201)
ax.plot(p,100*(2*p-1)**2,lw=2.7,color=blue,label="Identical bosons")
ax.plot(p,100*(p*p+(1-p)**2),lw=2.7,color=orange,label="Independent tokens")
ax.set(xlabel="Single-input transmission",ylabel="One in each output (%)",
       ylim=(-3,104),xlim=(0,1))
ax.legend(frameon=False,loc="upper center",bbox_to_anchor=(.5,.98),fontsize=9)
ax.set_title("A    One unit from each side",loc="left",weight="bold",pad=14)
labels = ["210","021","102","120","201","012"]
r = {t["outputs"]:t for t in read("reverse-joint3") if t["inputs"]=="210"}
y = np.arange(6)
for key,c,lab,shift in [("boson",blue,"Boson",-.19),("changed",orange,"Altered",.19)]:
    bx.bar(y+shift,[float(r[k][key])*100 for k in labels],width=.35,color=c,label=lab)
bx.axvline(2.5,color=gray,ls=":",lw=1)
bx.set(xlabel="Ordered energy readings at the three outputs",ylabel="Probability (%)",
       ylim=(0,24.5),xticks=y,xticklabels=labels)
bx.text(1,21.65,"+2.47 points each",ha="center",color=orange,fontsize=10)
bx.text(4,21.65,"−2.47 points each",ha="center",color=orange,fontsize=10)
bx.legend(frameon=False,loc="upper left",bbox_to_anchor=(0,.81),fontsize=9)
bx.set_title("B    Three outputs, input (2, 1, 0)",loc="left",weight="bold",pad=14)
fig.text(.03,.035,"B shows the six changed probabilities. The other four and every single-port histogram agree exactly.",color=gray,fontsize=10)
fig.savefig(ROOT/"reverse.png",dpi=180)
