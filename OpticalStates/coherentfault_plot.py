"""46P. Show why testing each path alone can miss a coherent exchange."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,gray,green
style(plt)
rows=read('coherentfault-data')
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.8))
q=[i for i in rows if float(i['theta'])>1]
d=[int(i['d']) for i in q]
for field,label,color in [('whole','Worst coherent input',orange),
                          ('calibration','Worst individual path',blue),
                          ('miss','Optical failure per trial',green)]:
    a.plot(d,[float(i[field]) for i in q],c=color,marker='o',lw=2.25,label=label)
a.set(xlabel='Optical paths',ylabel='Fraction or probability',ylim=(0.,1.08),xscale='log')
a.set_xticks([4,8,16,32,64],labels=[4,8,16,32,64],minor=False)
a.set_xticks([],minor=True)
a.legend(frameon=False,loc='center right',fontsize=9.5)
a.set_title("An entire wave goes to the wrong group",weight='bold',fontsize=11.7,loc='left')
q=[i for i in rows if int(i['d'])==16]
for field,label,color,mark in [('miss','Exchange, 25 binary patterns',blue,'o'),
                               ('complete','Exchange, all balanced patterns',orange,'+'),
                               ('spill_same_distance','One path spills',green,'s')]:
    b.loglog([float(i['whole']) for i in q],[float(i[field]) for i in q],
             lw=2 if mark!='+' else 0,marker=mark,ms=12 if mark=='+' else 6,
             markeredgewidth=2 if mark=='+' else 1,c=color,label=label)
b.axhline(.0002,color=gray,ls=':',lw=1.5)
b.text(.0012,.00024,"Example bias",color=gray,fontsize=9)
b.legend(loc='lower right',frameon=False,fontsize=9)
b.set(xlabel='Worst error in stored energy distribution',ylabel='Optical failure probability',
      ylim=(1.e-8,.45))
b.set_title("Smaller errors at 16 paths",weight='bold',fontsize=11.7,loc='left')
fig.tight_layout(pad=1.4,w_pad=2.)
fig.savefig(ROOT/"coherentfault.png",dpi=180)
