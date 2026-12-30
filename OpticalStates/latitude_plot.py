"""48H. The phase responds to imbalance, not simply the nominal mixer area."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.4),layout='constrained')
s=read("latitude-scan")
for n,c in [(16,orange),(256,blue),(4096,green)]:
    v=[r for r in s if int(r['N'])==n]
    a.plot([float(r['z']) for r in v],[float(r['bright']) for r in v],color=c,label=f'N = {n}',lw=2)
a.plot([float(r['z']) for r in v],[float(r['local']) for r in v],color=ink,ls='--',label="Large N")
a.set(xlabel='Initial imbalance (store minus receiver) / total',ylabel='Bright probability in the order test',
      xlim=(-1,1),ylim=(-.035,1.035))
a.set_title("Swap the order of two small turns",weight='bold',pad=10)
a.legend(frameon=False,fontsize=9,loc='lower center')
labels=['50 / 50','⅔ / ⅓','75 / 25','100 / 0','Tagged\nmixture']
b.bar(range(5),[1,6,4,2,2],color=[blue,blue,orange,blue,green],width=.68)
b.set_xticks(range(5),labels)
b.set_ylabel('Least coherent dimension in the limit')
b.set_xlabel('Store / receiver fractions or percentages')
b.set_title("The same mean can need less memory",weight='bold',pad=10)
b.text(3.14,5.5,'Same mean\\nas 75 / 25',ha='center',color=green,fontsize=10)
b.annotate('',xy=(4,2.15),xytext=(3.54,5.27),arrowprops=dict(arrowstyle='->',color=green))
b.set_ylim(0,6.65)
fig.savefig(ROOT/"latitude.png",dpi=180)
