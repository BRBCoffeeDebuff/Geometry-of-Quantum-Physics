"""The mean stays fixed while a bounded score and the variance change."""
import numpy as np
import matplotlib.pyplot as plt
from common import style, ROOT, read, blue, orange, gray, green, ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5))
fig.subplots_adjust(left=.09,right=.961,top=.73,bottom=.215,wspace=.34)
fig.text(.046,.91,"Same average energy, different readings",size=18,weight="bold")
fig.text(.046,.83,"Both energy rules give mean 1 on the first excited wave pattern. The alternative permits a long tail of rare readings.",size=11)
a.set_title("First excited pattern",loc="left",size=12)
r=[v for v in read('forms-spectrum') if v['K']=='256' and float(v['energy'])<6]
e=[float(v["energy"]) for v in r]
p=[100*float(v["weight_on_one"]) for v in r]
a.vlines([1],0,100,lw=3,color=blue)
a.scatter([1],[100],s=40,color=blue,label="Usual energy")
a.vlines(e,0,p,lw=3,color=orange)
a.scatter(e,p,s=40,color=orange,label="Alternative at 256 levels")
a.set_xlim(0,6)
a.set_ylim(-2,108)
a.set_ylabel("Probability of the reading (%)")
a.set_xlabel("Energy in calibrated units")
a.legend(loc="upper right",frameon=False,fontsize=10)
b.set_title("Effect of increasing the calculation size",loc="left",size=12)
r=[v for v in read("forms-grid") if v['s']=='1' and v['mu']=='1']
x=np.array([int(v['K']) for v in r])
b.plot(x,[float(v['variance_one']) for v in r],'-o',color=orange,label='Variance of alternative')
b.plot(x,[float(v['mean_one']) for v in r],'-o',color=green,label='Mean of alternative')
b.set_xlabel("Number patterns included, plus one extra direction")
b.set_xticks([2,64,128,192,256])
b.set_ylabel("Mean or variance in fixed units")
b.set_ylim(-14,275)
b.legend(loc='upper left',frameon=False,fontsize=10)
fig.text(.046,.04,"The usual rule puts all the weight at 1. Only the first six alternative peaks are shown. The variance diverges in the limit.",color=gray,size=10)
fig.savefig(ROOT/"forms.png",dpi=180)
