"""44O. An explicit list of physical axes and certified information from rounding."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig=plt.figure(figsize=(10.9,4.4))
a=fig.add_subplot(121,projection="3d")
b=fig.add_subplot(122)
s=[r for r in read("fewaxes-settings") if r["n"]=="8"]
x,y,z,p=(np.array([float(v[key]) for v in s]) for key in ("x","y","z","prior"))
a.scatter(x,y,z,s=p*5500,color=blue,edgecolor="white",linewidth=.4)
a.set_box_aspect((1,1,1))
a.set_axis_off()
a.set_title("128 settings, sized by probability",fontsize=12,weight="bold")
rows=read("fewaxes-data")
for k,col,lab in [("worst",orange,"Worst angle"),("simple",blue,"Mean bound"),("integrated",green,"Integrated alignment")]:
    n=[4,8,16,32,64]
    vals=[max(float(r[k]) for r in rows if int(r["n"])==j) for j in n]
    b.plot(np.arange(5),vals,"o-",ms=5,lw=2,color=col,label=lab)
b.axhline(1.238,color=gray,ls="--",lw=.9)
b.text(.02,1.254,"1.238",fontsize=8,color=gray)
b.set_xticks(np.arange(5),[str(2*j*j) for j in n])
b.set(xlabel="Number of directions per side",ylabel="Information lower bound (bits)",ylim=(.25,1.34))
b.set_title("How much survives discretization?",fontsize=12,weight="bold",loc="left")
b.grid(alpha=.15)
b.legend(frameon=False,loc="lower right",fontsize=9)
fig.subplots_adjust(left=.01,right=.97,bottom=.15,top=.88,wspace=.14)
fig.savefig(ROOT/"fewaxes.png",dpi=180)
