"""48R. Equal exit histories, different joint numbers."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,green,gray
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.55),layout="constrained")
hist=read('fullclock-data')
p=np.sort([100*float(r['probability']) for r in hist if int(r['num'])])[::-1]
a.plot(np.arange(1,len(p)+1),p,color=blue,lw=3,label="A")
a.plot(np.arange(1,len(p)+1),p,color=green,ls='',marker="o",ms=4,mfc='white',label="B")
a.set_yscale('log')
a.text(.96,.73,'17 further records have\nzero probability for both',transform=a.transAxes,ha='right',fontsize=10,color=gray)
a.set(xlabel='Arrival record, sorted by probability',ylabel='Launches (%)')
a.set_title('One exit, every arrival time',weight='bold',pad=10)
a.legend(frameon=False)
t=read("fullclock-both")
for j,c,s in [(0,blue,"A"),(1,green,"B")]:
    vals=[100*float(r['prob']) for r in t if r['source']==s and r['eff']=='0.9']
    bars=b.bar(np.arange(5)+.175*(2*j-1),vals,width=.35,color=c,label=s)
    b.bar_label(bars,fmt='%.1f',fontsize=9,padding=3,color=c)
b.set(xticks=range(5),xlabel="Combined number detected",ylabel="Launches (%)",ylim=(0,46))
b.set_title('Both exits, 90% efficiency',weight='bold',pad=10)
b.legend(frameon=False,ncols=2,loc='upper left')
fig.savefig(ROOT/"fullclock.png",dpi=180)
