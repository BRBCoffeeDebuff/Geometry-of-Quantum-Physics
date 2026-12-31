"""46S. Where a receiver hides its phase error."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,gray,orange,green
from selfreference import q,b
style(plt)
fig,(a,p)=plt.subplots(1,2,figsize=(11.9,4.65))
x=np.linspace(0,2.2,301)
t=q*x
a.plot(x,x,c=gray,ls=":",lw=2,label="Energy")
a.plot(x,(1-np.cos(t)+b*np.sin(t))/q,c=blue,lw=2.5,label="Bound for intended path")
a.plot(x,(b*(1-np.cos(t))-np.sin(t))/q,c=orange,lw=2.5,label="Bound for other path")
a.scatter([0,1],[0,1],s=45,c=blue,zorder=4)
a.set(xlabel="Local energy in units of the target",ylabel="Energy or lower bound",xlim=(0,2.2))
a.set_title("Two lower bounds add to one",loc="left",weight="bold",fontsize=11.7)
a.legend(loc='upper left',frameon=False,fontsize=9)
rows=read('selfreference-data')[:-4]
for aligned,key,label,c in [('1','measured','Hidden responses aligned',orange),
                            ('1','bypass','Extra reference arm',blue),
                            ('0','measured','Alignment removed',green)]:
    q1=[r for r in rows if r['aligned']==aligned]
    p.loglog([float(i['deviation']) for i in q1],[float(i[key]) for i in q1],
             c=c,lw=2.4,label=label)
p.axhline(.0002,color=gray,ls=":",lw=1.5)
p.text(.0012,.00031,'Example bias',color=gray,fontsize=9)
p.set(xlabel="Mean absolute error at intended receiver",ylabel="Optical failure probability")
p.legend(frameon=False,loc="lower right",fontsize=9)
p.set_title("The same energy law can be hard to see",loc="left",weight="bold",fontsize=11.7)
fig.tight_layout(pad=1.3,w_pad=2.1)
fig.savefig(ROOT/"selfreference.png",dpi=180)
