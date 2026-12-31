import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from common import style, ROOT, blue, orange, green, gray,read
style(plt)
D=read("noisyangle-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
s=np.linspace(0,2*np.pi,801)
A=np.pi/(3*.95)
a.axhspan(-.03,0,color='#f9e7dd')
a.plot(s*90/np.pi,(1+A*np.sin(s))/6,c=orange,lw=2.3,label='Required by Gaussian blur')
a.plot(s*90/np.pi,(1+A*(np.sin(s)+np.sin(3*s)/6))/6,c=blue,lw=2.5,label='Allowed with uniform blur')
a.axhline(0,c=gray,lw=.85)
a.set(xlabel="Angle received in degrees", ylabel="Reader probability for one pair",
      xlim=(0,180),ylim=(-.03,.42),xticks=[0,45,90,135,180],title='Equal contrast, different limits')
a.legend(frameon=False,fontsize=9,loc="upper right")
for kind,label,color,mark in [('ordinary','Use noisy angle directly',gray,'o'),('clip','Clip the Gaussian inverse',orange,'s'),('box','Correct the uniform blur',green,'D')]:
    selected=[d for d in D if float(d['parameter'])==.05 and d['reader']==kind and
              d['law']==('matched' if kind!='box' else 'box')]
    x=np.array([float(d['x'])%(2*np.pi) for d in selected])
    y=np.array([float(d['achieved'])-float(d['target']) for d in selected])
    b.scatter(x*90/np.pi,y*100,c=color,marker=mark,label=label,s=29)
b.axhline(0,c=gray,lw=.8,zorder=-1)
b.set(xlim=(-3,183),ylim=(-3.6,5.2),xticks=[0,45,90,135,180],ylabel='Error in percentage points',
      xlabel='True mixer angle in degrees',title='Test angles after adding noise')
b.legend(frameon=False,fontsize=9,loc='upper left')
fig.savefig(ROOT/'noisyangle.png',dpi=180)
