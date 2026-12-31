import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from common import style, read, ROOT, blue, green, orange, gray
style(plt)
D=[r for r in read('fouronly-data') if r['pair']=='12' and float(r['t'])==.1 and int(r['index'])<49]
def x(k):
    return np.array([float(r[k]) for r in D])
theta=x('theta')*180/np.pi
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.4),layout='constrained')
a.plot(theta,100*x('double_i'),color=blue,lw=2.6,label='First meter reads two')
a.plot(theta,100*x('double_j'),color=orange,lw=2.6,label='Second meter reads two')
a.plot(theta,100*x('half'),color=gray,lw=1.8,ls='--',label='Both read one half')
a.set(xlabel='Rotation angle in degrees',ylabel='Probability (%)',title='A partial model with axis variance 0.10')
a.legend(frameon=False,fontsize=9,loc='upper left')
a.set(ylim=(-.3,9.1),xticks=[-45,-30,-15,0,15,30,45])
t=np.linspace(0,.25,101)
b.plot(t,100*t/(2*np.sqrt(3)),c=green,lw=2.8)
b.scatter([.1],[100*.1/(2*np.sqrt(3))],color=blue,s=35)
b.annotate('2.89% at variance 0.10',(.1,2.887),(.015,5.6),arrowprops=dict(arrowstyle='->',color=gray),fontsize=10)
b.set(xlabel='Variance on a principal occupied axis',ylabel='Double reading at bright exit (%)',title='Required by the full model at 45 degrees',xlim=(0,.25),ylim=(-.3,7.7))
fig.savefig(ROOT/'fouronly.png',dpi=180)
