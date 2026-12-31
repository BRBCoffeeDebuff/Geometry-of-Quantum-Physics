"""27Z. Keep the peak low or keep the average low."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from join import ROOT

ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":10.5, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
data = np.genfromtxt(ROOT/"winding-scan.csv", names=True, delimiter=",", dtype=None, encoding="utf8")
fig = plt.figure(figsize=(15.85, 6.5))
fig.text(.052,.914,"Two clocks finish together. Which one lost less of the signal?",fontsize=20, weight="bold")
fig.text(.052,.838,"A signal can leave the encoded space and return. None of its energy needs to leave the device.",fontsize=12.7,color=gray)
gs = fig.add_gridspec(1,3,left=.064,right=.972,wspace=.282,top=.67,bottom=.251)
ax = [fig.add_subplot(gs[i]) for i in range(3)]
for i,(key,title) in enumerate(zip(["single","pair","alias"],
                       ["1   Limit the peak", "2   Limit the average", "3   Try five inspections"])):
    a = ax[i]
    x = data[(data["case"]=="flat") & (data["path"]==key)]
    y = np.stack([x["input"+str(j)] for j in range(4)])
    a.set_title(title,weight="bold",pad=18,loc="left",fontsize=12)
    a.set_axisbelow(True)
    a.grid(axis="y", color="#e0e7eb")
    t = x["time"]
    a.set(xticks=[0,.25,.5,.75,1],xticklabels=["0","¼","½","¾","1"], xlim=(-.036,1.036),
          yticks=[0,.25,.5,.75,1],ylim=(-.055,1.088),xlabel="Fraction of the tick")
    a.yaxis.set_major_formatter(PercentFormatter(1))
    a.fill_between(t, x["average"], color="#c6deec")
    a.plot(t,y.max(axis=0),color=orange,lw=2.75)
    if i==0:
        a.set_ylabel("Population outside the encoding")
        a.text(.5,.856,"75% on all labels",ha="center",color=orange,weight="bold")
        a.text(.5,.32,"25% mean",weight="bold",ha="center",color=blue)
    if i==1:
        a.plot(t,x["average"],color=blue,lw=1.6,ls="--")
        a.text(.5,.23,"16.7% mean",ha="center",color=blue,weight="bold")
        a.annotate("100% on two",(.576,.88),(.70,.969),ha="left",fontsize=10,color=orange,weight="bold",
                   arrowprops=dict(arrowstyle="->",color=orange))
        a.text(.5,.073,"0% on the others",ha="center",color=ink,fontsize=9.4)
    if i==2:
        a.scatter(t[::60],x["average"][::60],color=green,edgecolor="white",s=72,zorder=4)
        a.text(.5,.898,"A faster pulse",ha="center",color=orange,weight="bold")
        a.annotate("All five read zero",(.75,.035),(.69,.32),ha="center",color=green,weight="bold",
                   arrowprops=dict(arrowstyle="->",color=green))
fig.text(.052,.076,"Orange shows the worst input at each instant. The shaded area gives the mean over all four inputs and the whole tick.",color=gray,fontsize=11.6)
fig.savefig(ROOT/"winding.png",dpi=165)
