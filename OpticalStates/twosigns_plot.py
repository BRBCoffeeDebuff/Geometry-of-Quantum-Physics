import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green, gray
style(plt)
D = read("twosigns-data")
fig, ax=plt.subplots(figsize=(7.45,4.4), layout="constrained")
for k,r,col,lab in (("full",0.,blue,"Knows the later sign"),("noisy",1.,orange,"Hears a noisy hint"),
                    ("fresh",0.,green,"Fresh probes")):
    data=sorted((float(z["contrast"]),float(z[k])) for z in D if float(z["hint"])==r)
    data.append((1.,0.))
    ax.plot(*zip(*data),color=col,lw=2.4,label=lab)
    if k!="fresh":
        y=next(v for x,v in data if x==.6)
        ax.scatter(.6,y,color=col,zorder=3)
        ax.text(.62,y+.007,format(y,".3f"),color=col,weight="bold")
ax.set(xlabel="Probe contrast  •  full yes rate minus empty yes rate",
       ylabel="Mean signed difference",title="Can an earlier reading predict the second answer better?",
       ylim=(-.012,.188),xlim=(0,1))
ax.legend(loc="upper center",frameon=False,ncols=3,fontsize=9)
ax.grid(alpha=.14)
fig.savefig(ROOT/"twosigns.png",dpi=155)
