"""52V. More arms at constant total mean square perturbation."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,green,blue,orange,gray,style

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.7),layout="constrained")
rows=read("manypaths-data")
for ax,keys,title in [(a,[("pair",green,"Ordinary pair"),("shifted",orange,"Pair plus ¼ per path"),
                         ("integer",gray,"One whole unit per path")],"Individual turns shrink as 1 / √m"),
                      (b,[("character",orange,"¼ per path, turns shrink as 1 / √m"),
                          ("faster",blue,"¼ per path, turns shrink as 1 / m")],"Smaller kicks can hide a common shift")]:
    for key,c,label in keys:
        ax.semilogx([int(i["m"]) for i in rows],[50*(1-float(i[key])) for i in rows],
                    c=c,label=label,lw=2)
    ax.set(xlabel="Physical paths (m)",title=title,ylabel="Dark output (%)")
    ax.legend(loc="center right",framealpha=.98,fontsize=9)
a.set(ylim=(-1,52))
b.set(ylim=(-.15,6.5))
fig.savefig(ROOT/"manypaths.png",dpi=180)
