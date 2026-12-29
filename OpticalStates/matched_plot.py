"""39T. Watch the ordering reverse between full and timed access."""
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green,gray,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.45),gridspec_kw={"width_ratios":[1.13,1]})
fig.subplots_adjust(top=.736,bottom=.226,left=.079,right=.962,wspace=.26)
fig.text(.037,.91,"The pulse that is easier to read in time",weight="bold",fontsize=19)
fig.text(.037,.838,"Both signals have the same energy and duration. The ramp has more total action, yet the curved pulse gives a clearer timed reading.",color=gray)
d=read("matched-shape")
t=[float(r["s"]) for r in d]
a.axhline(0,color=gray,alpha=.35,lw=.9)
for k,c,lab,l in [("linear",orange,"Ramp","-"),("cubic",blue,"Cubic","-"),("E10.5",green,"Optimized trial","--")]:
    a.plot(t,[float(r[k]) for r in d],color=c,lw=2.3 if l=="-" else 1.6,ls=l,label=lab)
a.set(xlabel="Time in pulse durations",ylabel="Signed field at unit energy",xlim=(-.015,1.015),ylim=(-2,2))
a.set_title("Three possible shapes",pad=11,fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=9,loc="upper left",ncol=1)
r=read("matched-data")[1]
for k,c,n,y in [("ramp_free",orange,"Ramp",5),("cubic_free",blue,"Cubic",4),
                ("ramp_ideal",orange,"Ramp ceiling",1.6),("cubic",blue,"Cubic",.6),("opt_lower",green,"Optimized trial",-.4)]:
    x=float(r[k])
    b.barh(y,x,height=.47,color=c,alpha=.92)
    b.text(.007,y,n,va="center",color="white",weight="bold",fontsize=9.5)
    b.text(x+.005,y,f"{x:.4f}",va="center",color=c,fontsize=10,weight="bold")
b.set(xlim=(0,.301),ylim=(-1.06,6.67),xlabel="Effective strength per unit incident energy",yticks=[])
b.spines["left"].set_visible(False)
b.text(0,6.05,"Entire optical mode",weight="bold",fontsize=11,color=ink)
b.text(0,2.63,"Listening only during the pulse",weight="bold",fontsize=11,color=ink)
b.set_title("Which signal wins?",pad=11,fontsize=12,weight="bold")
fig.text(.037,.052,"The timed ramp gets an ideal meter. The cubic and the optimized trial use a finite meter that adds 10.5 ℏ / τ on a blank. The calculation assumes coherent light.",fontsize=9.6,color=gray)
fig.savefig(ROOT/"matched.png",dpi=180)
