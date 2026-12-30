"""48E. Restoring an equal superposition at different enclosed areas."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.45),layout='constrained')
s=read("turnerase-spectrum")
a.scatter([float(r['area']) for r in s],[float(r['best']) for r in s],s=9,color=blue)
a.scatter([0,.5,1],[1,2/3,1],color=[green,orange,green],s=30,zorder=3)
a.annotate("2/3",(.5,2/3),(.47,.74),arrowprops=dict(arrowstyle='->',color=orange),color=orange)
a.annotate("Commuting shifts",(1.,1.),(.52,.966),color=green,arrowprops=dict(arrowstyle='->',color=green))
a.set(xlabel='Rectangle area in turns',ylabel='Best common return probability',ylim=(.645,1.03),xlim=(-.035,1.035))
a.set_title("Every pair alone can approach one",weight='bold',pad=12)
s=read("turnerase-data")
for q,c,label in [(1,green,"Full turn"),(3,blue,"Third turn"),(2,orange,"Half turn")]:
    rows=[r for r in s if int(r['q'])==q and float(r['shape'])==1 and float(r['width'])==.01
          and int(r['J'])==32 and float(r['n'])>0]
    b.semilogx([float(r['n']) for r in rows],[float(r['finite']) for r in rows],marker='o',color=c,label=label)
    b.axhline(float(rows[0]['cap']),ls=':',lw=1.2,color=c)
b.set(xlabel="Initial excitation per entangled mode",ylabel="Return with finite wave and squeezing",ylim=(.335,1.04))
b.set_title("One correction for three histories",weight='bold',pad=12)
b.legend(frameon=False,loc='lower right')
fig.savefig(ROOT/"turnerase.png",dpi=180)
