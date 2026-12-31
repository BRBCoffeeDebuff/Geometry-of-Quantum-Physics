"""32F. Same minimum, different winner rates and a pre-transfer diagnostic."""
from common import ROOT,read,style,orange,blue,green,gray
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,6.3))
fig.subplots_adjust(left=.081,right=.964,top=.73,bottom=.25,wspace=.31)
fig.text(.034,.921,"The lowest transfer cost still leaves the probabilities open",weight="bold",size=15.8)
fig.text(.034,.844,"A uniformly random analyzer direction costs a quarter unit on average with any of the three rules on the left.",color=gray)
rows=read("hemisphere-data")
x=[float(row["degrees"]) for row in rows]
for key,label,c,ls in (("aligned","Aligned input",gray,":"),("uniform","Uniform hemisphere",blue,"--"),("born","Cosine density",green,"-")):
    a.plot(x,[float(row[key])*100 for row in rows],lw=2.2,color=c,label=label,ls=ls)
a.set(xlim=(0,180),ylim=(-3,103),xticks=[0,45,90,135,180],xlabel="Angle on the state sphere (degrees)",ylabel="Chance that the first pad wins (%)")
a.set_title("Same hemisphere decision, different inputs",weight="bold",size=11.8,loc="left",pad=14)
a.legend(frameon=False,fontsize=9.2,loc="upper right")
rows=read("hemisphere-curve")
x=[float(row["input"]) for row in rows]
for key,label,c in (("lower","Exact first moment",blue),("relaxed","Tolerance of 0.03",gray)):
    b.plot(x,[float(row[key])*100 for row in rows],lw=2.4,color=c,label=label,ls="--" if key=="relaxed" else "-")
b.scatter([2/3,1],[25,100/3],s=43,zorder=3,color=orange)
b.annotate("Cosine density",xy=(2/3,25.24),xytext=(.36,28.9),color=orange,arrowprops=dict(arrowstyle="->",color=orange),fontsize=10)
b.annotate("Aligned wave with\nquantum winner rates",xy=(.996,33.3),xytext=(.40,33.3),va="center",color=orange,
           arrowprops=dict(arrowstyle="->",color=orange),fontsize=9.6)
b.set(xlim=(0,1.03),ylim=(24,35.6),xlabel="Mean incident polarization along preparation",ylabel="Minimum average transfer (%)")
b.set_title("Hold the first angular moment at two thirds",weight="bold",size=11.8,loc="left",pad=14)
b.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,-.33),ncol=2,fontsize=9.3)
fig.text(.035,.04,"The right panel uses a single moment of the angular data. Requiring the complete probability curve can cost more.",color=gray,size=10)
fig.savefig(ROOT/"hemisphere.png",dpi=180)
