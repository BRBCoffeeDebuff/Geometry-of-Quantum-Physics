"""A fringe reveals a difference hidden from every pair of individual guesses."""
from math import comb
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,gray,ink,blue,green,orange

style(plt)
rows={r["model"]:r for r in read("votes-pairs") if r["k"]=="8" and r["s"]=="6"}
p=float(rows["product"]["success"])
q=float(rows["split"]["vote_probability"])
x=np.arange(9)
r=np.array([comb(8,i)*p**i*(1-p)**(8-i) for i in x])
t=np.zeros_like(r)
t[7],t[1]=q,1-q
assert max(abs((r-t)@v) for v in [x,x*x])<1.e-10
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,5.16),gridspec_kw={"width_ratios":[1.35,1]})
fig.subplots_adjust(left=.074,right=.973,wspace=.21,top=.681,bottom=.20)
fig.text(.037,.915,"Eight readers, identical evidence from every pair",fontsize=17,weight="bold")
fig.text(.037,.831,"Each reader names the right time in 85.36% of trials. Two readers agree in 75%. The entire group differs.",color=gray)
a.set_title("How many of the eight are right?",loc="left",weight="bold",fontsize=12,pad=14)
a.bar(x-.18,r*100,width=.36,color=blue,label="Independent")
a.bar(x+.18,t*100,width=.36,color=green,label="Seven against one")
a.set_xticks(x)
a.set_xlabel("Number correct on a named arrival",labelpad=7)
a.set_ylim(0,101)
a.set_ylabel("Trials (%)")
a.legend(frameon=False,loc="upper left")
a.text(1.20,8.3,"2.86%",ha="center",fontsize=10,color=green)
a.text(6.82,90,"97.14%",ha="right",fontsize=10,color=green)
b.set_title("What does the returning wave reveal?",loc="left",weight="bold",fontsize=12,pad=14)
for i,(label,color) in enumerate([("product",blue),("split",green)]):
    h=float(rows[label]["bright"])*100
    b.bar(i,h,width=.62,color=color)
    b.text(i,h+2,f"{h:.3f}%",ha="center",weight="bold",color=color)
b.set_xticks([0,1],["Independent","Seven against one"])
b.set_ylim(0,80)
b.set_xlim(-.6,1.6)
b.axhline(50,ls=":",color=gray)
b.set_ylabel("Bright output (%)")
b.set_xlabel("Same two-time probe",labelpad=7)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.15)
    ax.tick_params(length=0,pad=5)
    ax.spines["left"].set_visible(False)
fig.text(.037,.044,"Predictions for two coherent recorders. Randomizing the relative phase sends both bright fractions to 50%.",color=gray,fontsize=10)
fig.savefig(ROOT/"votes.png",dpi=180)
