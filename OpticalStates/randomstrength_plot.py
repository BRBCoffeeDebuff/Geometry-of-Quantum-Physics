"""46W. Mean-energy slack and the cost of a cut on delay strengths."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.85,4.7))
x=np.linspace(0,3,301)
s=.01
for c,col,lab in [(1.,blue,"One active coordinate"),(1/np.sqrt(2),green,"Two equal coordinates")]:
    gap=s*(x-1)+np.expm1(-s*(x-1)*c)/c
    a.plot(x,gap*1.e6,c=col,lw=2.5,label=lab)
a.scatter(1.,0,c=blue,s=35,zorder=5)
a.set(xlabel="Total energy in target units",ylabel="Gap in millionths of one radian",
      xlim=(0,3),ylim=(-9,216))
a.legend(frameon=False,loc="upper left",fontsize=9.5)
a.set_title("Only one total uses the full allowance",loc="left",weight="bold",fontsize=11.7)
a.text(.22,89,"Shown with all energy\nat the intended receiver",fontsize=10,color=gray)
r=[row for row in read("randomstrength-cuts") if float(row['scale'])==s]
b.semilogx([float(i['cut']) for i in r],[float(i['miss'])*1.e6 for i in r],marker="o",lw=2.3,color=orange)
b.axhline(200,ls=":",color=gray)
b.axhline(float(r[0]['miss'])*1.e6+float(r[0]['remainder'])*1.e6,ls='--',color=blue)
b.text(1.1,204,"Assumed probability bias",color=gray,fontsize=10)
b.text(1.1,152,"Without a cutoff",color=blue,fontsize=10)
b.annotate("Proposed cutoff",(10,130.435),(15,108),arrowprops=dict(arrowstyle="->",color=gray))
b.set(xlabel="Largest absolute angle at target energy (radians)",ylabel="Failures per million launches",
      xlim=(.85,340),ylim=(85,224))
b.set_title("The 49-path fault stays below the bias",loc="left",weight="bold",fontsize=11.7)
fig.tight_layout(pad=1.3,w_pad=2.4)
fig.savefig(ROOT/"randomstrength.png",dpi=180)
