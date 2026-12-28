"""Read the saved tables and display finite-window and Fourier controls."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parent


def read(file):
    with (ROOT/file).open() as f:
        return list(csv.DictReader(f))


camera=[r for r in read('camera.csv') if r['density']=='gaussian'
        and int(r['half_width'])==1 and int(r['bins'])<=256]
p=read('precision.csv')[0]
bins=np.array([float(p['p'+str(i)]) for i in range(1,5)])

fig,ax=plt.subplots(1,3,figsize=(13.8,4.45))
blue,red,ink='#076568','#b74320','#344763'
for a in ax:
    a.spines[['top','right']].set_visible(False)
    a.grid(axis='y',color=ink,alpha=.15)
    a.set_axisbelow(True)
    a.tick_params(colors=ink)

x=np.linspace(-3.5,3.5,1401)
pdf=np.exp(-x*x/2)/np.sqrt(2*np.pi)
ax[0].fill_between(x,0,pdf,where=abs(x)>=1,color=red,alpha=.24)
ax[0].bar([-.75,-.25,.25,.75],bins/.5,width=.48,alpha=.72,color=blue)
ax[0].plot(x,pdf,color=ink,lw=1.8)
ax[0].text(0,.455,'68.27% in frame',ha='center',color=blue,weight='bold')
for s in (-1,1):
    ax[0].text(s*2.19,.244,'15.87%',ha='center',color=red,fontsize=10)
    ax[0].axvline(s,ls=':',color=ink,lw=.8)
ax[0].set(xlabel='Position in Gaussian widths',ylabel='Probability density',
          title='One frame and two missing tails',ylim=(0,.50),xlim=(-3.5,3.5))

n=[int(v['bins']) for v in camera]
ax[1].plot(n,[float(v['lower']) for v in camera],'o-',ms=5,color=blue,label='Guaranteed spread')
ax[1].axhline(float(camera[0]['limit']),ls='--',color=red,lw=1.6)
ax[1].axhline(.5,color=ink,lw=1.5)
ax[1].text(2,.503,'Actual  0.5000',color=ink,fontsize=10)
ax[1].text(2,.487,'Best at fixed frame  0.4839',color=red,fontsize=10)
ax[1].annotate('4 pixels  0.4679',(4.,float(camera[1]['lower'])),xytext=(7,.457),
               arrowprops={'arrowstyle':'-','color':blue},color=blue,fontsize=10)
ax[1].set(xscale='log',xlabel='Pixels inside the frame',ylabel='Spread in inverse widths',
          title='What finer pixels recover',ylim=(.434,.512),xlim=(1.7,310))
ax[1].set_xticks(n,[str(v) for v in n])
ax[1].minorticks_off()
ax[1].legend(loc='lower right',frameon=False,fontsize=9)

x=np.linspace(-4,4,801)
for std,color,label in [(.5,blue,'Flat phase'),(np.sqrt(.25+.7**2),red,'Curved phase')]:
    ax[2].plot(x,np.exp(-.5*(x/std)**2)/(np.sqrt(2*np.pi)*std),color=color,lw=2,
               label=f'{label}   {std:.3f}')
ax[2].set(title='Same image, different spectra',xlabel='Wave number in inverse widths',
          ylabel='Spectral density',ylim=(0,1.13),xlim=(-3.5,3.5))
ax[2].legend(frameon=False,fontsize=9,loc='upper center')
fig.subplots_adjust(left=.055,right=.985,bottom=.17,top=.855,wspace=.34)
fig.savefig(ROOT/'window.png',dpi=140,facecolor='white')
plt.close(fig)
