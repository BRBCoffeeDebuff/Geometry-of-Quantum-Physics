"""Show the denominator effect for the matched-vacancy test."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,blue,gray,green,orange,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.35))
fig.subplots_adjust(bottom=.20,top=.76,left=.155,right=.964,wspace=.34)
fig.text(.024,.91,"A free source can look perfect if trials go missing",fontsize=18,weight="bold")
data={s['source']:s for s in read('six-sources') if int(s['frames'])==4}
names=['target','incoherent','single_swap','three_rotations','uniform_pairs']
a.set_title("Matched on all launches",loc="left",pad=12,fontsize=13)
for j,name in enumerate(names):
    x=float(data[name]['matched'])
    a.barh(4-j,x,color=green if not j else blue,height=.6)
    a.text(x-.02,4-j,"{:.1%}".format(x),ha="right",va="center",color="white",weight="bold")
a.axvline(.5,ls="--",lw=1.4,color=orange)
a.text(.52,.08,"Free limit",color=orange,transform=a.transAxes)
a.set_yticks(range(5),['Random pair','Three rotations','One swap','Mixture','Target'])
a.set(xlim=(0,1.03),ylim=(-.55,4.55),xlabel="Four equally likely frames")
curve=read("six-curve")
x=np.array([float(d['prob']) for d in curve])
y=np.array([float(d['score']) for d in curve])
b.set_title("Three independent rotations",loc="left",pad=12,fontsize=13)
b.plot(x,y,c=blue,lw=2.6)
b.plot(x,[float(d["kept"] or "nan") for d in curve],c=orange,lw=2.6)
b.scatter([1/3],[4/9],s=42,color=ink,zorder=5)
b.text(.29,.52,"4/9",color=ink)
b.text(.05,.84,"Only one-promotion trials",color=orange)
b.text(.21,.12,"All launches",color=blue)
b.set(xlim=(0,1),ylim=(0,1.06),xlabel="Promotion chance for each orbital",ylabel="Match fraction")
fig.savefig(ROOT/"six.png",dpi=180)
