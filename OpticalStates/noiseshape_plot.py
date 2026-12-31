import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read, ROOT, style, blue, orange, gray, green
style(plt)
data=read("noiseshape-data")
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4.3),layout='constrained',gridspec_kw=dict(width_ratios=[1.22,1,1]))
pairs=['12','13','14','23','24','34']
for i,(label,values,color) in enumerate([('Random wave',[1/6,2/3,1/6],blue),('Diluted counts',[0,1,0],orange)]):
    a.bar(np.arange(6)+(i-.5)*.36,[1/6]*6,width=.36,color=color,label=label)
    b.bar(np.arange(3)+(i-.5)*.36,values,width=.36,color=color)
a.set(title="Exactly the same six records",xticks=np.arange(6),xticklabels=pairs,
      xlabel="Which two meters read high?",ylabel="Probability",ylim=(0,.265))
a.legend(loc='upper center',frameon=False,fontsize=9)
b.set(title="Rotate to an occupied axis",xticks=np.arange(3),xticklabels=["0","1","2"],
      xlabel="Reading on one meter",ylim=(0,1.05),ylabel="Probability")
for label,color,x in [('one',orange,0),('two',green,1),('five',green,2)]:
    y=max(float(r['cov_error']) for r in data if r['setting']==label)
    c.scatter(x,y,c=color,s=60)
    c.text(x,y*2.9,f'{y:.1e}',ha='center',fontsize=9)
c.axhline(1e-9,ls="--",color=gray,lw=1)
c.text(.8,4e-9,'Tolerance',color=gray,fontsize=9)
c.set(title="Predict new settings",yscale="log",ylim=(1e-17,2e1),xlim=(-.5,2.5),
      xticks=[0,1,2],xticklabels=['Once','Twice','Once'],ylabel="Worst covariance error")
c.set_xlabel("4 ports          4 ports          5 ports",fontsize=10)
fig.savefig(ROOT/"noiseshape.png",dpi=180)
