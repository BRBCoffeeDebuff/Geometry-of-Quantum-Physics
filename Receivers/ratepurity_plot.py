"""A finite-rate witness degrades gracefully away from the optimum."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,4.9))
fig.subplots_adjust(left=.076,right=.966,top=.734,bottom=.178,wspace=.32)
fig.text(.076,.907,"A high single rate limits the purity of the visible wave",weight="bold",size=17)
fig.text(.076,.82,"First resolved harmonic 64  •  one extra electron, arbitrary orbital or mixture  •  no additional vacancies",color=gray)
r=[v for v in read("ratepurity-data") if int(v["K"])==64 and float(v["p"])>=.78]
x=np.array([float(v["p"]) for v in r])
for ax,key,c,label,y in [(a,"purity_cap",blue,"Upper bound on purity",.59123),
                          (b,"coincidence_floor",orange,"Lower bound on coincidences per pair",.11131)]:
    z=np.array([float(v[key]) for v in r])
    ax.plot(x,z,c=c,lw=2.4)
    ax.fill_between(x,z,0 if ax==a else .3,color=c,alpha=.085)
    ax.axvline(.82,c=gray,lw=1,ls=":")
    ax.scatter([.82],[y],color=c,s=56,edgecolors="white",zorder=4)
    ax.set(xlabel="One resolved quantum per launch",ylabel=label,xlim=(.78,.83),
           ylim=(0,1.05 if ax==a else .30))
    ax.xaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.annotate("Below 59.13%" if ax==a else "At least 11.13%",(.82,y),
                xytext=(.786,.42 if ax==a else .18),arrowprops=dict(arrowstyle="->",color=c),
                color=c,weight="bold")
a.text(.785,.105,"Allowed by the bound",color=gray)
b.text(.785,.262,"Independent copies, 90% efficiency",color=gray,fontsize=10)
fig.savefig(ROOT/"ratepurity.png",dpi=180)
