import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
from common import style,read,ROOT,blue,green,orange
style(plt)
R=read('continuousports-data')
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.45),layout="constrained")
v=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
def draw(points,c):
    a.add_patch(Polygon(np.array(points),facecolor=c,edgecolor="white",lw=1.6))
for j in range(3):
    x,y,z=np.roll(v,j,axis=0)
    draw([x,(4*x+3*y)/7,(3*x+3*y+z)/7,(3*x+y+3*z)/7,(4*x+3*z)/7],green)
    draw([(4*x+3*y)/7,(3*x+4*y)/7,(3*x+3*y+z)/7],orange)
# Central failures have every share <= 3/7.
draw([(v.sum(axis=0)*3-x*2)/7 for x in v],blue)
for x in v:
    a.text(*(.64*x+.36*v.mean(axis=0)),"One",color="white",ha="center",va="center")
a.text(.5,.29,"0",color="white",ha="center",va="center")
a.set_aspect("equal")
a.axis("off")
a.set(xlim=(-.05,1.05),ylim=(-.125,.925),title="Which regions light one lamp?")
a.text(.5,-.062,"Blue is silent. Orange lights two.",ha="center",color=blue)
q=[u for u in R if u["case"]=="threshold"]
b.plot([float(x["setting"]) for x in q],[float(x["score"]) for x in q],c=blue,lw=2.2)
b.axhline(1/7,ls="--",lw=1,color=orange)
b.scatter([3/7],[1/7],c=orange)
b.annotate("Minimum at 3/7",(3/7,1/7),xytext=(.42,1.42),arrowprops=dict(arrowstyle="->",color=orange),color=orange)
b.set(xlabel="Threshold as a fraction of total action",ylabel="Mean squared count error",ylim=(-.02,4.1),xlim=(0,1),title="The best local threshold")
fig.savefig(ROOT/"continuousports.png",dpi=180)
