"""38Z. Momentum selection and cost of preparing a narrow input."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,green,blue,orange,gray,ink,ROOT

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.9,5.05))
fig.subplots_adjust(top=.728,bottom=.223,wspace=.22,left=.073,right=.978)
fig.text(.037,.91,"A fixed step can become harder to see",weight="bold",fontsize=19)
fig.text(.037,.835,"One incident excitation, same pulse area. A weaker exchange runs longer and selects a narrower range of starting momenta.",color=gray)
scan=read("unwrapped-scan")
for g,col in [(1/8,blue),(1/32,green),(1/128,orange)]:
    r=[v for v in scan if float(v["g"])==g]
    ax.plot([float(v["q"]) for v in r],[float(v["hit"]) for v in r],
            lw=2.2,color=col,label=f"1/{int(1/g)}")
ax.set(xlabel="Initial momentum offset",ylabel="Probability of one forward step",xlim=(-.25,.25),
       ylim=(-.02,1.027),xticks=[-.25,-.125,0,.125,.25])
ax.set_title("Selectivity at three strengths",pad=13,fontsize=12,color=ink,weight="bold")
ax.legend(frameon=False,fontsize=9)
data=read('unwrapped-data')
for label,col in [('uniform',blue),('scaled',green),('narrow',orange)]:
    r=[v for v in data if v['density']==label]
    den=[round(1/float(v['g'])) for v in r]
    prob=[float(v['probability']) for v in r]
    bx.plot(range(len(den)),prob,color=col,marker='o',ms=5,lw=1.8)
bx.set(xticks=range(len(den)),xticklabels=[str(n) for n in den],ylim=(-.02,1.04),
       xlabel="Inverse strength, proportional to duration")
bx.text(1.2,.708,"Width proportional to strength",color=green,fontsize=10)
bx.text(1.2,.82,"Width shrinks faster",color=orange,fontsize=10)
bx.text(1.6,.28,"Fixed uniform spread",color=blue,fontsize=10)
bx.set_title("Change the preparation",pad=13,fontsize=12,color=ink,weight="bold")
fig.text(.038,.046,"Calculated probabilities. Narrowing the initial momentum spreads the wave along the unwrapped phase coordinate.",fontsize=10,color=gray)
fig.savefig(ROOT/"unwrapped.png",dpi=180)
