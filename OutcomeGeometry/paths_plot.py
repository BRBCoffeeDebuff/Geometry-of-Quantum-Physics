"""Unequal timing can expose joint laws hidden from the axes and the sum."""
import matplotlib.pyplot as plt
import numpy as np
from common import read, ROOT, style, blue, orange, green, ink, gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.6))
fig.subplots_adjust(left=.078,right=.976,top=.79,bottom=.23,wspace=.245)
fig.suptitle("Two separate histograms and their sum can all agree",fontweight="bold",fontsize=16,y=.97)
rows=[d for d in read("paths-data") if d["cutoff"]=="64"]
x=np.arange(5)
for j,(name,col,label) in enumerate([("six",blue,"Six bins changed"),("rational",orange,"Tuned to 3/2")]):
    y=[100*float(d["total_variation"]) for d in rows if d["source"]==name]
    a.bar(x+(j-.5)*.34,y,width=.33,color=col,label=label)
a.set_xticks(x,["First","Second","Sum","1 to √2","1 to 1.5"],fontsize=10)
a.set(title="How much the distributions differ",ylabel="Total variation (%)",ylim=(0,7))
a.legend(fontsize=10,loc="upper left",frameon=False)
rows=[d for d in read("paths-gaps") if abs(float(d["rate"])-np.sqrt(2))<1e-7]
k=np.array([float(d["cutoff"]) for d in rows])
g=[float(d["gap"]) for d in rows]
b.set_xscale("log",base=2)
b.set_yscale("log")
b.plot(k,g,"o-",color=blue)
b.plot(k,1/((1+np.sqrt(2))*k),"--",color=gray)
b.text(1.3,.013,"Guaranteed lower bound",color=gray,fontsize=10)
b.text(17,.143,"Smallest actual gap",color=blue,fontsize=10,ha="center")
b.set_xticks(k,[str(int(z)) for z in k])
b.set(title="Resolving the lines at ratio 1 to √2",ylabel="Energy separation",xlabel="Largest allowed count in either arm")
fig.text(.5,.033,"A rational setting misses some changes completely. Even the irrational setting needs finer resolution at higher counts.",
         color=gray,ha="center",fontsize=10)
fig.savefig(ROOT/"paths.png",dpi=180)
