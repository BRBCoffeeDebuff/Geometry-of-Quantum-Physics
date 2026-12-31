"""Separating high single-count rates from single-mode purity."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.6,4.7))
fig.subplots_adjust(left=.064,right=.97,top=.74,bottom=.17,wspace=.28)
fig.text(.064,.90,"One count does not guarantee one repeatable wave",weight="bold",size=17)
fig.text(.064,.822,"The slow waves are left unread. Each launch starts with one extra electron above an otherwise filled edge.",color=gray)
r=read("purity-data")
x=np.array([int(v["K"]) for v in r])
for key,c,label in (("count_max",blue,"Most singles"),("pure_max",orange,"Most singles at purity 1")):
    a.semilogx(x,[float(v[key]) for v in r],"o-",color=c,lw=2,ms=4.5,label=label)
a.text(64,.862,"82.85% limit",color=blue,weight="bold")
a.text(64,.56,"52.76% limit",color=orange,weight="bold")
a.set(xlabel="First resolved harmonic  K",ylabel="Single probability per launch",ylim=(.42,.95))
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
a.legend(frameon=False,loc="center right",fontsize=10)
b.semilogx(x,[float(v["count_purity"]) for v in r],"o-",lw=2.2,color=blue,ms=5)
b.axhline(1,c=orange,lw=2.3)
b.text(3,.86,"Pure design",color=orange,weight="bold")
b.text(22,.53,"At maximum count rate,\nthe residual wave carries\nfrequency information.",color=blue)
b.set(xlabel="First resolved harmonic  K",ylabel="Purity within resolved singles",ylim=(-.035,1.075))
fig.savefig(ROOT/"purity.png",dpi=180)
