"""46I. A signal shared by two very different absorbers."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,gray,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.6))
r=read("splitloss-data")
x=[float(i['share']) for i in r]
for key,lab,col,ls in [('flag','Lamp lights',blue,'-'),('optical','Excitation emerges',gray,'--'),
                       ('local','Meter gains one',green,'-'),('other','Other sink gains one',orange,':')]:
    a.plot(x,100*np.array([float(i[key]) for i in r]),label=lab,c=col,lw=2.4,ls=ls)
a.scatter([.2,.8],[14,56],s=50,zorder=5,c=green)
a.set(xlim=(0,1),ylim=(0,102),xlabel='Share of loss routed to the meter',ylabel='Probability per launch (%)')
a.legend(ncol=2,frameon=False,fontsize=9.5,loc='upper center',columnspacing=1)
a.set_title("One excitation enters",fontsize=12,loc="left",weight="bold")
for k,(s,col) in enumerate([(.2,orange),(.8,green)]):
    vals=[100*float(i['prob']) for i in read("splitloss-local") if float(i["share"])==s and int(i["n"])==3]
    bars=b.bar(np.arange(4)+.19*(2*k-1),vals,.36,color=col,label=f"{100*s:.0f}% of loss to meter")
    b.bar_label(bars,fmt='%.1f',fontsize=9,padding=3)
b.set(xticks=range(4),xlabel='Excitations gained by the meter',ylabel='Probability per launch (%)',ylim=(0,76))
b.set_title("Three excitations enter",fontsize=12,loc="left",weight="bold")
b.legend(frameon=False,fontsize=10)
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"splitloss.png",dpi=180)
