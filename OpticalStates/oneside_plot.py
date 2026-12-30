"""44R. Relative angle and the unknown cost at intermediate noise."""
import matplotlib.pyplot as plt
from common import read,style,blue,green,gray,orange,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.5))
data=read("oneside-data")
d=[int(x["deg"]) for x in data]
a.plot(d,[float(x["quantum"]) for x in data],lw=2.3,color=blue,label="Singlet")
a.plot(d,[float(x["uniform"]) for x in data],lw=2,color=orange,label="Uniform hidden arrow")
a.scatter(d[::12],[float(x["biased"]) for x in data[::12]],s=24,color=green,label="Biased hidden arrow",zorder=4)
a.set(xlabel="Separation (degrees)",ylabel="Mean product of the two signs",xticks=range(0,181,30))
a.legend(frameon=False,fontsize=9,loc="upper left")
a.set_title("Two ways to obtain the same curve",fontsize=12,weight="bold",loc="left")
rows=read("oneside-cost")
g=[float(x["visibility"]) for x in rows]
lo=[float(x["floor"]) for x in rows]
hi=[float(x["using_local_theorem"]) for x in rows]
b.fill_between(g,lo,hi,color=blue,alpha=.10)
b.plot(g,hi,color=green,label="Mixture using a local model",lw=2)
b.plot(g,lo,color=blue,label="From the information bound",lw=2)
b.scatter([1],[hi[-1]],s=32,zorder=4,color=orange)
b.text(.985,.283,"0.27865…",ha="right",fontsize=10,color=orange)
b.set(xlabel="Visibility",ylabel="One-sided information (bits)",xlim=(.55,1.02),ylim=(-.01,.315))
b.text(.9,.065,"Gap",ha="center",color=gray)
b.legend(frameon=False,fontsize=9,loc="upper left")
b.set_title("The bounds meet at perfect contrast",fontsize=12,weight="bold",loc="left")
for ax in (a,b):
    ax.grid(alpha=.15)
fig.tight_layout(pad=1.4,w_pad=2.4)
fig.savefig(ROOT/"oneside.png",dpi=180)
