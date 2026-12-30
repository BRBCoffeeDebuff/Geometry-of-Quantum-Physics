"""49S. Two random marks separate into independent intervals."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from common import ROOT,style,blue,green,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(9.2,4.65),layout="constrained")
for i,ax in enumerate([a,b]):
    ax.set(aspect="equal",xlim=(-1,1),ylim=(-1,1),xticks=[-1,-.5,0,.5,1],yticks=[-1,-.5,0,.5,1],
           xlabel="First mark",ylabel="Second mark")
    if i:
        for j in range(5):
            l=2**-j
            for k in range(2**j):
                m=-1+(2*k+1)*l
                for x,y,c in [(m,m-l,blue),(m-l,m,green)]:
                    ax.add_patch(Rectangle((x,y),l,l,facecolor=c,alpha=.22+.1*j,edgecolor="white"))
    ax.add_patch(Rectangle((-.72,-.72),1.26,1.26,edgecolor=orange,lw=2,facecolor="none"))
    if not i:
        ax.add_patch(Rectangle((-.72,-.72),1.26,1.26,color=orange,alpha=.12))
        ax.text(-.09,-.09,"Both marks fall\nbetween the points",ha="center",va="center")
    ax.set_title(["The area is a squared distance","Each small square gives a local rule"][i],weight="bold",fontsize=12)
fig.savefig(ROOT/"cutprice.png",dpi=180)
