"""39I. Distinguish signed area, waveform energy and sheet cost."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.2,5.6))
fig.subplots_adjust(top=.711,bottom=.234,left=.072,right=.974,wspace=.31)
fig.text(.026,.906,"One turn cannot split like a wave",fontsize=19,weight="bold")
fig.text(.028,.835,"Left, try to reproduce the signed output of a balanced mixer. Right, try to fill a disk whose rim turns once.",color=gray)
u=np.linspace(0,1,121)
ax.plot(u,2*u,color=green,lw=2)
ax.plot(u,2*u*u,color=blue,lw=2)
ax.fill_between(u,2*u*u,2*u,color=green,alpha=.08)
ax.text(.12,1.32,"Whole turns",color=green,fontsize=10,weight="bold")
ax.annotate("",xy=(.425,.85),xytext=(.32,1.25),arrowprops=dict(arrowstyle="->",color=green))
ax.text(.54,.38,"Real waves",color=blue,fontsize=10,weight="bold")
x=1/np.sqrt(2)
ax.plot([x,x],[1,2*x],ls=":",lw=2,color=orange)
ax.scatter([x,x],[1,2*x],color=orange,s=45,zorder=4)
ax.axhline(1,xmax=x,color=gray,lw=1.1,ls="--")
ax.text(.49,1.76,"+41.4%",color=orange,fontsize=10,weight="bold")
ax.set(xlim=(0,1),ylim=(0,2.1),xlabel="Mean signed turns at each output",ylabel="Least energy relative to input")
ax.set_title("Two equal means",weight="bold",fontsize=12,pad=13)
y=np.linspace(0,4,201)
for key,f,label,col in [("circle",y,"Circle interior",green),("plane",np.tanh(y),"Plane interior",blue)]:
    d=[z for z in read("turns-grid") if z["mode"]==key and int(z["angles"])==128]
    bx.plot(y,f,lw=2,color=col)
    bx.scatter([float(z["Y"]) for z in d],[float(z["grid"])/(2*np.pi) for z in d],s=45,
               zorder=3,edgecolors="white",color=col)
bx.text(1.12,2.72,"Stay on the circle",color=green,fontsize=10,weight="bold")
bx.text(1.48,.52,"Allow the radius to shrink",color=blue,fontsize=10,weight="bold")
bx.set(xlim=(0,4.15),ylim=(0,4.2),xlabel="Log of outer radius divided by core radius",ylabel="Minimum sheet cost in units of 2π")
bx.set_title("As the hole closes",weight="bold",fontsize=12,pad=13)
fig.text(.03,.058,"Energy and sheet cost have different units. Points on the right come from minimizing on a grid. The blue filling can pass through zero.",color=gray,fontsize=10.1)
fig.savefig(ROOT/"turns.png",dpi=180)
