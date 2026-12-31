"""Relative attenuation and a joint-law counterexample to inferring full transfer."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ink,ROOT

style(plt)
curve = read("quiet-curve")
get = lambda s: np.array([float(r[s]) for r in curve])
rows = {r["model"]:r for r in read("quiet-data") if float(r["t"])==.5}
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.4,4.7),gridspec_kw={"width_ratios":[1.5,1]})
fig.subplots_adjust(left=.085,right=.98,bottom=.18,top=.765,wspace=.26)
fig.suptitle("The same quiet signal can hide different payments",x=.03,
             ha="left",y=.965,fontsize=17,weight="bold")
for s,c,lab in [("single",gray,"Single"),("coherent",blue,"Coherent"),
                ("one_point",orange,"Mixture"),("thermal",green,"Thermal")]:
    ax.plot(get("t"),get(s),color=c,lw=2.3,label=lab)
ax.set(xlim=(.18,.92),ylim=(.52,1.45),xlabel="Transmitted fraction",
       ylabel="Mean after quiet rejection / ordinary mean")
ax.plot([.5],[1],"o",color=ink)
ax.annotate("False match",(.5,1),(.27,1.125),arrowprops=dict(arrowstyle="->",color=ink))
ax.legend(loc="upper left",ncol=2,frameon=False,fontsize=10)
ax.set_title("A    Check several settings",loc="left",weight="bold",pad=13)
y = np.arange(3)
for i,(key,c,label) in enumerate([("coherent",blue,"Coherent"),("collapsed",orange,"Altered")]):
    v = 100*np.array([float(rows[key][k]) for k in ("blank","conditional","fractional")])
    bx.barh(y+.16*(2*i-1),v,height=.28,color=c,label=label)
    for j,w in enumerate(v):
        bx.text(w+1,j+.16*(2*i-1),f"{w:.2f}",color=c,va="center",size=10)
bx.set(xlim=(0,78),yticks=y,yticklabels=["Quiet","Mean¹","Fractional"],ylim=(2.95,-.57),
       xlabel="Percent at half transmission")
bx.legend(frameon=False,ncol=2,loc="lower center",fontsize=10)
bx.set_title("B    Look at every energy",loc="left",weight="bold",pad=13)
fig.text(.03,.025,"¹ Mean retained energy after a quiet rejection, as a percentage of the incident mean.",color=gray,size=10)
fig.savefig(ROOT/"quiet.png",dpi=180)
