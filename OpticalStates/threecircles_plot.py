import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from common import read,ROOT,style,blue,orange,green,gray,ink
style(plt)
D=read("threecircles-data")
v=[u for u in D if u["case"]=="draw"]
p=next(u for u in D if u["case"]=="target" and u["name"]=="right")
fig,axes=plt.subplots(1,3,figsize=(12,4),layout="constrained")
for j,(ax,label) in enumerate(zip(axes,["A recipe exists","The limiting recipe","No common point"])):
    for i,c in enumerate([blue,orange,green]):
        row=v[3*j+i]
        x,y,r=map(float,[row["x"],row["y"],row["radius"]])
        ax.add_patch(Circle((x,y),r,color=c,alpha=.15,lw=0))
        ax.add_patch(Circle((x,y),r,ec=c,fill=False,lw=2))
        ax.plot(x,y,".",color=c,ms=6)
    if j<2:
        ax.plot(float(p["x"])*float(row["value"])/float(p["value"]),
                float(p["y"])*float(row["value"])/float(p["value"]),"o",ms=7,color=ink)
    ax.set_aspect("equal")
    ax.set(xlim=(-.25,.54),ylim=(-.54,.25),title=label,xlabel="Visibility %.4f"%float(row["value"]),
           xticks=[],yticks=[])
    for spine in ax.spines.values():
        spine.set_visible(False)
fig.savefig(ROOT/"threecircles.png",dpi=180)
