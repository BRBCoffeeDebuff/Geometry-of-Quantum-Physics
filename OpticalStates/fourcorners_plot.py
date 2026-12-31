import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
D=read("fourcorners-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
lon,lat=np.meshgrid(np.radians(np.linspace(-180,180,721)),np.radians(np.linspace(-90,90,361)))
xyz=np.stack([np.cos(lon)*np.cos(lat),np.sin(lon)*np.cos(lat),np.sin(lat)],axis=-1)
idx=np.argmax(abs(xyz),axis=2)
region=idx*2+(np.take_along_axis(xyz,idx[:,:,None],axis=2)[:,:,0]>0)
a.imshow(region,origin="lower",extent=[-180,180,-90,90],aspect="auto",
         cmap=ListedColormap(["#c2d5ec","#84a6d0","#eed9a2","#f1af84","#90cbbd","#b0ded8"]))
for x,y,p in [(-155,0,"1, 2"),(155,0,"1, 2"),(0,0,"3, 4"),(-90,0,"1, 3"),(90,0,"2, 4"),
              (0,-66,"2, 3"),(0,66,"1, 4")]:
    a.text(x,y,p,ha="center",va="center",weight="bold")
a.set(title="Pick a pair, then toss a fair coin",xlabel="Longitude of the stored direction (degrees)",
      ylabel="Latitude (degrees)",xticks=[-180,-90,0,90,180],yticks=[-90,-45,0,45,90])
s=[u for u in D if u["case"]=="curve"]
b.plot([float(u["v"]) for u in s],[float(u["value"]) for u in s],lw=2.5,color=blue,label="Quantum analyzer")
for key,col,ls,label in [("reference",orange,"--","Best sphere reader"),("extra",green,":","Best binary mixture")]:
    b.axhline(float(s[0][key]),lw=2.4,ls=ls,color=col,label=label)
b.set(xlim=(.75,1),ylim=(.30,.44),title="Four outputs separate three predictions",
      xlabel="Visibility",ylabel="Score per launch")
b.legend(frameon=False,loc="upper left",fontsize=9)
fig.savefig(ROOT/"fourcorners.png",dpi=180)
