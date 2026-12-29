"""39F. Put the two competing source classes on the same axes."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange
style(plt)
def data(label,key):
    return np.array([float(r[key]) for r in read('poisson-'+label) if float(r['g'])==1/128])
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.3,5.45))
fig.subplots_adjust(top=.72,bottom=.23,wspace=.27,left=.068,right=.974)
fig.text(.027,.91,"The same receiver can respond to ordinary laser light",fontsize=18,weight="bold")
fig.text(.029,.836,"Subtract the fraction of bright flags from the fraction of receiver hits. A positive result alone can misidentify the source.",color=gray)
x=data("profiles","mean")
y=data("profiles","low")
ax.plot(x,data("profiles","safe"),color=green,lw=2,ls="--",label="Conservative bound")
ax.plot(x,y,lw=2.5,color=blue,label="Coherent pulse")
ax.axhline(.25,color=orange,ls=':',lw=1.8)
ax.text(2.66,.268,"Earlier cut",color=orange,fontsize=10)
ax.set(xlim=(0,4),ylim=(0,.52),xlabel="Mean number in a coherent pulse",ylabel="Hit rate minus bright-flag rate")
ax.set_title("Vary the laser intensity",color=ink,weight="bold",pad=11,fontsize=12)
ax.legend(frameon=False,fontsize=9,loc="upper right")
ax.scatter([1],[y[50]],s=49,edgecolors="white",color=blue,zorder=4)
ax.text(.28,.33,"31.51%",color=blue,fontsize=10,weight='bold')
n=data('data','n')[:6]
hits=data('data','hit')[:6]
bx.bar(n,hits,width=.6,color=[gray,green,green,blue,blue,blue])
bx.scatter(n,(n>=3).astype(float),s=85,marker='_',lw=3,color=orange,zorder=4)
bx.text(.08,.94,"Bars show hits",fontsize=10,color=green)
bx.text(2.85,1.055,"Monitor flag",color=orange,fontsize=10)
bx.set(xticks=n,ylim=(-.03,1.155),xlabel="Exact input photon number",ylabel="Probability")
bx.set_title("Why only one and two add contrast",color=ink,weight="bold",pad=11,fontsize=12)
fig.text(.03,.055,"Calculated at strength 1/128. One incident photon gives 49.10% contrast. A monitor flag offsets any hit at three photons or above.",color=gray,fontsize=10.2)
fig.savefig(ROOT/'poisson.png',dpi=180)
