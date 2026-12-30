import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,orange,gray,green,ROOT,read

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.4),layout="constrained")
r=read("paritymark-data")
a.plot([float(q["distance"]) for q in r],[float(q["bias"]) for q in r],lw=2.5,color=blue,label="Best quantum bias")
a.fill_between([0,1],[.70710678,1],color=blue,alpha=.09)
a.axhline(.965925826,color=orange,ls="--",label="Hidden turn prediction")
a.vlines(.88366,.66,.965925826,color=orange,ls=":")
a.scatter([.88366],[.965925826],color=orange,zorder=3)
a.set(xlim=(0,1),ylim=(.66,1.05),xlabel="Trace distance between the two mixtures",ylabel="Mean signed agreement",title="How much history has to survive?")
a.legend(frameon=False,loc="upper left",fontsize=9,ncol=2)
data=read("paritymark-eight")
x=list(range(4))
b.bar([i-.19 for i in x],[float(data[2*i+1]["wave"]) for i in x],width=.38,color=blue,label="Ordinary rotation")
b.bar([i+.19 for i in x],[float(data[2*i+1]["marked"]) for i in x],width=.38,color=orange,label="With a stored mark")
b.axhline(0,lw=.7,color=gray)
b.set(title="The reader asks for the second sign",xticks=x,xticklabels=["++","−−","+−","−+"],xlabel="Two signs encoded at the cut",ylabel="Mean signed output",ylim=(-1.12,1.32))
b.legend(frameon=False,loc="upper center",fontsize=9,ncol=2)
fig.savefig(ROOT/"paritymark.png",dpi=180)
