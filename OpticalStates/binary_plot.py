"""38G. Probability ambiguity and the best possible response with a finite record."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green
from binary import endpoints

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.85),layout="constrained")
d=read("binary-data")
e,alpha,x0,beta,tau=[float(d[0][key]) for key in
                      ("missing","alpha","worst_visible_square","prefactor","rate")]
x=np.linspace(0,1,1001)
lo,hi=endpoints(e,1.,1.,alpha,x)
a.fill_between(x,100*lo,100*hi,color="#e0edf6")
a.plot(x,100*hi,color=blue,lw=1.7)
a.plot(x,100*lo,color=blue,lw=1.7)
a.plot(x,100*beta*np.exp(-tau*x),color=orange,lw=2.4)
v,w=endpoints(e,1.,1.,alpha,x0)
a.plot([x0,x0],[100*v,100*w],":",color=gray,lw=2)
a.scatter([x0,x0],[100*v,100*w],c=blue,s=29,zorder=5)
a.scatter([x0],[100*beta*np.exp(-tau*x0)],c=orange,s=30,zorder=5)
a.text(.05,61,"Compatible histories",color=blue)
a.text(.035,40,"Local response",color=orange)
a.text(.5,54,"22.0 points",color=gray,fontsize=10)
a.text(.5,33,"22.0 points",color=gray,fontsize=10)
a.set(xlim=(0,1),ylim=(20,76),xlabel="Squared visible projection",ylabel="Blank probability (%)")
a.set_title("What a fresh detector can promise",loc="left",pad=12)
for name,color,title in (("arch",blue,"Arch"),("odd",green,"Balanced template")):
    x,y=[np.array([float(r[key]) for r in d if r["shape"]==name and float(r["length"])<=128])
         for key in ("length","radius")]
    b.loglog(x,100*y,"o-",lw=2.3,ms=4,c=color,label=title)
b.set(xlabel="Total recorded length in template durations",
      ylabel="Optimal worst-case error (percentage points)",xticks=[1,2,4,8,16,32,64,128],
      xticklabels=["1","2","4","8","16","32","64","128"],ylim=(.001,42))
b.legend(frameon=False,loc="lower left")
b.grid(axis="y",alpha=.16)
b.set_title("Remembering more reduces the error",loc="left",pad=12)
fig.savefig(ROOT/"binary.png",dpi=180)
