"""48Q. Equal timing-class histograms, different incident number laws."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green,ink
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.7),layout="constrained")
laws=np.zeros((2,5))
for r in read('parityfour-input'):
    if r['M']!='3':continue
    x=int(r['weight'])
    laws[int(x<0),int(r['n'])]+=abs(x)/int(r['denominator'])
for j,c,lab in [(0,blue,'A'),(1,green,'B')]:
    bars=a.bar(np.arange(5)+.18*(2*j-1),100*laws[j],width=.36,color=c,label=lab)
    a.bar_label(bars,fmt='%.1f',padding=3,fontsize=9,color=c)
a.set(ylim=(0,59),ylabel='Launches (%)',xlabel="Incoming photons",xticks=range(5))
a.set_title('Different inputs across three times',weight='bold',pad=12)
a.legend(frameon=False,ncols=2)
P=np.full((5,5),np.nan)
for r in read('parityfour-data'):
    if r['M']=='3':
        P[int(r['even']),int(r['odd'])]=100*float(r['prob'])
b.imshow(P,cmap='Blues',aspect='auto',origin='lower')
for y,x in zip(*np.where(~np.isnan(P))):
    b.text(x,y,f'{P[y,x]:.2f}',ha='center',va='center',fontsize=10,
           color='white' if P[y,x]>np.nanmax(P)*.56 else ink)
b.set(xticks=range(5),yticks=range(5),ylabel="Even arrivals",xlabel="Odd arrivals")
b.set_title('Identical exit frequencies (%)',weight='bold',pad=12)
fig.savefig(ROOT/"parityfour.png",dpi=180)
