import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("tagcollision-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),layout="constrained")
def col(k,c):
    return [float(r[k]) for r in D if r["case"]==c]
x=col("index","pair")
a.plot(x,col("collision","pair"),lw=2.5,color=blue,label="Two readable tags")
a.axhline(0,lw=2,color=orange,label="Identical fermions, same internal state")
a.scatter([.5,.7],[.5,.42],color=blue,s=38)
a.set(xlabel="First input’s share in port 1",ylabel="Probability of a shared output",xlim=(0,1),ylim=(-.027,.56),title="A tag permits a collision")
a.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,.07),fontsize=9)
t=col("index","context")
b.plot(t,col("alt_joint","context"),lw=2.5,color=orange,label="Forbid collisions and maximize this pair")
b.plot(t,col("joint","context"),lw=2.5,color=blue,label="Consistent tagged records")
b.set(xlabel="Rotation of ports 3 and 4 (degrees)",ylabel="Probability of A in 1 and B in 2",xlim=(0,90),ylim=(-.005,.174),title="Changing two other outputs reveals a failure")
b.legend(frameon=False,loc="upper center",fontsize=9)
fig.savefig(ROOT/"tagcollision.png",dpi=180)
