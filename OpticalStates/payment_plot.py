"""38L. Same signal probability and minimum energy, different populations."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.9),layout="constrained")
c=read('payment-bounds')[:3]
x=np.arange(3)
bottom=np.zeros(3)
for key,color,label in [('signal_zero',gray,'Zero'),('signal_one',blue,'One'),
                        ('signal_multi',orange,'Two or more')]:
    p=np.array([100*float(row[key])/float(row['signal']) for row in c])
    a.bar(x,p,width=.63,bottom=bottom,color=color,label=label)
    for i,height in enumerate(p):
        if height>8:
            a.text(i,bottom[i]+height/2,f'{height:.1f}%',ha='center',va='center',color='white')
    bottom+=p
a.set(ylim=(0,114),ylabel='Fraction of signals (%)')
a.set_xticks(x,['Linear probe','Even update','Odd update'])
a.legend(loc='upper center',ncols=3,frameon=False,fontsize=10)
a.set_title("Outgoing excitations after a signal",loc="left",pad=12)
data=read('payment-phase')
d,p=[np.array([float(r[k]) for r in data]) for k in ('degrees','one_if_signal')]
b.plot(d,p*100,c=green,lw=2.6)
b.axhline(100,c=gray,ls='--')
b.text(180,104,'One on every signal',ha='center',c=gray)
b.scatter(180,100*p[90],color=orange,zorder=3)
b.text(180,81,'96.60% ceiling',ha='center',c=orange)
b.text(180,32,'Fixed signal rate\nFixed mean occupation',ha='center',c=green)
b.set_xticks([0,90,180,270,360])
b.set(xlabel="Relative phase across zero (degrees)",
      ylabel="One excitation given a signal (%)",ylim=(-4,113))
b.set_title('Changing only a phase',loc='left',pad=12)
fig.savefig(ROOT/'payment.png',dpi=180)
