"""Two bounded averages detect some wrong meters much more easily than others."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,read,gray,green,blue,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,5.25),gridspec_kw={"width_ratios":[1.21,1]})
fig.subplots_adjust(left=.122,right=.972,top=.725,bottom=.22,wspace=.33)
fig.text(.05,.916,"Two brightness settings can expose a faulty energy meter",size=17,weight="bold")
fig.text(.05,.843,"Model calculation with independent random phases. The mean occupations are 2 and 0.5. A perfect meter gives zero.",size=11)
vals={r["rule"]:float(r["formula"]) for r in read("finite-data") if r["cutoff"]=="32" and r["power"]=="0.25"}
lst=["round","loss","missing","dark","scale","jitter"]
bars=a.barh(range(6),[vals[k] for k in lst],color=[orange,blue,blue,gray,gray,gray],height=.58)
a.set_yticks(range(6),["Even rounding","20% loss","2% missing","1% dark","10% scale error","Small jitter"])
a.invert_yaxis()
a.set_xlim(0,.105)
a.bar_label(bars,fmt="%.5f",fontsize=10,padding=4)
a.set_xlabel("Squared discrepancy")
a.set_title("Different faults can fail the same test",loc="left",fontsize=12)
rows=read("finite-tail")[:11]
b.semilogy([int(r["n"]) for r in rows],[float(r["wrong_by_one"]) for r in rows],"-o",color=green,lw=2,ms=5)
b.set_xlabel("Affected occupation")
b.set_ylabel("Squared discrepancy")
b.set_title("An error of one step on just one level",loc="left",fontsize=12)
b.grid(axis="y",alpha=.22)
b.set_xticks(range(0,11,2))
fig.text(.05,.047,"The bounded test avoids tail moments. Its sensitivity drops rapidly for high occupations. No detector data are used.",fontsize=10,color=gray)
fig.savefig(ROOT/"finite.png",dpi=180)
