"""A distance does not give the sign of a phase clock."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.25))
fig.subplots_adjust(left=.076,right=.96,top=.70,bottom=.18,wspace=.32)
fig.text(.042,.91,"A lower energy bound fixes the direction of the phase",size=16.8,weight="bold")
fig.text(.042,.82,"Each model gives the same pairwise distances. Only one clock here has no weight below the vacuum.",color=gray)
rows=sorted([r for r in read("rigid-data") if r["I"]=="1"],key=lambda r:float(r["c"]))
ticks=[float(v["c"]) for v in rows]
colors=[orange,blue,blue,blue,green]
for i,r in enumerate(rows):
    a.plot([0,float(r["triangle_real"])],[0,float(r["triangle_imag"])],
           lw=1.7,color=colors[i],alpha=.85)
    a.scatter(float(r["triangle_real"]),float(r["triangle_imag"]),s=44,color=colors[i],zorder=4)
u=np.linspace(-1,1,100)
a.plot(np.cos(u)*np.exp(-2),np.sin(u)*np.exp(-2),color=gray,ls=":",lw=1)
a.axhline(0,color=gray,lw=.65)
a.text(.037,.107,"Positive clock",color=green,ha="center",size=10)
a.text(.031,-.115,"Reversed",color=orange,ha="center",size=10)
a.text(.096,.008,"No phase",color=blue,size=10)
a.set(xlim=(-.01,.152),ylim=(-.137,.137),xlabel="Real part of the triangle product",ylabel="Imaginary part")
a.set_title("Observable phase around three states",pad=11,size=12)
xx=np.arange(5)
p=np.array([float(v["negative"]) for v in rows])
b.bar(xx,p,color=colors,width=.59)
for i,v in enumerate(p):
    b.text(i,v+.016,f"{v:.2%}",ha="center",color=colors[i],size=10)
b.set(xticks=xx,xticklabels=["−1","0",".5",".9","1"],ylim=(0,.72),
      xlabel="Fraction of the usual signed phase",ylabel="Weight below the vacuum")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.set_title("Energy distribution of a unit input",pad=11,size=12)
fig.savefig(ROOT/"rigid.png",dpi=180)
