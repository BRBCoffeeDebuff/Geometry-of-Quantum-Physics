"""29I. Same record when temperatures match, separated by reversing the flow."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, ink, blue, green, gray, orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,5),gridspec_kw={"width_ratios":[1.,1.14]})
fig.subplots_adjust(left=.095,right=.972,top=.735,bottom=.184,wspace=.37)
fig.text(.035,.91,"Which receiver got the energy?",size=19,weight="bold",color=ink)
fig.text(.035,.828,"The source labels match when the receivers share a temperature. Cooling A alone reveals a hidden diversion.",color=gray)
for j,(x,y) in enumerate(((1,0),(.75,.25))):
    a.barh(j,x,height=.45,color=green)
    a.text(x/2,j,f"A   {x:g}",color="white",va="center",ha="center",weight="bold")
    if y:
        a.barh(j,y,left=x,height=.45,color=orange)
        a.text(x+y/2,j,f"B   {y:g}",color="white",va="center",ha="center",weight="bold")
a.set_yticks([0,1],["Whole","Diverted"])
a.set(xlim=(0,1),ylim=(1.52,-.52),xlabel="Energy gain for a forward A label",xticks=[0,.25,.5,.75,1])
a.tick_params(axis="y",length=0)
a.set_title("What actually changed",loc="left",fontsize=12,weight="bold",pad=6)
rows = read("exchange-data")
for j,model in enumerate(("whole","quarter")):
    data = [next(r for r in rows if r["row"]==s and r["model"]==model and float(r["angle"])>1.5)
            for s in ("both","A")]
    y = [100*float(r["minusB"]) for r in data]
    x = np.arange(2)+(j-.5)*.36
    b.bar(x,y,width=.34,color=[blue,orange][j],label=["Whole","Diverted"][j])
    for xx,yy in zip(x,y):
        b.text(xx,yy+.12,f"{yy:.2f}%",ha="center",weight="bold",fontsize=10)
b.set(xlim=(-.55,1.55),ylim=(0,6),ylabel="Reverse B labels per launch  (%)")
b.set_xticks([0,1],["Both cooled","Only A cooled"])
b.legend(loc="upper left",frameon=False)
b.set_title("What the source can report",loc="left",fontsize=12,weight="bold",pad=6)
b.grid(axis="y",alpha=.13)
fig.savefig(ROOT/"exchange.png",dpi=180)
