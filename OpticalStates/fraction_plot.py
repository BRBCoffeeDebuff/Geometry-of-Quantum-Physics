"""Where the endpoints and an interior share live."""
from common import read,style,ROOT,ink,gray,orange,blue,green
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.95),gridspec_kw={"width_ratios":[1.,1.04]})
fig.subplots_adjust(left=.07,right=.965,bottom=.17,top=.755,wspace=.30)
fig.text(.045,.905,"Can a wave divide exactly 60 / 40?",weight="bold",fontsize=18,color=ink)
X,Y=np.meshgrid(np.linspace(.001,2,600),np.linspace(.001,2,600))
S=X+Y
Z=np.where((S>=1)&(S<=2),np.exp(-.5*((Y/S-.4)/.02)**2)/S,np.nan)
cm=LinearSegmentedColormap.from_list("paper",["#eaf3f8","#88c5c7","#067363"])
a.imshow(Z,origin='lower',extent=(0,2,0,2),cmap=cm,vmin=0,vmax=.85,interpolation='bilinear',aspect='auto')
a.plot([.6,1.2],[.4,.8],ls=(0,(4,3)),lw=1.65,color=orange)
a.plot([0,0],[1,2],lw=5,color=blue,solid_capstyle='butt')
a.plot([1,2],[0,0],lw=5,color=blue,solid_capstyle='butt')
a.text(.075,1.63,"All stored",weight='bold',color=blue)
a.annotate("40% stored",xy=(.97,.65),xytext=(.6,1.18),ha='left',color=orange,weight="bold",
           arrowprops=dict(arrowstyle="->",color=orange))
a.text(1.48,.095,"All escapes",color=blue,weight='bold')
a.set(xlim=(-.08,2.08),ylim=(-.08,2.08),xlabel="Energy that escapes",ylabel="Energy stored")
d=read("fraction-curve")
for s,co in zip([.001,.005,.02],[green,blue,orange]):
    pts=[r for r in d if float(r['s'])==s]
    b.semilogx([float(r['width']) for r in pts],[float(r["inside"]) for r in pts],
               color=co,lw=2.4,label=f"Width {s:g}")
b.axvline(.01,ls=":",color=gray)
b.scatter([.01],[.3829249],s=44,color=orange,zorder=4)
b.set(xlim=(.0001,.1),ylim=(0,1.06),xlabel="Allowed error in the fraction",ylabel="Probability of passing")
b.legend(loc='upper left',frameon=False,fontsize=10)
for ax,tit in [(a,"A thin band has area. A line has none."),(b,"A narrow band can look exact")]:
    ax.set_title(tit,pad=14,color=ink,fontsize=12.4,weight='bold')
fig.savefig(ROOT/"fraction.png",dpi=180)
