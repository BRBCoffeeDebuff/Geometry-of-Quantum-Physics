"""Search outcomes and the physically interpretable parity control."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, ink, gray, orange, blue, green

style(plt)
fig,ax = plt.subplots(1,3,figsize=(13,4.9))
fig.subplots_adjust(left=.066,right=.973,bottom=.215,top=.735,wspace=.40)
fig.text(.034,.91,"More copies do not guarantee a complete test",weight="bold",fontsize=19)
fig.text(.035,.837,"A signed candidate in A and B    /    conventional physical inputs in C    /    36Q",color=gray,fontsize=12)
a=ax[0]
t=read("copies-data")
for m,col in [(2,blue),(3,orange)]:
    rows=[r for r in t if int(r["m"])==m and float(r["c"])==1.02]
    a.plot([int(r["L"]) for r in rows],[float(r["best"]) for r in rows],
           "o-",ms=7 if m==2 else 4,color=col,label=str(m)+" copies")
a.axhline(0,color=gray,ls=":")
a.set(xticks=[2,3,4,6],xlabel="Number of affine factors",ylabel="Lowest normalized value found")
a.legend(frameon=False)
a.set_title("A   No negative found",loc="left",weight="bold",pad=10)
a=ax[1]
t=read("copies-mix")
a.plot([np.degrees(float(r["angle"])) for r in t],[float(r["normalized"]) for r in t],lw=2,color=blue)
a.axhline(float(t[0]["product"]),color=orange,ls="--")
a.text(28,.069,"Separate product",color=orange,fontsize=10)
a.set(xlabel="Rotation between copies (degrees)",ylabel="Normalized value",ylim=(0,None),xticks=[0,30,60,90])
a.set_title("B   Rotate two inputs",loc="left",weight="bold",pad=10)
a=ax[2]
t=read("copies-parity")
for k,col,name in [("superposed",blue,"Coherent sum"),("mixed",orange,"Independent mixture"),
                   ("correlated",green,"Shared choice")]:
    y = np.array([sum(float(r[k]) for r in t if int(r["relative_a"])+int(r["relative_b"])==h)
                  for h in range(5)])
    a.plot(range(5),y,marker={"mixed":"s","correlated":"^","superposed":"o"}[k],ls="-" if k!="correlated" else "--",
           color=col,label=name,ms=6)
a.set(xlabel="Count in the two relative modes",ylabel="Probability",xticks=range(5),ylim=(-.025,.88))
a.legend(frameon=False,fontsize=9,loc="upper right")
a.set_title("C   Odd or even?",loc="left",weight="bold",pad=10)
fig.text(.04,.045,"A and B divide out the positive circuit scale. In C, a shared random choice also removes odd counts, even though each input is mixed.",color=gray,fontsize=10)
fig.savefig(ROOT/"copies.png",dpi=180)
