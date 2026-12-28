"""A midpoint, hidden correlations, and the square-root leakage cost."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from chords import outcomes, ERR, X, Z, horizontal
from regions import ROOT

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.7,6.1),gridspec_kw={"width_ratios":[.87,1.,1.]})
fig.subplots_adjust(left=.045,right=.973,bottom=.23,top=.713,wspace=.39)
fig.text(.04,.894,"Two fair bits can carry a phase signal together",size=21,weight="bold")
fig.text(.041,.823,"A fair coin chooses one of two preparations. Can the receiver tell which pair we used if their midpoints agree?",size=12.1,color=gray)
ax.set_title("Two chords, one midpoint",loc="left",weight="bold",pad=13)
a=.32
P=np.array([[1.,0.,0.],[0.,np.sin(a),np.cos(a)]])
t=np.linspace(0,2*np.pi,361)
ax.plot(np.cos(t),np.sin(t),color="#bccbd4")
for z in (0.,.26):
    radius=np.sqrt(1-z*z)
    ax.plot(*(P@np.array([radius*np.sin(t),radius*np.cos(t),np.full(len(t),z)])),color="#becbd4",lw=.9,ls=":")
ax.plot(*(P@np.array([0*t,np.cos(t),np.sin(t)])),lw=.75,color="#c3d0db")
ch=np.array(horizontal(Z,.26,X,1)[0])
for pts,col in [(ch[:2],green),(ch[2:],orange)]:
    y=P@pts.T
    ax.plot(*y,color=col,lw=2)
    ax.scatter(*y,color=col,s=53,zorder=6)
ax.scatter(*(P@ch[:2].mean(axis=0)),color=ink,edgecolor="white",s=68,zorder=7)
ax.text(-.13,1.07,"A",weight="bold",color=orange)
ax.text(-.12,-1.1,"B",weight="bold")
ax.text(-1.07,.57,"Same height",color=green,weight="bold",size=10)
ax.text(.04,-.64,"Inclined chord",color=orange,weight="bold",size=10)
ax.axis("off")
ax.set(xlim=(-1.14,1.14),ylim=(-1.16,1.22),aspect="equal")
bx.set_title("Read both bits",weight="bold",loc="left",pad=15)
for i,(lab,q,col) in enumerate([("Mixture of A and B",(outcomes(Z,"clip",ERR)+outcomes(-Z,"clip",ERR))/2,blue),
                                ("Coherent wave",outcomes(X,"clip",ERR),green)]):
    hits=q.reshape(2,2,2)
    rates=[hits[:,1,:].sum(),hits[:,:,1].sum(),hits[0].sum(),hits[:,0,0].sum()+hits[:,1,1].sum()]
    x=np.arange(4)+(i-.5)*.34
    bx.bar(x,rates,color=col,width=.31,label=lab)
    if i: bx.text(x[-1],rates[-1]+.012,f"{rates[-1]:.1%}",ha="center",color=green,weight="bold")
bx.set(ylim=(0,.735),yticks=np.arange(4)/5,xticks=range(4),xticklabels=["First\nbit 1","Next\nbit 1","Path\nA","Bits\nagree"])
bx.yaxis.set_major_formatter(PercentFormatter(1))
bx.legend(frameon=False,fontsize=9.2,loc="upper left",ncol=1,borderpad=0)
cx.set_title("What a small tilt can do",loc="left",weight="bold",pad=15)
e=np.linspace(0,.01,400)
cx.plot(e,np.sqrt(e*(1-e)),lw=2.4,color=orange)
cx.scatter(ERR,np.sqrt(ERR*(1-ERR)),color=orange,s=54,zorder=4)
cx.annotate("0.25% wrong labels\nallow a 4.99-point shift",xy=(ERR,.05),xytext=(.003,.019),
            arrowprops=dict(arrowstyle="->",color=ink),color=ink,weight="bold",size=10)
cx.set(ylim=(0,.105),xlim=(0,.0102),xticks=np.arange(5)*.0025,xlabel="Wrong label on definite inputs",ylabel="Excess agreement")
cx.xaxis.set_major_formatter(PercentFormatter(1,2))
cx.yaxis.set_major_formatter(PercentFormatter(1,0))
for p in [bx,cx]:
    p.set_axisbelow(True)
    p.grid(axis="y",lw=.6,color="#d1dce2")
fig.text(.041,.089,"Middle panel shows the deliberately nonlinear control. Checking each bit or the final path separately misses the change.",size=10.7)
fig.text(.041,.046,"Right panel shows an ordinary quantum measurement. Its phase sensitivity can mimic almost the same effect when the path calibration is imperfect.",size=10.5,color=gray)
fig.savefig(ROOT/"chords.png",dpi=165)
