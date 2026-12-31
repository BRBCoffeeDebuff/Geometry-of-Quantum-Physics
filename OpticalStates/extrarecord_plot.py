import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
D=read("extrarecord-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.25),layout="constrained")
x,y=np.meshgrid(np.linspace(-180,180,721),np.linspace(-47,47,220))
for i,lon in enumerate(range(-150,180,60)):
    a.contourf(x,y,np.cos(np.radians(y))*np.cos(np.radians(x-lon)),
               levels=[np.sqrt(3)/2,1.01],colors=[blue if i%2==0 else green],alpha=.8)
    a.plot(lon,0,"o",color="white",ms=6)
a.set(xticks=range(-150,180,60),yticks=[-30,0,30],title="Each input spreads over a patch",
      xlabel="Longitude (degrees)",ylabel="Latitude (degrees)")
v=[r for r in D if r["case"]=="extra_bits" and float(r["v"])>np.sqrt(3)/2+1e-6]
for key,c,label in [("value",blue,"One fixed trine"),("reference",orange,"All trine orientations")]:
    b.plot([float(r["v"]) for r in v],[float(r[key]) for r in v],lw=2.5,color=c,label=label)
b.set(yscale="log",title="Extra information forced by the rates",xlabel="Trine visibility with exact binary tests",
      ylabel="Lower bound on additional bits",xlim=(.86,1.))
b.legend(frameon=False)
fig.savefig(ROOT/"extrarecord.png",dpi=180)
