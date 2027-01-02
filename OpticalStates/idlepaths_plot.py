import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.5,4.15),layout="constrained")
ax=axes[0]
r=read("idlepaths-reference")
x=[int(a["degree"]) for a in r]
for color,label,key in [(blue,"Path label","record"),(orange,"Dark control","dark"),(green,"Squared whole overlap","ordinary_exponent")]:
    ax.plot(x,[float(a[key]) for a in r],"o-",ms=4,label=label,color=color)
ax.set(title="One balanced splitter, many wave models",xlabel="Total number of signed factors",ylabel="Probability or squared overlap",xticks=x,ylim=(-.02,.58))
ax.legend(frameon=False,fontsize=9,loc="center right")
ax=axes[1]
r=read("idlepaths-data")
for h,d,color in [(1,1,blue),(1.5,0,orange),(2,4,green)]:
    s=[a for a in r if float(a["degree"])==h and int(a["charge"])==d and int(a["points"])==33]
    ax.plot([float(a["t"]) for a in s],[float(a["minimum"]) for a in s],"o-",ms=4,color=color,label=f"Degree {h}, charge {d}")
ax.set(title="A negative eigenvalue rules a wave out",xlabel="Second coordinate intensity on the circle",ylabel="Least normalized Gram eigenvalue")
ax.legend(frameon=False,fontsize=9,loc="lower left")
fig.savefig(ROOT/"idlepaths.png",dpi=180)
