"""Two time scales for the single-quantum gate."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,4.9))
fig.subplots_adjust(left=.073,right=.97,top=.738,bottom=.185,wspace=.30)
fig.text(.073,.90,"How often can a single quantum arrive inside the gate?",weight="bold",fontsize=17)
fig.text(.073,.815,"One extra electron and no vacancies  •  all launches count, including silence and multiple quanta",color=gray)
r=read("arc-data")
x=np.array([float(v["width"]) for v in r])
for field,c,l in (("time",blue,"Best electron orbital"),("uniform",gray,"Certain single, uniform time")):
    y=np.array([float(v[field]) for v in r])
    a.plot(x,y,lw=2.5,c=c,label=l,ls="--" if field=="uniform" else "-")
a.scatter([.0625],[.17737626],s=46,color=orange,zorder=4)
a.annotate("17.74% of launches",(.0625,.17737626),xytext=(.028,.415),
           arrowprops=dict(arrowstyle="->",color=orange),color=orange,weight="bold")
a.set(xlim=(0,.25),ylim=(0,.54),xlabel="Gate width as a fraction of one period",ylabel="Exactly one and inside")
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
a.legend(frameon=False,loc="lower right",fontsize=10)
r=[v for v in read("arc-asymptotic") if int(v["cells"])==1024]
L=np.array([float(v["L"]) for v in r])
for field,target,c,l in [("third","limit",blue,"Positive frequencies"),("third_real","real_limit",orange,"Real part alone")]:
    b.semilogx(L,[float(v[field]) for v in r],"o-",lw=2,c=c,label=l,markersize=5)
    b.axhline(float(r[0][target]),ls="--",c=c,lw=1)
b.set(ylim=(-.05,1.01),xlabel="Logarithmic scale  L  (larger means narrower)",ylabel="L × (probability / width − L − 1.5)")
b.text(2.2,.918,"Predicted limit  0.85749",color=blue)
b.legend(frameon=False,loc="center right",fontsize=10)
fig.savefig(ROOT/"arc.png",dpi=180)
