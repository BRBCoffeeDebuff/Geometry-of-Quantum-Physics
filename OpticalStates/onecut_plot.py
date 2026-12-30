"""45L. Binary controls pass every full split and fail after one lost step."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,green,orange,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.4))
r=read("onecut-data")
m=[int(i["m"]) for i in r]
for k,c,tag in [("common_bits",blue,"All full splits"),("ordered",green,"Plus adjacent settings")]:
    a.plot(m,[float(i[k]) for i in r],color=c,label=tag,lw=2)
a.axhline(2,ls=":",color=gray)
a.set(xscale="log",xticks=[2,4,8,16,32,64],xlabel="Steps in transmitted fraction",
      ylabel="Least mutual information (bits)")
a.set_xticklabels([2,4,8,16,32,64])
a.grid(alpha=.15)
a.legend(frameon=False,loc="upper left")
a.set_title("Discarding one step forces order",loc="left",fontsize=12.5,weight="bold")
rr=[i for i in read("onecut-record") if i["eta"]=="0.998" and i["loss"]=="1"]
for k,c,t in [("digits",orange,"Digit instructions"),("pairs",blue,"One photon, 0.01% pairs")]:
    x=[int(i["j"]) for i in rr if i["case"]==k]
    y=[float(i["both"]) for i in rr if i["case"]==k]
    b.plot(x,y,marker="o",ls="none",color=c,label=t,markersize=7)
b.set(yscale="log",xticks=x,xlabel="Left fraction with 1/8 discarded",ylabel="Coincidence probability")
b.set_xticklabels([f"{j}/8" for j in x])
b.grid(alpha=.15)
b.legend(frameon=False,loc="center",fontsize=10)
b.set_title("Full splits concealed these doubles",loc="left",fontsize=12.5,weight="bold")
fig.tight_layout(pad=1.25,w_pad=1.8)
fig.savefig(ROOT/"onecut.png",dpi=180)
