"""48F. A coherent residue and the cost of area drift."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.3),layout='constrained')
y=[float(r['r256']) for r in read("turnmemory-control") if r["q"]=="2"]
bars=a.bar([0,1,2],[y[3],y[1],y[0]],width=.6,color=[gray,orange,green])
a.bar_label(bars,fmt='%.3f',padding=4)
a.set_xticks([0,1,2],['Idle','Dephased','Coherent'])
a.axhline(2/3,color=blue,ls='--',lw=1.5)
a.text(-.37,.695,'Classical ceiling',color=blue,fontsize=10)
a.set(ylabel='All-start return probability',ylim=(0,1.08),xlabel="Treatment of the retained qubit")
a.set_title("Half a turn, one qubit",pad=10,weight='bold')
data=[r for r in read("turnmemory-data") if r["q"]=="2" and float(r["width"])==.04]
for styleidx,color,label in [(0,green,'Exact half turn'),(1,blue,'+0.010 radians'),(3,orange,'+0.044 radians')]:
    s=data[styleidx::4]
    b.plot([2*int(r['j'])+1 for r in s],[float(r['return_prob']) for r in s],lw=1.8,marker='o',label=label,color=color)
b.set_xscale('log')
b.set_xticks([5,17,65,257],['5','17','65','257'])
b.set(xlabel='Number of peaks in the prepared wave',ylabel='Return probability',ylim=(.46,1))
b.set_title("A longer wave magnifies a phase error",weight='bold',pad=10)
b.legend(frameon=False,loc='lower left',fontsize=9)
fig.savefig(ROOT/"turnmemory.png",dpi=180)
