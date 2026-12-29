"""Geometry, infeasibility and the price of restoring every silent outcome."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import read, style, ROOT, blue, green, gray, orange, ink

style(plt)
fig,(a,b,c) = plt.subplots(1,3,figsize=(13.1,4.2),layout="constrained",
                           gridspec_kw={"width_ratios":[.84,1.25,1.22]})
z = np.exp(2j*np.pi*np.arange(3)/3)
for i,u in enumerate(z):
    a.plot([0,u.real],[0,u.imag],color=blue,lw=2)
    k = z[(i+1)%3]
    a.plot([u.real,k.real],[u.imag,k.imag],color=orange,lw=1.6)
    v = (u+k)/2
    a.annotate("",((v+.10*(k-u)).real,(v+.10*(k-u)).imag),
               (v.real,v.imag),arrowprops=dict(color=orange,arrowstyle="-|>",lw=1.7))
a.scatter(z.real,z.imag,c=orange,s=66,zorder=3)
a.scatter(0,0,c=blue,s=66,zorder=3)
a.text(.09,-.19,"Vacuum",color=blue,fontsize=10)
a.text(1.07,-.04,"1",color=orange)
a.text(-.67,.94,"2",color=orange)
a.text(-.67,-1.03,"3",color=orange)
a.set(xlim=(-.98,1.17),ylim=(-1.22,1.22),aspect="equal")
a.axis("off")
a.set_title("Four light records",weight="bold",loc="left",pad=6)
data = read("silence-curve")
def v(k):
    return np.array([float(r[k] or "nan") for r in data])
A = v("A")
b.axhline(1,lw=1,color=gray)
b.plot(A,v("required_silent"),color=orange,lw=2.3,label="Exact requirement")
b.fill_between(A,1,v("required_silent"),where=v("required_silent")>1,color=orange,alpha=.12)
b.plot(A,v("old_cut"),color=gray,lw=1.7,ls="--",label="Earlier inequality")
b.scatter([.25,.5],[v("required_silent")[250],v("required_silent")[500]],s=30,color=orange)
b.text(.08,1.007,"Impossible",color=orange,fontsize=10)
b.set(xlim=(0,.75),ylim=(.91,1.052),xlabel="Action of each outer pulse",ylabel="Required silent fraction")
b.set_title("Above one, recovery fails",weight="bold",loc="left",pad=12)
b.legend(loc="lower left",frameon=False,fontsize=10)
c.plot(A,v("report_only"),lw=2.3,color=blue,label="Report only")
c.plot(A,v("report_and_recover"),lw=2.3,color=green,ls="--",label="Restore on silence")
c.vlines(.6,v("report_and_recover")[600],v("report_only")[600],color=orange,lw=2)
c.scatter([.6,.6],[v("report_and_recover")[600],v("report_only")[600]],s=23,c=orange,zorder=4)
c.set(xlim=(.42,.82),ylim=(-.001,.052),xlabel="Action of each outer pulse",ylabel="Best certain report rate")
c.set_title("The cost of recovery",weight="bold",loc="left",pad=12)
c.annotate("2.21%",(.60,.0221),(.45,.027),arrowprops=dict(arrowstyle="-",color=blue),color=blue)
c.annotate("1.27%",(.60,.0127),(.68,.006),arrowprops=dict(arrowstyle="-",color=green),color=green)
c.legend(loc="upper left",frameon=False,fontsize=10)
for ax in (b,c):
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis="y",alpha=.12)
fig.savefig(ROOT/"silence.png",dpi=180)
