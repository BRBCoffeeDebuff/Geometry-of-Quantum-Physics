"""47G. The price of counting common noise as independent evidence."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,ROOT,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.7))
d=read("onenote-data")
def line(ax,model,key,color,label,scale=1):
    p=[r for r in d if r['design']==model]
    ax.plot([int(r['n']) for r in p],[float(r[key])*scale for r in p],'.-',lw=2.3,
            c=color,label=label)
line(a,'limit','V',green,'Largest possible for this Gaussian model')
line(a,'fixed','V',blue,'Chosen fixed contrast')
line(a,'fixed','contaminated',orange,'With 1% thermal mixing before writing')
line(b,'fixed','local',gray,'One receiver',100)
line(b,'fixed','pooled',blue,'All receivers together',100)
line(b,'fixed','wrong_independent',orange,'If their errors were independent',100)
a.set_ylabel("Visibility")
b.set_ylabel("Wrong signs per hundred trials")
a.set_title("One squeezed mode can preserve contrast",loc="left",weight='bold',fontsize=11.6)
b.set_title("Extra readers can repeat the same errors",loc="left",weight='bold',fontsize=11.6)
for ax in a,b:
    ax.set_xscale('log',base=2)
    ax.set_xticks(2**np.arange(1,9),[str(2**n) for n in range(1,9)])
    ax.set_xlabel("Number of receivers")
    ax.legend(frameon=False,fontsize=9.5,loc='center right')
a.set_ylim(-.02,.65)
b.set_ylim(-.55,17)
fig.tight_layout(pad=1.35)
fig.savefig(ROOT/"onenote.png",dpi=180)
