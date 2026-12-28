"""The observed agreement and the later-input test."""
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,4.75),gridspec_kw={"width_ratios":[1,1.2]})
fig.subplots_adjust(top=.72,bottom=.18,left=.10,right=.97,wspace=.35)
vals=[.50,2*.15**2,.25**2/2]
a.bar([2,1,0],vals,width=.51,color=[green,gray,orange])
for i,v in enumerate(vals):
    a.text(2-i,v+.013,f"{v:.3%}",ha="center",weight="bold",fontsize=10)
a.set(ylim=(0,.59),ylabel="Probability of the same winner",xticks=[2,1,0],
      xticklabels=["Independent\nphotons","Long-gap\nceiling","Calibrated\nminimum"])
a.set_title("Two balanced pulses close in time",loc="left",pad=12,fontsize=12)
rows=[r for r in read("bias-data") if float(r["p"])==.55]
q = [float(r["q"]) for r in rows]
p = [float(r["first_A"]) for r in rows]
b.axhline(.55,c=green,lw=2.2,ls="--")
b.plot(q,p,c=orange,lw=2.5)
b.scatter([q[10],q[90]],[p[10],p[90]],s=75,ec="white",c=orange,zorder=4)
b.text(.02,.557,"Ordinary first probability",c=green,fontsize=10)
b.text(.12,.48,".494",color=orange,weight="bold")
b.text(.755,.584,".570",color=orange,weight="bold")
b.set(xlim=(0,1),ylim=(.445,.626),xlabel="Later share toward A",ylabel="Probability A wins first")
b.set_title("First split fixed at 55/45",loc="left",pad=12,fontsize=12)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.16)
fig.text(.052,.92,"Random local costs still leave a trace of the later choice",size=16,weight="bold")
fig.text(.052,.83,"Orange uses the offsets that reproduce every independent long-gap calibration.",c=gray)
fig.savefig(ROOT/"bias.png",dpi=180)
