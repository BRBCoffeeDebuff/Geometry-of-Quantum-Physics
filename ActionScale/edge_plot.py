"""Distinguish a common clock, continuous means and quantized observations."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.9))
fig.subplots_adjust(left=.08,right=.96,top=.71,bottom=.18,wspace=.30)
fig.text(.06,.91,"The same moving pattern can cost different amounts of energy",weight="bold",size=17)
fig.text(.06,.824,"The charge and the lap time agree. A voltage probe reveals the difference. Even a quantum mean can vary smoothly.",color=gray)
tr=read("edge-trace")
col=lambda d,k:np.asarray([float(r[k]) for r in d])
a.plot(col(tr,"x"),col(tr,"volts1"),color=blue,label="G = 1")
a.plot(col(tr,"x"),col(tr,"volts2"),color=orange,label="G = 2")
a.set(xlabel="Position around the ring",ylabel="Voltage in comparison units",xlim=(0,1),ylim=(-2.20,0))
a.legend(frameon=False,ncol=2,loc="lower right")
a.set_title("Identical currents, different voltages",size=12,pad=12)
r=read("edge-scan")
for k,c in zip((1,3,5),(blue,orange,green)):
    b.plot(col(r,"a"),col(r,"k"+str(k)),color=c,label="k = "+str(k))
    b.scatter([.8],[k*.16],s=33,color=c)
for i in range(1,5):
    b.axhline(i,color=gray,ls=":",alpha=.6,zorder=-1)
b.set(xlabel="Cosine amplitude in units of one turn",ylabel="Mean energy in neutral steps",xlim=(0,2),ylim=(0,4.3))
b.legend(frameon=False,loc="upper left")
b.set_title("Individual quantum energies lie on the dotted levels",size=12,pad=12)
fig.savefig(ROOT/"edge.png",dpi=180)
