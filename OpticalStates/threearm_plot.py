"""43T. Random phases versus a fixed alphabet."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10,4))
d = read("threearm-data")
for code,name,c in [("cube","Cubic",blue),("high","Order 13",orange),("alias","Quarter-turn control",green)]:
    rows = [x for x in d if x["model"]==code]
    a.plot(range(len(rows)),[float(x["average"]) for x in rows],"o-",ms=4,color=c,label=name)
a.set_xticks(range(len(rows)),[x["settings"] for x in rows])
a.set_ylabel("Monitored probability")
a.set_xlabel("Increment values per phase")
a.legend(frameon=False,fontsize=9,loc="center right")
a.set_title("Fixed increments can miss a signal",color=ink,loc="left",weight="bold",pad=10)
d = [x for x in read("threearm-random") if x["offset"]=="0" and x["n"]=="262144"]
p = np.arange(len(d))
b.bar(p-.18,[float(x["grid64_ideal"]) for x in d],.35,color=orange,label="64 settings")
b.bar(p+.18,[float(x["direct"]) for x in d],.35,color=blue,label="Random",
      yerr=[2*float(x["se"]) for x in d],capsize=2)
b.set_xticks(p,["1, 0","0, 0","1, 1","2, −1","999, −998","4097, −4096","10301, 9534"],
             rotation=32,ha="right",fontsize=9)
b.set_xlabel("Signed shift pair")
b.set_ylim(0,.33)
b.legend(frameon=False,ncol=2,fontsize=9)
b.set_title("A large shift can look like one",color=ink,loc="left",weight="bold",pad=10)
for ax in (a,b):
    ax.grid(axis="y",alpha=.16)
    ax.set_axisbelow(True)
fig.tight_layout(w_pad=2.7)
fig.savefig(ROOT/"threearm.png",dpi=180)
