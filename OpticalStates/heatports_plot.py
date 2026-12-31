"""42Q. Heat transfer and a test for independent excitations."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.8,4.65))
fig.subplots_adjust(left=.08,right=.97,bottom=.18,top=.77,wspace=.32)
fig.text(.04,.91,"The same heat can arrive in different ways",fontsize=17,color=ink,weight="bold")
d=read("heatports-test")[0]
p=float(d["unit_fW"])
ax.bar([0,1,2,3],[p,p,p/2,p],color=blue,width=.58)
ax.bar([0,1,2,3],[0,0,p/2,p],bottom=[p,p,p/2,p],color=orange,width=.58)
ax.set_xticks([0,1,2,3],["One\nopen","One open,\none dark","Two at\n50%","Two\nopen"])
ax.set_ylim(0,8.35)
for j,v in enumerate((p,p,p,2*p)):
    ax.text(j,v+.24,f"{v:.2f}",ha="center",fontsize=10)
ax.set_ylabel("Net power (fW)")
ax.set_title("Matched radiation at 100 and 50 mK",fontsize=11.5,pad=12)
r=read("heatports-contacts")
x=np.array([float(v["c"]) for v in r])
y=100*np.array([float(v["quiet"]) for v in r])
ay.plot(x,y,color=green,marker="o",ms=5,lw=2)
ay.axhline(100*float(d["threshold"]),color=gray,ls="--",lw=1)
ay.text(.025,34.98,"Decision level",fontsize=9,color=gray)
ay.text(0,31.75,"Independent",color=orange,fontsize=10)
ay.text(.97,38.96,"Single source split in two",ha="right",color=blue,fontsize=10)
ay.set_ylabel("Quiet gates (%)")
ay.set_xlabel("Magnitude of mutual coherence")
ay.set_ylim(29.6,40.5)
ay.set_title("Same mean of two photons per packet",fontsize=11.5,pad=12)
fig.savefig(ROOT/"heatports.png",dpi=180)
