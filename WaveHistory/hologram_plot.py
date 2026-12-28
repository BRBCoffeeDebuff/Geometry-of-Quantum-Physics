"""Measured quadratures hide the intensity difference until the splitter is changed."""
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import Circle
import numpy as np
from hologram import fields,ACTIONS,G,S,ETA,DARK
from join import ROOT
ink,green,blue,orange,gray="#16394e","#007464","#365c96","#b54119","#536a7b"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.6,6.5))
fig.text(.045,.916,"A hologram can reveal the wave’s tilt and hide its share of the energy",fontsize=20,weight="bold")
fig.text(.045,.832,"These two beams deliver the same total light. The balanced camera sees identical fringes whether the signal contributes 10% or 90%.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.064,right=.968,wspace=.39,width_ratios=[1.01,1.02,1.17],top=.668,bottom=.265)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("1   Read four phase steps",loc="left",weight="bold",pad=16)
b.set_title("2   Find the hidden range",loc="left",weight="bold",pad=16)
c.set_title("3   Change the splitter",loc="left",weight="bold",pad=16)
base=fields(4,36,1,.5,1,16,ETA,DARK)[0][0].sum(axis=1)
cm=LinearSegmentedColormap.from_list("counts",["#173650","#137874","#ffdc88"])
a.imshow(base,aspect="auto",cmap=cm,interpolation="nearest")
a.set_yticks([0,1,2,3],["0°","90°","180°","270°"])
a.set_xticks([0,3,7,11,15],[1,4,8,12,16])
a.set(xlabel="Camera column",ylabel="Reference phase")
a.spines['left'].set_visible(False)
a.spines['bottom'].set_visible(False)
b.set_aspect("equal")
b.add_patch(Circle((0,0),1,facecolor="#f2f6f7",edgecolor=gray,lw=1.2))
b.axhline(0,color="#bbcfda",lw=1)
b.axvline(0,color="#bbcfda",lw=1)
b.plot([-.8,.8],[.6,.6],lw=3,color=green)
b.scatter((2*np.array(ACTIONS)-S)/S,np.full(len(ACTIONS),2*G/S),s=54,color=green,clip_on=False,zorder=3)
b.text(0,.715,"Same visibility",color=green,weight="bold",ha="center",fontsize=10)
b.text(-.81,.39,"10%",color=green,ha="center",weight="bold")
b.text(.81,.39,"90%",color=green,ha="center",weight="bold")
b.text(0,-.42,"Allowed region",ha="center",color=gray)
b.set(xlim=(-1.1,1.1),ylim=(-1.12,1.12),xlabel="Signal share of total input",ylabel="Signed interference component",
      xticks=[-1,0,1],xticklabels=["0%","50%","100%"],yticks=[-1,0,.6,1])
d=np.genfromtxt(ROOT/"hologram-trials.csv",delimiter=",",names=True)
f=np.genfromtxt(ROOT/"hologram-model.csv",delimiter=",",names=True)
for t,color,text,inc in [(.5,gray,"50/50",-.11),(.6,orange,"60/40",.115)]:
    u=d[(d['t']==t)&(d['n']==20_000)]
    r=f[f['t']==t]
    c.plot(r["a"]/S,r["port_sign"],color=color,lw=2.3)
    c.scatter(u["a"]/S,u["mean"],s=47,color=color,zorder=3)
    c.text(.735,.48+inc if t!=.5 else inc,text,color=color,weight="bold",ha="right",fontsize=10.3)
c.set(xlim=(0,1),ylim=(-.83,.83),xticks=[.1,.25,.5,.75,.9],yticks=[-.6,-.3,0,.3,.6],
      xlabel="Signal share of total input",ylabel="Mean sign of count difference")
c.xaxis.set_major_formatter(PercentFormatter(1,0))
c.grid(axis="y",lw=.7,color="#d4e0e6")
c.set_axisbelow(True)
fig.text(.052,.079,"Left shows expected counts at one port, summed by column. The endpoints have perfectly matched modes. At right, dots are simulations and lines connect predictions.",fontsize=10.4,color=gray)
fig.savefig(ROOT/"hologram.png",dpi=160)
