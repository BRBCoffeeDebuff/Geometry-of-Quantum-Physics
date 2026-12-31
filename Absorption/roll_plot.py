"""The same two arrival times with different spectral edges."""
from common import ROOT,read,style,ink,blue,green,orange,gray
from roll import density
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.5))
x=np.linspace(-1.05,1.05,2101)
for r,c,label in [(0,blue,"Flat"),(.5,gray,"Half roll-off"),(1,green,"Full roll-off")]:
    a.plot(6+x,density(x,r),lw=2.2,color=c,label=label,ls="--" if r==.5 else "-")
a.set(xlabel="Signal energy in delay units",ylabel="Probability density",
      xlim=(4.90,7.10),xticks=[5,5.5,6,6.5,7],ylim=(-.02,1.24))
a.legend(loc="upper center",ncol=3,fontsize=9,frameon=False,handlelength=1.7)
a.set_title("Two times, different spectra",loc="left",fontweight="bold",pad=12)
g=sorted([t for t in read("roll-data") if float(t["W"])==.75 and t["clock"]=="three"
          and t["shape"]=="cos"],key=lambda t:float(t["r"]))
b.plot([float(t["r"]) for t in g],[100*float(t["success"]) for t in g],color=green,
       lw=2,marker="o",label="Same three clock levels and weights")
b.axhline(58.22082,ls="--",color=blue,lw=1.6)
b.text(.965,57.45,"Flat optimum ≈ 58.22%",color=blue,ha="right",fontsize=10)
b.text(.97,66.35,"66.00%",ha="right",color=green,fontweight="bold")
b.set(xlabel="Raised cosine roll-off",ylabel="Correct reports without errors (%)",
      ylim=(54,69.5),xticks=[0,.25,.5,.75,1])
b.set_title("Holding the clock fixed",loc="left",fontweight="bold",pad=12)
b.legend(loc="upper left",frameon=False,fontsize=9)
fig.subplots_adjust(wspace=.27,left=.07,bottom=.16,top=.85,right=.98)
fig.savefig(ROOT/"roll.png",dpi=180)
