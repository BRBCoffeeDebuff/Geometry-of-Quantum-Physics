"""Detect a hidden link through a signed energy, and show the switching work."""
from common import ROOT,read,style,blue,green,gray,orange,ink
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.85))
fig.subplots_adjust(left=.083,right=.975,top=.78,bottom=.18,wspace=.30)
fig.text(.05,.92,"When does the idle vacuum cease to be lowest?",fontsize=17,weight="bold")
a.set_title("Lowest energy with two excitations",loc="left",fontsize=12,pad=14)
rows=read("probe-scan")
s=[float(r["s"]) for r in rows]
a.axhline(0,color=gray,ls=":",lw=1.8)
for case,c,lab in (("usual",blue,"Ordinary source"),("fold",orange,"Repeated levels")):
    a.semilogx(s,[float(r[case]) for r in rows],color=c,label=lab,lw=2.3)
    p=[r for r in read("probe-data") if r["case"]==case and r["gamma"]=="0.95"]
    a.scatter([float(r["s"]) for r in p],[float(r["sector"]) for r in p],c=c,s=25)
a.set(xlabel="Probe energy in free source units",ylabel="Energy relative to the idle vacuum",ylim=(-1.86,1.35))
a.legend(loc="upper right",frameon=False,fontsize=10)
a.annotate("Crossing at 1.24",xy=(1/.805,0),xytext=(.34,-1.05),color=orange,arrowprops=dict(color=orange,arrowstyle="->"))
b.set_title("Removing the interaction costs energy",loc="left",fontsize=12,pad=14)
p=next(r for r in read("probe-data") if r["case"]=="fold" and r["s"]=="8" and r["gamma"]=="0.95")
y,z=map(float,(p["sector"],p["free_after"]))
b.axhline(0,color=gray,ls=":",lw=1.8)
b.hlines(y,-.3,.57,color=orange,lw=3)
b.hlines(z,.7,1.57,color=green,lw=3)
b.annotate("",xy=(.63,z),xytext=(.63,y),arrowprops=dict(color=ink,arrowstyle="<->",lw=1.6))
b.text(.71,1.15,"+4.50 units\nof work",color=ink,fontsize=12)
b.text(.11,y+.2,"−0.91",ha="center",color=orange,fontsize=12)
b.text(1.14,z+.18,"+3.59",ha="center",color=green,fontsize=12)
b.text(.08,.12,"Idle vacuum",ha="center",color=gray,fontsize=10)
b.set(xlim=(-.45,1.7),ylim=(-1.36,4.23),xticks=[.1,1.14],xticklabels=["Coupled state","Just released"],ylabel="Mean energy",xlabel="Repeated levels with probe energy 8")
fig.savefig(ROOT/"probe.png",dpi=180)
