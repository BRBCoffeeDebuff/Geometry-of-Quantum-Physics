"""50K. Every disk cross section has an ordinary channel."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray
style(plt)
r=read("trineface-axes")
C=np.array([float(v["C"]) for v in r])
d=np.array([float(v["radius"]) for v in r])
fig,a=plt.subplots(figsize=(8.3,4.1),layout="constrained")
a.fill_between(C,-d,d,color=blue,alpha=.14)
a.plot(C,d,c=blue);a.plot(C,-d,c=blue)
a.plot([2/7]*2,[-4/7,4/7],c=blue)
a.plot([.5,.5],[-.25,.25],c=orange,lw=3)
a.scatter([.5],[0],c=orange,zorder=4)
a.annotate("Original device",(.5,0),(.548,.32),arrowprops=dict(arrowstyle="->",color=gray),fontsize=10)
a.text(.32,0,"Geometric and\nquantum tables\nagree here",va="center",fontsize=10)
a.set(xticks=[2/7,.4,.5,.6,2/3],xticklabels=["2/7","0.4","1/2","0.6","2/3"],
      xlabel="Mean pair score",ylabel="Horizontal pair score minus mean")
a.set_title("At equality, the same range of directional preferences",fontsize=12,weight="bold")
fig.savefig(ROOT/"trineface.png",dpi=180)
