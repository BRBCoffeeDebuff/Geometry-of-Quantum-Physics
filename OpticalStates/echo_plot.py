"""Two passes, small offsets from the ideal echo, and detector calibration."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, blue, green, orange, gray

style(plt)
fig,ax=plt.subplots(1,3,figsize=(13.0,4.9))
fig.subplots_adjust(left=.063,right=.977,bottom=.22,top=.724,wspace=.39)
fig.text(.031,.91,"One quiet peak limits every sequence of stretches",fontsize=19,weight="bold")
fig.text(.032,.825,"Two identical drives of gain 2, separated by a rotation    /    measured result per launch is quiet or click    /    36U",color=gray,fontsize=11)
a=ax[0]
for v,c,l in [(0.,gray,"Wave labels"),(.5,orange,"Half"),(1.,blue,"Full")]:
    rows=[r for r in read("echo-data") if float(r["a"])==v and float(r["g"])==2]
    a.plot([float(r["degrees"]) for r in rows],[float(r["closed"]) for r in rows],
           color=c,label=l,lw=2,ls="--" if v==0 else "-")
a.set(xlabel="Intervening angle (degrees)",ylabel="Quiet probability",xticks=[0,45,90,135,180],ylim=(.37,1.05))
a.legend(frameon=False,fontsize=9,loc="lower center",bbox_to_anchor=(.5,.02))
a.set_title("A   Same perfect return",loc="left",weight="bold",pad=11)
a=ax[1]
rows=read("echo-broken")
a.axhspan(1,1.06,color="#fff1e9")
a.axhline(1,ls=":",color=gray)
for k,c,l in [("exact",blue,"Valid half"),("invalid",orange,"Altered correlation"),("loss",green,"Loss between drives")]:
    a.plot([float(r["delta"]) for r in rows],[float(r[k]) for r in rows],
           color=c,label=l,lw=2)
a.text(.025,1.034,"Impossible",color=orange,fontsize=10)
a.set(xlabel="Offset from 90° (radians)",ylabel="Claimed probability",ylim=(.825,1.058),xticks=[-.15,0,.15])
a.legend(frameon=False,fontsize=9,loc="lower left")
a.set_title("B   Nudge the angle",loc="left",weight="bold",pad=11)
a=ax[2]
u=np.linspace(0,1,200)
q=2/np.sqrt(4+u*(2-u)*2.25)
s=q*u*(1-u)*2.25/(4+u*(2-u)*2.25)
a.plot(u,q-.8,color=blue,label="Quiet excess above 0.8",lw=2.2)
a.plot(u,s,color=green,label="Weak tap slope",lw=2.2)
a.set(xlabel="Effective transmission",ylabel="Single-drive diagnostic",ylim=(-.01,.225))
a.legend(frameon=False,loc="upper right",fontsize=9)
a.set_title("C   Calibrate separately",loc="left",weight="bold",pad=11)
fig.text(.032,.04,"All solid curves use exact scans. The altered example fits one drive and a perfect return, then asks for more than 100% silence near the peak.",color=gray,fontsize=10)
fig.savefig(ROOT/"echo.png",dpi=180)
