"""47H. Test depth with variances, and fool a Gaussian visibility shortcut."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,ROOT,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.7))
rows=read('depth-data')
x=np.arange(1,17)
a.plot(x,[float(r['p']) for r in rows],'o-',c=blue,lw=2,ms=4,label="Sharp bound on variance")
a.plot(x,[float(r['coarse']) for r in rows],'--',c=gray,label="Using just the signal direction")
a.axhline(.125,c=orange,lw=2,label="Prepared example")
a.set_xticks([1,3,5,6,8,10,12,14,16])
a.set(xlabel="Largest allowed entangled group",ylabel="Collective variance relative to vacuum",ylim=(0,.53))
a.set_title("Groups of five cannot reach this line",weight="bold",loc="left",fontsize=11.8)
d=read("depth-number")
for key,c,l in [('V',green,'Shared oscillator number'),('gaussian_bound',blue,'Gaussian separability limit'),
                ('gaussian_product',gray,'Independent thermal modes')]:
    b.semilogy([float(r["power"]) for r in d],[float(r[key]) for r in d],lw=2.2,c=c,label=l)
b.scatter([4],[float(d[200]['V'])],c=green,zorder=5)
b.set(xlabel="Squared displacement difference per receiver",ylabel="Visibility",ylim=(1.e-5,1.5),xlim=(0,6))
b.set_title("A separable state fools the fringe test",weight="bold",loc="left",fontsize=11.8)
a.legend(loc='upper right',fontsize=9.2,frameon=False)
b.legend(loc="lower left",fontsize=9.2,frameon=False)
fig.tight_layout(pad=1.5)
fig.savefig(ROOT/"depth.png",dpi=180)
