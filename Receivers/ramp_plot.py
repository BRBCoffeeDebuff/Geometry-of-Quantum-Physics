"""The two-rate test with an imperfect collection profile."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,4.85))
fig.subplots_adjust(left=.069,right=.963,top=.74,bottom=.18,wspace=.29)
fig.text(.069,.91,"The interference test tolerates a gradual cutoff",weight="bold",size=17)
fig.text(.069,.825,"Independent vacuum loss at each frequency  •  every pair is counted  •  90% efficiency after interference",color=gray)
j=np.arange(35,106)
a.plot(j,np.clip((j-60)/8,0,1),c=blue,lw=2.5)
a.scatter([40,100],[.02,.95],marker="x",color=orange,s=65,zorder=4)
a.text(44,.82,"Nominal\ncollection",color=blue,ha="left")
a.text(74,.38,"Two altered modes\nuse up an error\nbudget of .001",color=orange)
a.set(xlabel="Harmonic",ylabel="Collection probability",ylim=(-.05,1.075))
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
r=read("ramp-data")
for delta,c in [(0.,blue),(.001,green),(.003,orange),(.01,gray)]:
    s=[v for v in r if float(v["D"])==delta]
    b.plot([float(v["p"]) for v in s],[float(v["coincidence"]) for v in s],color=c,lw=2.25,
           label="D = "+str(delta),ls="--" if delta==.01 else "-")
b.set(xlim=(.79,.829),ylim=(-.008,.3),xlabel="Single reports per launch",ylabel="Coincidence floor per attempted pair")
b.scatter([.82],[.09685],c=green,edgecolors="white",s=46,zorder=4)
b.xaxis.set_major_formatter(PercentFormatter(1,decimals=0))
b.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
b.legend(frameon=False,fontsize=10)
fig.savefig(ROOT/"ramp.png",dpi=180)
