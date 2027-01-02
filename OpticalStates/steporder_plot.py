import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,green,blue,orange,gray
style(plt)
q=read("steporder-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
t=[r for r in q if r["case"]=="imaginary"]
for key,c,title in [("maximum",orange,"Worst final order"),("reversed",blue,"First short step reversed"),("forward",green,"Both short steps forward")]:
    a.plot([float(r["parameter"]) for r in t],[float(r[key]) for r in t],color=c,lw=2,label=title)
a.set(xlabel="Size of the hidden overlap",ylabel="Event probability",title="Why reverse a short step?")
a.legend(frameon=False,fontsize=9,loc="upper left")
t=q[1]
values=[float(t[j]) for j in ["ascending","ordered","minimum","maximum"]]
b.bar(range(4),values,color=[green,blue,green,orange],width=.65)
for i,x in enumerate(values):
    b.text(i,x+.018,f"{x:.3f}",ha="center")
b.set(xticks=range(4),xticklabels=["Test in one\norder","Test both\norders","Best final\norder","Worst final\norder"],ylabel="Event probability",title="Why exchange the arms?",ylim=(0,max(values)*1.18))
fig.savefig(ROOT/"steporder.png",dpi=180)
