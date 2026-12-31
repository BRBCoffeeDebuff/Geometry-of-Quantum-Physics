import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
d=[r for r in read("timeblur-data") if r["paths"]=="3" and r["response"]=="fixed" and int(r["ticks"])>=12]
v=lambda k:[float(r[k]) for r in d]
fig,ax=plt.subplots(figsize=(7.9,3.9),layout="constrained")
for k,l,c in [("exact_clock","Exact or one tick wide",blue),
              ("with_point","20% exact stamps",orange),("after_box","Fixed width of 1/4",green)]:
    ax.loglog(v("ticks"),v(k),"o-",color=c,lw=2,ms=4,label=l)
ax.set_xticks([12,48,192,768,3072],labels=["12","48","192","768","3,072"])
ax.set_xlabel("Ticks during the same observation time")
ax.set_ylabel("Time and path discrepancy")
ax.grid(alpha=.16)
ax.legend(frameon=False,fontsize=9)
ax.set_title("The clock can erase the timing clue or preserve part of it")
fig.savefig(ROOT/"timeblur.png",dpi=155)
