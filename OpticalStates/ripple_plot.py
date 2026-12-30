"""42W. Repeating spectra in Euclidean and reconstructed frequency."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,orange,gray,green

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.85,4.85))
fig.subplots_adjust(left=.075,right=.976,bottom=.17,top=.754,wspace=.295)
fig.text(.046,.91,"A nearly flat boundary spectrum can hide very different modes",fontsize=16,color=ink,weight="bold")
R=[r for r in read("ripple-data") if r["scale"]=="2"]
x=np.array([float(r["position"]) for r in R])
for name,label,col in [("aligned","One rate per octave",orange),("uniform","Uniform mixture",gray)]:
    p=1.e6*(np.array([float(r[name]) for r in R])-1)
    ax.plot(np.r_[x,1],np.r_[p,p[0]],lw=2.5,label=label,color=col)
ax.set_xlim(0,1)
ax.set_ylim(-4.45,3.2)
ax.set_xticks([0,.25,.5,.75,1],["1","1.19",r"$\sqrt{2}$","1.68","2"])
ax.set_xlabel("Relative auxiliary frequency")
ax.set_ylabel("Deviation from mean in parts per million")
ax.legend(loc="lower center",fontsize=9.3,frameon=False,ncol=2,columnspacing=.9,handlelength=1.6)
ax.set_title("Boundary weight after dividing by frequency",fontsize=11.5,pad=13)
x=np.linspace(0,1,16,endpoint=False)
ay.bar(x+1/32,np.full(16,1/16),width=.05,color=gray,label="Uniform mixture")
ay.bar([1/32],[1],width=.044,color=orange,label="One rate per octave")
ay.set_xlim(0,1)
ay.set_ylim(0,1.085)
ay.set_xlabel("Relative reconstructed frequency")
ay.set_xticks([0,.25,.5,.75,1],["1","1.19",r"$\sqrt{2}$","1.68","2"])
ay.set_ylabel("Share of log-scale weight per bin")
ay.set_title("One octave of the underlying rate measure",fontsize=11.5,pad=13)
h,l=ay.get_legend_handles_labels()
ay.legend(h[::-1],l[::-1],loc="upper right",frameon=False,fontsize=10)
fig.savefig(ROOT/"ripple.png",dpi=180)
