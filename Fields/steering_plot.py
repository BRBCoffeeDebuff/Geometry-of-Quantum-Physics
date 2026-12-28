"""Unknown tag weights cancel, missing tags can conceal a conditional failure."""
import csv
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(a,b,c)=plt.subplots(1,3,figsize=(15.,6.25),gridspec_kw={"width_ratios":[.9,1.,1.]})
fig.subplots_adjust(left=.048,right=.964,bottom=.245,top=.703,wspace=.39)
fig.text(.04,.898,"What a half turn cancels",size=21,weight="bold")
fig.text(.041,.828,"The distant station labels each trial. Turn the local preparation by 180° to exchange the two ends of each diagonal.",size=12.4,color=gray)
a.set_title("Unknown tag weights",loc="left",weight="bold",pad=16)
for j,(row,title) in enumerate([([.75,.25],"Original"),([.25,.75],"Turned"),([.5,.5],"Average")]):
    y=2-j
    a.text(0,y+.285,title,weight="bold")
    start=0
    for p,col,name in zip(row,[blue,orange],["a","b"]):
        a.barh(y,p,.44,left=start,color=col)
        a.text(start+p/2,y,f"{name}  {p:.0%}",ha="center",va="center",color="white",size=10,weight="bold")
        start+=p
a.set(xlim=(-.005,1.005),ylim=(-.51,2.68))
a.axis("off")
a.text(0,-.475,"Illustration with 75% of tags reading +",size=9.1,color=gray)
with (ROOT/"steering-counts.csv").open() as f:
    rows=[r for r in csv.DictReader(f) if r['basis']=='2']
b.set_title("Same total, different records",weight="bold",loc="left",pad=16)
x=np.arange(3)
for j,(label,col) in enumerate([("Original",blue),("Turned",orange)]):
    r=rows[3*j:3*j+3]
    y=[float(item["p_A"]) for item in r[:2]]+[sum(float(item["p_A"]) for item in r)]
    b.bar(x+.34*(j-.5),y,color=col,width=.3,label=label)
b.set(xticks=x,xticklabels=["+ and A","− and A","All A"],ylim=(0,.62),ylabel="Probability per launch")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.legend(fontsize=9.7,loc="upper center",ncol=2,frameon=False,columnspacing=.9,handlelength=1.3)
with (ROOT/"steering-lp.csv").open() as f:
    sample=[r for r in csv.DictReader(f) if r['rotation']=='0' and r['degree']=='5' and float(r['t'])>.2 and float(r['t'])<.3]
d=float(sample[0]['contrast'])
x=np.linspace(0,.16,600)
y=np.maximum(0.,((1-x)*d-x)/2)
c.set_title("How missing tags can hide a gap",weight="bold",loc="left",pad=16)
c.plot(x,y,color=green,lw=2.8)
c.fill_between(x,y,0,color="#d6eee9")
c.scatter([float(r['miss']) for r in sample],[float(r['lp']) for r in sample],color=green,zorder=4)
c.annotate("11.95% missing\ncan hide it all",xy=(d/(1+d),0),xytext=(.076,.043),color=green,
           arrowprops=dict(arrowstyle="->",color=green),weight="bold")
c.set(xlim=(-.004,.16),ylim=(-.003,.074),xticks=[0,.04,.08,.12,.16],xlabel="Fraction of tags missing",ylabel="Least required mismatch")
c.yaxis.set_major_formatter(PercentFormatter(1,0))
c.xaxis.set_major_formatter(PercentFormatter(1,0))
for p in (b,c):
    p.set_axisbelow(True)
    p.grid(axis="y",lw=.6,color="#d1dce2")
fig.text(.041,.093,"Middle panel shows the ordinary quantum prediction with 5% independent erasure. The total includes all missing tags.",size=11.1)
fig.text(.041,.047,"Right panel uses the fifth-degree alternative and allows arbitrary correlations with missing tags. Dots show direct optimization over joint tables.",size=10.6,color=gray)
fig.savefig(ROOT/"steering.png",dpi=165)
