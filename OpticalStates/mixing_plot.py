"""Separate mathematical continuity, preparation price and the observed comparison."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, gray, blue, orange, green

style(plt)
fig,ax=plt.subplots(1,3,figsize=(13,4.92))
fig.subplots_adjust(left=.065,right=.975,bottom=.222,top=.72,wspace=.40)
fig.text(.03,.91,"A mixture with a long tail tests continuity",fontsize=19,weight="bold")
fig.text(.032,.824,"Finite truncations can look arbitrarily close while a rule designed to notice the full tail still separates them.    /    36X",fontsize=11,color=gray)
a=ax[0]
t=read("mixing-tail")
for key,col,name in [("distance",blue,"Input trace distance"),("flag_difference",orange,"Broken output rule")]:
    a.semilogy([int(r["labels"]) for r in t],[float(r[key]) for r in t],color=col,lw=2,label=name)
a.legend(frameon=False,loc="lower left",fontsize=9)
a.set(xlabel="Levels in thermal truncation",ylabel="Difference in probability",ylim=(1e-13,8))
a.set_title("A   A discontinuous flag",loc="left",weight="bold",pad=10)
a=ax[1]
for key,col,name in [("cost",orange,"Toy preparation cost"),("energy",blue,"Mean occupation")]:
    a.semilogy([int(r["labels"]) for r in t[1:]],[float(r[key]) for r in t[1:]],color=col,lw=2,label=name)
a.legend(frameon=False,loc="upper left",fontsize=9)
a.set(xlabel="Levels in thermal truncation",ylabel="Mean per delivery",ylim=(.1,1e13))
a.set_title("B   Two different budgets",loc="left",weight="bold",pad=10)
a=ax[2]
t=[r for r in read("mixing-probes") if float(r["a"])==.5 and float(r["amplitude"])==.25]
for key,col,name in [("label",orange,"Input label supplied"),("contractive",gray,"Device limit"),("stretch",green,"Ideal stretch")]:
    a.plot([float(r["gain"]) for r in t],[float(r[key]) for r in t],marker="o",color=col,lw=2,label=name)
a.set(xlabel="Real amplitude gain",ylabel="Quiet rate difference",xticks=[1,2,3,4],ylim=(0,1.1))
a.legend(frameon=False,loc="upper left",fontsize=9)
a.set_title("C   A test with two waves",loc="left",weight="bold",pad=10)
fig.text(.032,.043,"The costs in B illustrate a mathematical counterexample. C compares physical pulse models with input amplitudes ±0.25 and half transmission.",fontsize=10,color=gray)
fig.savefig(ROOT/"mixing.png",dpi=180)
