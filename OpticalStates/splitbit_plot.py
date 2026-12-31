import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green
style(plt)
D=read("splitbit-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.45,4.2),layout="constrained")
q=[v for v in D if v["case"]=="pair" and v["eta"]=="1" and int(v["index"])<=10]
for k,c,l in [("number_sign",blue,"Sign of number difference"),("score",green,"Difference of two clicks")]:
    a.plot([int(v["index"]) for v in q],[float(v[k]) for v in q],"o-",c=c,label=l)
a.set(xlabel="Lower occupation of the transmitted pair",ylabel="Mean score over all launches",title="A single photon shared with a bypass")
a.legend(frameon=False,fontsize=9)
x=np.linspace(0,1,301)
for n,c,l in [(0,blue,"Intended pair 0 and 1"),(1,orange,"Wrong pair 1 and 2"),(2,green,"Wrong pair 2 and 3")]:
    b.plot(x,x*np.sqrt(n+1)*(1-x/2)**n,c=c,label=l,lw=2)
b.axvline(2-np.sqrt(2),c="gray",ls="--",lw=1)
b.text(.605,.12,"58.58%",color=orange)
b.set(title="Efficiency changes the winner",xlabel="Common detection efficiency",ylabel="Mean difference of clicks")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"splitbit.png",dpi=180)
