import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read, ROOT, style, blue, orange, green, gray

style(plt)
D = [r for r in read("sameinstant-data") if r["mixer"]=="tetra" and r["case"]=="step"]
def col(k):
    return np.array([float(r[k]) for r in D])
x = col("angle")/np.pi
fig,ax = plt.subplots(1,2,figsize=(10,4.1),layout="constrained")
for j,(key,c,lab) in enumerate([("cost",blue,"Wave cost"),("plus_contact",orange,"Symmetric contact"),("minus_contact",green,"Antisymmetric contact")]):
    ax[0].plot(x,col(key),color=c,lw=2.5)
    ax[0].text(.03,col(key)[0]+.065,lab,color=c,weight="bold",fontsize=10)
for k,c in (("plus_same",orange),("minus_same",green)):
    ax[1].plot(x,col(k),color=c,lw=2.6)
ax[1].text(.07,.26,"Symmetric",weight="bold",color=orange)
ax[1].text(.07,.05,"Antisymmetric",weight="bold",color=green)
ax[0].set(title="At the same instant",ylabel="Cost or contact in gate units",ylim=(-.07,1.6))
ax[1].set(title="Over the entire gate",ylabel="Probability of using one port twice",ylim=(-.02,.37),
          yticks=[0,1/6,1/3],yticklabels=["0","1/6","1/3"])
for a in ax:
    a.set(xlim=(0,1),xticks=[0,.5,1],xticklabels=["0","π/2","π"],xlabel="Phase step halfway through one pulse")
    a.grid(alpha=.15)
fig.savefig(ROOT/"sameinstant.png",dpi=170)
