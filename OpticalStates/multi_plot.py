"""How the wrong calibrations and rare errors break the return."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,green,gray,blue,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,5))
fig.subplots_adjust(left=.08,right=.956,top=.745,bottom=.225,wspace=.35)
fig.text(.055,.91,"An exact return imposes a rule that a near return can miss",weight="bold",size=17)
fig.text(.055,.837,"Left   •   A stretch and its inverse, built in two different modes.        Right   •   Rare errors can hide a large energy cost.",size=11)
data=read("multi-loop")
a.axhspan(100,148,facecolor="#f7e6de",zorder=-2)
for col,v,name,n in [(green,.5,"Equal transmission",6),(orange,.25,"Unequal transmission",6)]:
    q=[x for x in data if float(x["first"])==2 and float(x["a"])==v][:n]
    a.plot(np.arange(n+1),[100]+[100*float(x["peak"]) for x in q],'-o',color=col,label=name)
a.set_ylim(84,148)
a.set_ylabel("Predicted silence (%)")
a.set_xlabel("Repetitions of the same circuit")
a.legend(frameon=False,fontsize=10,loc="upper left",bbox_to_anchor=(0,1.07))
a.text(3.5,114,"Impossible",color=orange)
a.text(4.98,106,"113%",color=orange)
rare=read("multi-rare")
b.loglog([100*(1-float(x["one_echo"])) for x in rare],
         [float(x["displacement_power"]) for x in rare],"-o",color=blue)
b.invert_xaxis()
b.set_xlabel("Nonquiet returns (%)")
b.set_ylabel("Mean squared displacement")
b.grid(alpha=.22)
b.text(.08,.8,"Better return,\nlarger fluctuations",transform=b.transAxes,color=blue)
fig.text(.055,.046,"Analytic tests in calibrated scan coordinates. The right panel increases the size of each random error as its probability falls.",color=gray,fontsize=10)
fig.savefig(ROOT/"multi.png",dpi=180)
