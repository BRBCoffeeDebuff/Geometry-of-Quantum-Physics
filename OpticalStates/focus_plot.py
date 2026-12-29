"""39C. Separate transfer from mode overlap and expose the odd phase."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,green,blue,gray,orange,ink
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.4,5.25))
fig.subplots_adjust(top=.72,bottom=.22,wspace=.28,left=.068,right=.97)
fig.text(.03,.91,"One step can leave the wave out of focus",fontsize=19,weight="bold")
fig.text(.031,.835,"The receiver gains momentum. Reassembling the same wave also requires its phases to agree.",color=gray)
main=[v for v in read('focus-data') if v['pulse']=='matched']
for key,col,mark,name in [('total',blue,'o','Any successful step'),('quadratic',green,'s','After quadratic correction'),
                            ('center',orange,'^','After central translation')]:
    v=[float(r[key]) for r in main]
    ax.plot(range(5),v,color=col,marker=mark,ls='--' if key=='total' else '-',lw=2,
            label=name,ms=6 if key=='total' else 4.5)
ax.set(xticks=range(5),xticklabels=['8','16','32','64','128'],ylim=(-.02,.68),
       xlabel="Inverse strength, longer pulses to the right",ylabel="Probability per launch")
ax.set_title("Which wave reaches the target?",fontsize=12,color=ink,weight='bold',pad=11)
ax.legend(loc='upper left',ncol=1,fontsize=9,labelspacing=.24,frameon=False)
data=[r for r in read('focus-phase') if r['pulse']=='matched' and float(r['g'])==1/128]
def diff(k):
    a=np.array([float(r[k]) for r in data])
    return (a-a[::-1])[48:]
q=np.array([float(v['q']) for v in data[48:]])
bx.plot(q,diff('pred'),lw=2,color=blue,label='Full limiting formula')
bx.scatter(q[::2],diff('relative')[::2],color=green,s=22,edgecolors='white',lw=.55,zorder=5,label='Computed at 1/128')
bx.plot(q,diff('pair'),lw=2,ls='--',color=orange,label='Two states alone')
bx.set(xlim=(0,.243),ylim=(-.012,.175),xticks=[0,.06,.12,.18,.24],
       xlabel="Offset from the center of the band",ylabel="Remaining phase difference (radians)")
bx.set_title("Compare opposite starting momenta",fontsize=12,color=ink,weight='bold',pad=11)
bx.legend(frameon=False,loc='upper left',fontsize=9)
fig.text(.03,.05,"Calculated for a band of width 1/2. The comparison on the right cancels all even phase terms after removing the known linear shift.",color=gray,fontsize=10.2)
fig.savefig(ROOT/'focus.png',dpi=180)
