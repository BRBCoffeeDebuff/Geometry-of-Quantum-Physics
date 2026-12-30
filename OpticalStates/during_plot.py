"""46Q. Coincident endpoint data and a genuine order effect."""
import matplotlib.pyplot as plt
from common import ROOT,read,style,gray,blue,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.55))
a.step([0,.1,1],[1,0,0],where='post',lw=2.8,c=blue,label="Visit early")
a.step([0,.9,1],[0,1,1],where='post',lw=2.5,c=orange,ls='--',label="Visit late")
a.plot([0,1],[.1,.1],c=green,lw=2.7,label="Hold a steady 10%")
a.set(xlim=(-.02,1.02),ylim=(-.055,1.1),xlabel='Fraction of the controlled interval',
      ylabel='Energy fraction at the other receiver')
a.text(.5,.8,'Every trace gives the same\n2.45% optical failure rate',ha='center',
       fontsize=11,weight='bold')
a.legend(frameon=False,loc='center',bbox_to_anchor=(.5,.44),fontsize=10)
a.set_title('What a uniform delay can miss',loc='left',weight='bold',fontsize=12)
r=next(t for t in read('during-order') if t['kind']=='arc' and t['order']=='direct'
       and t['d']=='2' and t['row']=='0')
q=[100*float(r[k]) for k in ('miss','average_prediction','reversal_miss')]
b.bar([0,1,2],q,width=.58,color=[blue,gray,orange])
b.set_xticks([0,1,2],labels=['Forward\norder','Ignore\norder','Reverse\norder'])
for i,x in enumerate(q):
    b.text(i,x+.75,f"{x:.2f}%",ha='center',weight='bold')
b.set(ylabel="Optical failure rate (%)",ylim=(0,27))
b.set_title("When the delay and motion interfere",loc='left',weight='bold',fontsize=12)
fig.tight_layout(pad=1.3,w_pad=2.4)
fig.savefig(ROOT/"during.png",dpi=180)
