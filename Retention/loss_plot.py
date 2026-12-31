"""Unequal lengths, limiting chord and first-slot calibration."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray,ink
from loss import example,LENGTHS

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(12,6.2),gridspec_kw={"width_ratios":(1,1.1)})
fig.subplots_adjust(left=.055,right=.955,top=.725,bottom=.235,wspace=.30)
fig.text(.038,.92,"How much phase can survive unequal losses?",size=16,weight="bold")
fig.text(.038,.845,"Four slots transmit 36%, 49%, 64% and 81%. The shortest weighted sum bounds the return of every input.",color=gray)
v = example(LENGTHS,.45).flatten()
v *= np.exp(-1j*np.angle(v[-1]))
t = v[1]-v[0]
u = v[0]-t*np.real(v[0]*np.conj(t))/abs(t)**2
def arrow(z,col,lw):
    a.annotate("",(z.real,z.imag),(0.,0.),arrowprops=dict(arrowstyle="-|>",lw=lw,color=col,shrinkA=0,shrinkB=0))
a.fill([v[0].real,v[1].real,.90],[v[0].imag,v[1].imag,0.],color="#e4eef6")
a.plot(v[:2].real,v[:2].imag,ls="--",color=gray,lw=1.5)
for j,z in enumerate(v[:2]):
    arrow(z,blue,2.2)
    a.text(z.real+.014,z.imag+(.009 if not j else -.015),f"Slot {j+1}  ·  {abs(z):.1f}",size=10,color=blue)
arrow(v[3],ink,2.1)
a.scatter(.8,0,s=27,color=ink)
a.text(.72,-.105,"Slots 3 and 4",size=9.6)
a.text(.76,-.16,"0.8 and 0.9",size=9.6)
arrow(u,orange,2.6)
a.scatter(u.real,u.imag,s=35,color=orange,zorder=4)
a.text(.135,-.062,"Shortest sum",color=orange,weight="bold",size=9.2)
a.text(-.025,-.165,"Origin",color=gray,size=9.5)
a.set(xlim=(-.045,1.07),ylim=(-.535,.49),aspect="equal")
a.axis("off")
a.set_title("A possible worst case at 45% return",loc="left",size=12,weight="bold",pad=14)
rows=[r for r in read("loss-data") if r["case"]=="primary"]
x=100*np.array([float(r["lower_G"]) for r in rows])
for key,desc,c,ls in (("naive","Mean loss, unsafe",orange,"--"),("sharp","Sharp guarantee",green,"-"),("weakest","Conservative shortcut",blue,":")):
    b.plot(x,[100*float(r[key]) for r in rows],color=c,label=desc,ls=ls,lw=2.5)
b.scatter([45],[100*abs(u)**2],color=orange,edgecolor="white",zorder=4)
b.set(xlim=(15,57),ylim=(-1,58),xlabel="Measured return of equal pulse (%)",ylabel="Lowest matched return (%)")
b.set_title("What one coherent pulse certifies",loc="left",size=12,weight="bold",pad=14)
b.legend(loc="upper left",frameon=False,fontsize=9.5)
fig.text(.038,.095,"Arrow lengths are the square roots of the measured slot returns. The two longest arrows line up with the sum of the other two.",size=10.1,color=gray)
fig.text(.038,.047,"All rates count missing photons. The sharp curve assumes no returns in the wrong time slot. Even small mixing needs its own check.",size=10.1,color=gray)
fig.savefig(ROOT/"loss.png",dpi=180)
