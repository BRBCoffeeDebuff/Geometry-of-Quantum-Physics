"""39P. Show why knowing a sign differs from knowing an amplitude."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,gray,orange
from pilot_cert import table
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,5.75),gridspec_kw={"width_ratios":[1.1,1]})
fig.subplots_adjust(top=.735,bottom=.222,left=.084,right=.963,wspace=.29)
fig.text(.04,.911,"How many pulses does the controller need?",fontsize=19,weight="bold")
fig.text(.04,.838,"One known shape, unknown signed amplitude. Each copy carries one photon on average at full strength. The phase reference is ideal.",color=gray,fontsize=10.7)
x=np.r_[-1.25,np.arange(-15,16)*.07,1.25]
a.plot([-1.1,1.1],[-1.1,1.1],ls="--",color=gray,label="Use the raw reading")
a.stairs(np.array(table)/1000,x,baseline=None,color=blue,lw=2,label="Use one of 32 replies")
a.set(xlim=(-1.24,1.24),ylim=(-1.15,1.38),xlabel="Measured amplitude",ylabel="Chosen reply amplitude")
a.set_title("Eleven copies, one measurement",weight="bold",pad=12,fontsize=12)
a.legend(frameon=False,loc="upper left",fontsize=9.5)
rows=[r for r in read("pilot-data") if 9<=int(r["copies"])<=12]
k=np.arange(9,13)
b.plot(k,[float(r["uncorrected_excess"])*1e6 for r in rows],"o--",color=gray,label="Raw reading")
b.plot(k,[float(r["sample_excess"])*1e6 for r in rows],"o-",color=blue,label="32 replies on grid")
b.axhline(100,ls=":",lw=1.6,color=orange)
b.text(9.04,101.2,"Goal",color=orange,fontsize=10)
b.scatter([10,11],[101.122,98.869],color=green,marker="_",s=130,linewidth=3,zorder=4)
for i,y,t,at in [(10,101.122,"Ten fail",(9.12,88.5)),(11,98.869,"Eleven suffice",(10.56,82.6))]:
    b.annotate(t,xy=(i,y),xytext=at,fontsize=10,color=green,weight="bold",
               arrowprops=dict(arrowstyle="->",color=green))
b.set(xlim=(8.86,12.14),ylim=(78,141),xticks=k,xlabel="Identical preparations",ylabel="Worst mean excess cost  ·  millionths")
b.legend(frameon=False,loc="upper right",fontsize=9.5)
b.set_title("The price of measurement noise",weight="bold",pad=12,fontsize=12)
fig.text(.04,.06,"Green marks give a proved lower bound for every measurement at ten copies and a proved upper bound for the staircase at eleven.",fontsize=10.2,color=gray)
fig.savefig(ROOT/"pilot.png",dpi=180)
