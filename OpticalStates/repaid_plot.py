import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,orange,green,gray,ROOT,read

style(plt)
q=[x for x in read("repaid-data") if x["d"]=="2"]
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.25),layout="constrained")
p=next(t for t in q if t["L"]=="8")
a.bar([-.17,.83,1.83],[float(p[i]) for i in ["vacuum","one","bright"]],.34,label="Field counter",color=blue)
a.bar([.17,1.17,2.17],[0,1,0],.34,label="Final receipt",color=green)
a.set(xticks=[0,1,2],xticklabels=["0","1","8"],xlabel="Energy steps",ylabel="Probability",ylim=(0,1.29),title="Two different readouts")
a.legend(loc="upper center",frameon=False,ncol=2,fontsize=10)
x=[int(t["L"]) for t in q]
b.plot(x,[float(t["twice"]) for t in q],"o-",label="After two intact uses",color=green)
b.plot(x,[float(t["phase_averaged"]) for t in q],"o-",label="One use with field dephased",color=orange)
b.set(xscale="log",xticks=x,xticklabels=x,ylim=(.25,1.1),xlabel="Shared levels",ylabel="Joint target overlap",title="Message and resource together")
b.legend(frameon=False,loc="center",fontsize=10)
fig.savefig(ROOT/"repaid.png",dpi=180)
