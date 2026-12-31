import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green

style(plt)
rows=read("flatports-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.25),layout="constrained")
x=np.linspace(0,1,201)
a.plot(x,np.full(len(x),.25),color=blue,lw=3,label="Each calibrated port")
a.plot(x,(1-np.sin(4*np.pi*x))/2,color=orange,lw=2,label="Unused port")
a.set(xlabel="Fraction of a full turn",ylabel="Power fraction",title="Two balanced bases miss a reversed pair")
a.legend(frameon=False,fontsize=9,loc="upper right")
r=[v for v in rows if v["case"]=="near_hadamard" and float(v["parameter"])>0]
for name,label,col in [("held","Unused port",orange),("largest","Strongest calibrated variation",blue)]:
    b.loglog([float(v["parameter"]) for v in r],[float(v[name]) for v in r],"o-",c=col,ms=4,label=label)
b.set(title="A small mixer change reveals little",xlabel="Mixer perturbation parameter",ylabel="Amplitude of the power variation")
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"flatports.png",dpi=180)
