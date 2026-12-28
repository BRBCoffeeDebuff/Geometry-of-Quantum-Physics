"""The harmonic surfaces are drawn from the Poisson integral of the triangles."""
from common import read,ROOT,style,blue,orange,gray,ink,green
from boundary import triangle,one
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
style(plt)
fig=plt.figure(figsize=(12.8,6.3))
gs=fig.add_gridspec(2,2,left=.075,right=.965,bottom=.135,top=.741,width_ratios=[1.17,1],hspace=.4,wspace=.32)
fig.text(.052,.919,"Two pulses with identical power can carry different action",weight="bold",size=18)
fig.text(.052,.85,"Only the sign of the second pulse changes. The shapes on the lower edges are the integrated field. Color shows its harmonic extension.",color=gray,size=10.6)
cmap=LinearSegmentedColormap.from_list("surface",[orange,"#f9faf6",blue])
x=np.linspace(-1,6,520)
y=np.linspace(.00001,2,161)
u,v=np.meshgrid(x,y)
def H(w):
    return (w*np.arctan(w/v)-v*.5*np.log(w*w+v*v))/np.pi
def sheet(w):
    return H(w)-2*H(w-1)+H(w-2)
for j,sign in enumerate((1,-1)):
    a=fig.add_subplot(gs[j,0])
    F=sheet(u)+sign*sheet(u-3)
    a.pcolormesh(x,y,F,cmap=cmap,vmin=-1,vmax=1,shading="auto")
    a.contour(x,y,F,levels=np.arange(-.9,1,.15),colors=ink,alpha=.38,linewidths=.75)
    a.plot(x,-.68+.49*(triangle(x)+sign*triangle(x-3)),lw=2,color=ink)
    a.axhline(-.68,lw=.65,color=gray,alpha=.4)
    a.set(ylim=(-1.25,2),yticks=[0,1,2],ylabel="Depth")
    a.set_title(["Same sign   ·   Action 1.685","Reversed sign   ·   Action 1.845"][j],size=12,pad=9)
    if j:
        a.set_xlabel("Boundary time")
    else:
        a.tick_params(labelbottom=False)
b=fig.add_subplot(gs[:,1])
d=read("boundary-data")
col=lambda key:np.array([float(q[key]) for q in d])
b.plot(col("delay"),col("reversed"),color=orange,label="Reversed",lw=2.6)
b.axhline(2*one,color=gray,lw=1.4,ls="--",label="Twice the isolated value")
b.plot(col("delay"),col("same"),color=blue,label="Same sign",lw=2.6)
b.set(xlim=(2,8),ylim=(1.49,2.04),xlabel="Delay between pulse starts",ylabel="Total wave action")
b.set_title("The effect survives a silent gap",size=12,pad=9)
b.legend(frameon=False,loc="upper right",fontsize=10)
for key,c in (("same",blue),("reversed",orange)):
    b.scatter([3],[col(key)[40]],color=c,s=45)
fig.savefig(ROOT/"boundary.png",dpi=180)
