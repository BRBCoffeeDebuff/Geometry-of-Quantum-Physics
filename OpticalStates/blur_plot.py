"""Compare Gaussian calibration controls with the conservative unsmoothed bound."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,read,green,blue,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,5.1),gridspec_kw={"width_ratios":[.92,1.08]})
fig.subplots_adjust(left=.08,right=.965,top=.72,bottom=.25,wspace=.36)
fig.text(.056,.91,"Lower resolution can give a more reliable prediction",size=17,weight="bold")
fig.text(.056,.83,"Ordinary waves can reproduce a blurred test when the references are paired. Recovering the sharp answer is harder.",size=11)
p=read("blur-test")[0]
vals=[100*float(p[k]) for k in ["sharp","matched","independent"]]
a.set_title("Silence at gain two",loc="left",size=13)
bars=a.bar(range(3),vals,color=[gray,green,orange],width=.63)
a.bar_label(bars,labels=[f"{v:.2f}%" for v in vals],padding=5,fontsize=11)
a.set_ylim(0,35)
a.set_ylabel("Probability (%)")
a.set_xticks([0,1,2],["Sharp\nreadout","Blurred\nmatched","Blurred\nshuffled"])
b.set_title("Upper bound on sharp probability error",loc="left",size=13)
data=read("blur-stability")
for g,c in [(1,green),(2,blue),(3,orange)]:
    vals=[r for r in data if float(r["width"])==2 and float(r["gain"])==g]
    b.plot([-np.log10(float(r["l1"])) for r in vals],[float(r["sharp_bound"]) for r in vals],
           "o-",lw=1.8,color=c,label=f"Gain {g}")
b.legend(frameon=False,ncol=3,loc="upper right",fontsize=9)
b.set_xlabel("Integrated calibration discrepancy")
b.set_ylabel("Probability error bound")
b.set_xticks([2,8,16,24,32],[r"$10^{-2}$",r"$10^{-8}$",r"$10^{-16}$",r"$10^{-24}$",r"$10^{-32}$"])
b.set_ylim(-.035,1.18)
b.grid(alpha=.16)
fig.text(.055,.048,"Left   •   Predictions for one excitation with half transmission.       Right   •   Conservative guarantees for each calibration level.",color=gray,size=10)
fig.savefig(ROOT/"blur.png",dpi=180)
