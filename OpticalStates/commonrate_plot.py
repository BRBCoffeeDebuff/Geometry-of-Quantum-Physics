"""44A. Exact mean-rate bounds and their single-angle calibration cost."""
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.6,4.4),gridspec_kw={"width_ratios":[1.2,1]})
data = read("commonrate-data")
for odd,c,name in [(0,blue,"Common geometry"),(1,green,"Also swaps answers")]:
    r = [x for x in data if int(x["odd"])==odd and float(x["x"])==.4]
    x = [100*float(t["delta"])+25 for t in r]
    low,high = [[float(t[k])*100 for t in r] for k in ["low","high"]]
    a.fill_between(x,low,high,color=c,alpha=.37 if odd else .12,label=name)
    a.plot(x,low,color=c)
    a.plot(x,high,color=c)
a.axhline(70,c=gray,ls=":",lw=1.6)
a.set_xlim(25,26)
a.set_ylim(67.3,70.6)
a.set_title("One rate bounds another",fontweight="bold",loc="left",pad=10)
a.set_xlabel("Mean match rate at 120° (%)")
a.set_ylabel("Mean rate at the 70/30 setting (%)")
a.legend(loc="lower left",frameon=False,fontsize=9)
vals = [int(x["n"]) for x in read("commonrate-sampling") if float(x["bias"])==0]
for i,(v,c,lab) in enumerate(zip(vals,[orange,blue,green],["194 billion","1.795 million","822,282"])):
    b.bar(i,v,width=.54,color=c)
    b.text(i,v*1.8,lab,ha="center",fontsize=9.5)
b.set_yscale("log")
b.set_ylim(1e5,3e12)
b.set_xticks([0,1,2],["Three\nshapes","Common\ngeometry","Also swaps\nanswers"])
b.set_ylabel("Calibration launches (log scale)")
b.set_title("Two-sided precision cost",fontweight="bold",loc="left",pad=10)
b.set_axisbelow(True)
b.grid(axis="y",alpha=.14)
fig.tight_layout(w_pad=2.8)
fig.savefig(ROOT/"commonrate.png",dpi=180)
