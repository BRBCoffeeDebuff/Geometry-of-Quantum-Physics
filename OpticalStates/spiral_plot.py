"""37Z. Display two live readings on the first lobe and the early action at equal score."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
from spiral import output
style(plt)
r=read("spiral-test")[0]
e=float(r["eta"])
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.8),layout="constrained",width_ratios=[1,1.38])
t=np.geomspace(1e-7,1.,901)
u=np.array([output(q,e) for q in t])
a.axhline(0,c="#cdd7d7",lw=.9)
a.axvline(0,c="#cdd7d7",lw=.9)
a.plot(u.real,u.imag,c=blue,lw=2.2)
for q,text,off in ((.0625,"1/16",(-27,7)),(.25,"1/4",(-24,-17)),(1.,"End",(5,-8))):
    z=output(q,e)
    a.scatter(z.real,z.imag,s=38,color=green,zorder=3)
    a.annotate(text,(z.real,z.imag),textcoords="offset points",xytext=off,color=green)
a.set_aspect("equal")
a.set(xlim=(-.4,.405),ylim=(-.61,.19),xlabel="First reading",ylabel="Second reading")
a.set_title("One input, two moving readings",loc="left",pad=13)
d=read("spiral-match")
x=[1-float(s["score"]) for s in d]
for k,col,title in (("spiral",blue,"Rotating weight"),("cascade",orange,"Fading memories in series")):
    y=[float(s[k]) for s in d]
    b.plot(x,y,"o-",ms=4.8,lw=2,color=col,label=title)
    pos=(x[-2],y[-2])
    b.scatter(*pos,s=66,color=col,zorder=5,edgecolor="white")
    b.annotate(f"{y[-2]:.2%}",xy=pos,xytext=(-11,12),textcoords="offset points",color=col)
b.set(xscale="log",xlim=(.47,.0028),ylim=(-.02,.64),xticks=[.3,.1,.03,.01,.003],
      xticklabels=["30%","10%","3%","1%","0.3%"],xlabel="Missing fraction of signed area before calibration",
      ylabel="Action fraction by end of first lobe")
b.legend(loc="upper right",frameon=False,fontsize=10)
b.set_title("Compare at the same phase accuracy",loc="left",pad=13)
fig.savefig(ROOT/"spiral.png",dpi=180)
