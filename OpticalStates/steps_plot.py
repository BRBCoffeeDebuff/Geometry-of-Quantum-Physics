"""Meter noise and the hidden cost of inferring very weakly occupied levels."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,gray,blue,green,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,5.2),gridspec_kw={"width_ratios":[1.12,1]})
fig.subplots_adjust(left=.095,right=.966,top=.73,bottom=.23,wspace=.37)
fig.text(.053,.915,"The same mean can hide different energy readings",weight="bold",size=18)
fig.text(.053,.842,"The pulse has mean occupation two. The meter scale is one energy unit per excitation.",size=11)
data={r["rule"]:float(r["variance"]) for r in read("steps-data") if r["levels"]=="40"}
p=["ideal","round","corrected","continuous"]
bars=a.barh(range(4),[data[k] for k in p],height=.56,color=[green,orange,blue,gray])
a.set_yticks(range(4),["Sharp","Rounded","Loss\ncorrected","Continuous"])
a.set_xlim(0,3.15)
a.invert_yaxis()
a.axvline(2,ls="--",lw=1,color=green)
a.bar_label(bars,fmt="%.3f",padding=5,fontsize=10)
a.set_xlabel("Reading variance (squared units)")
a.set_title("Each of these four meters reports two on average",size=11,loc="left")
rows=read("steps-tail")
b.semilogy([int(x["level"]) for x in rows],[float(x["probability"]) for x in rows],"o-",ms=4,color=blue)
b.set_xticks([1,5,10,15,20])
b.set_title("If only one level is wrong by a full step",loc="left",size=11)
b.set_xlabel("Affected occupation")
b.set_ylabel("Mean squared error on this pulse")
b.grid(axis="y",alpha=.22)
fig.text(.053,.052,"A meter can be completely wrong at occupation 20 and add less than one part in ten trillion to this pulse’s mean squared error.",size=10,color=gray)
fig.savefig(ROOT/"steps.png",dpi=180)
