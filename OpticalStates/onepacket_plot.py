"""47Z. One mode and the role of the ends."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
M=64
r=8
w=np.r_[np.arange(0,r)/r,np.ones(M+1),np.arange(r-1,-1,-1)/r]
a.fill_between(np.arange(-r,M+r+1),w,alpha=.16,color=blue)
a.plot(np.arange(-r,M+r+1),w,color=blue,lw=2.4,label="Output weight")
a.plot(np.arange(-r,M+r)+.5,np.diff(w)/2,color=orange,lw=2.2,label="Noise coefficient")
a.set(xlabel="Time bin",ylabel="Weight before normalization",ylim=(-.2,1.15))
a.legend(frameon=False,loc="center")
a.set_title("Every possible arrival has equal weight",fontsize=12,weight="bold")
rows=[z for z in read("onepacket-data") if float(z["a"])==.5]
for key,power,end,c,label in [("error",.99,True,orange,"1% extra loss"),("error",1,False,gray,"Abrupt ends"),
                               ("squeezed",1,True,green,"Squeezed reading"),("error",1,True,blue,"Cat and parity")]:
    data=[z for z in rows if float(z["power"])==power and (int(z["r"])>1)==end]
    b.loglog([int(z["M"]) for z in data],[100*float(z[key]) for z in data],
             label=label,lw=2,marker="o",ms=3,color=c)
b.set(xlabel="Possible arrival bins (log scale)",ylabel="Sign errors per hundred starts (log scale)",ylim=(.02,100))
b.set_title("The advantage is fragile",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9,loc="lower left")
fig.savefig(ROOT/"onepacket.png",dpi=180)
