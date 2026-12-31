"""42Y. Timing and precision for a small echo."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,ink,blue,orange,gray,green

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.8))
fig.subplots_adjust(left=.081,right=.977,bottom=.18,top=.754,wspace=.31)
fig.text(.043,.91,"Finer spectral structure moves the strongest echo later",fontsize=17,color=ink,weight="bold")
data=read("echotail-data")
n=np.array([int(z["n"]) for z in data])
for name,label,col in [("peak","Best on delay grid",orange),("fixed","At three half-widths",blue)]:
    ax.loglog(n,[float(z[name]) for z in data],lw=2,marker="o",ms=5,label=label,color=col)
ax.set_xlabel("Oscillations per octave")
ax.set_ylabel("Largest shift as width varies")
ax.legend(frameon=False,loc="lower left",fontsize=9.6)
ax.set_title("The spectral modulation stays at 80%",fontsize=11.5,pad=10)
r=read("echotail-delay")
for i,col in [(1,gray),(4,green),(64,orange)]:
    rows=[z for z in r if int(z["n"])==i]
    ay.plot([float(z["d_over_q"]) for z in rows],[float(z["scaled"]) for z in rows],color=col,
            label=f"{i} per octave",lw=2,ls="--" if i==4 else "-")
u=np.linspace(.3,1.65,360)
ay.plot(u,2*.8/np.log(2)*np.sqrt(np.pi/2)*(1-np.cos(1/u))**2*u**2,lw=1.8,ls=":",color=ink,label="Limit")
ay.set_xlim(.3,1.65)
ay.set_ylim(0,1.65)
ay.set_xlabel(r"Delay in half-widths divided by $q_n$")
ay.set_ylabel(r"Largest shift times $\sqrt{q_n}$")
ay.set_title("Rescaling reveals a common curve",fontsize=11.5,pad=10)
ay.legend(frameon=False,loc="upper right",fontsize=9.5)
fig.savefig(ROOT/"echotail.png",dpi=180)
