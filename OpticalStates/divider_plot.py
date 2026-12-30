"""44E. Independent readings of the inferred scale and a centered failure."""
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.9,4.3),gridspec_kw={"width_ratios":[1.18,1]})
rows = read("divider-data")
for i,d in enumerate(rows):
    x,y = float(d["lower"]),float(d["upper"])
    a.plot([x,y],[i,i],lw=2,color=gray)
    a.scatter(x,i,s=70,color=blue,label="From speed" if not i else None,zorder=4)
    a.scatter(y,i,facecolor="none",edgecolor=orange,marker="s",s=137,lw=1.7,
              label="From imbalance" if not i else None,zorder=5)
a.set_yticks(range(len(rows)),["Two units","Whole pulse","New scale","Varied total","Two scales",
                                  "Fractional","Biased odds"])
a.set_ylim(6.65,-.7)
a.set_xlim(.7,4)
a.set_title("Do the two action scales agree?",loc="left",fontweight="bold",fontsize=12)
a.set_xlabel("Action in external meter units")
a.legend(loc="lower right",frameon=False,fontsize=10)
a.grid(axis="x",alpha=.15)
for law,color,label in [("pair",blue,"Wave fraction"),("fractional",orange,"Fractional lottery"),
                        ("odds",green,"Biased odds")]:
    rows = [r for r in read("divider-curve") if r["law"]==law]
    b.plot([float(r["p"]) for r in rows],[float(r["share"]) for r in rows],color=color,
           label=label,lw=2.25)
b.set_title("Centering erases a measurable bias",loc="left",fontweight="bold",fontsize=12)
b.set_xlabel("Calibrated first fraction")
b.set_ylabel("Mean share received")
b.legend(frameon=False,fontsize=9)
b.grid(alpha=.15)
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"divider.png",dpi=180)
