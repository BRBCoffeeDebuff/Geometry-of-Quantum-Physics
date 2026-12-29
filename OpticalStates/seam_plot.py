"""The two sign choices and the price of normalizing a glued sheet."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
fig=plt.figure(figsize=(12,5.5))
fig.subplots_adjust(top=.74,bottom=.21,left=.075,right=.966)
gs=fig.add_gridspec(2,2,width_ratios=[1,1.12],wspace=.3,hspace=.53)
fig.text(.04,.91,"What happens when a pulse meets its reflection?",weight="bold",size=17)
fig.text(.04,.833,"Both recordings have the same energy. The minimum cost depends on the sign of the reflected half.",size=11)
t=np.linspace(-3.35,3.35,671)
f=np.maximum(0,1-abs(t-2))
for j,(sgn,color,title) in enumerate([(1,blue,"Same sign on the integrated trace"),(-1,orange,"Opposite signs on the integrated trace")]):
    a=fig.add_subplot(gs[j,0])
    a.axhline(0,color=gray,lw=.7)
    a.axvline(0,color=gray,lw=1,ls=':')
    a.plot(t,f+sgn*f[::-1],color=color,lw=2.4)
    a.set_xlim(-3.4,3.4)
    a.set_ylim(-1.12,1.12)
    a.set_yticks([-1,0,1])
    a.set_ylabel("Trace")
    a.set_title(title,loc='left',size=11)
    if j==1:
        a.set_xlabel('Time in pulse half-widths')
    else:
        a.set_xticks([])
b=fig.add_subplot(gs[:,1])
r=[x for x in read('seam-data') if x["scale"]=='1' and float(x["gap"])<=10]
x=[float(z["gap"]) for z in r]
b.axhline(100*np.exp(-2),lw=1,color=gray,ls='--')
for k,col,name,dy in [('together',blue,'Same sign',.32),('opposite',orange,'Opposite signs',-.59)]:
    y=[float(z[k])*100 for z in r]
    b.plot(x,y,marker="o",color=col,lw=2.15,ms=5)
    b.text(2.15,y[3]+dy,f'{name}   {y[3]:.2f}%',color=col,fontsize=10)
b.text(6.5,13.08,'Independent pulses',color=gray,size=9)
b.set_title("Predicted chance of silence",loc='left',size=12)
b.set_xlim(0,10.35)
b.set_ylim(10.6,16.8)
b.set_xlabel("Gap between the two traces")
b.set_ylabel("Probability per launch (%)")
fig.text(.043,.045,"The example at left has a gap of two. Each isolated pulse has a 36.79% chance of silence under the assumed optical calibration.",size=10,color=gray)
fig.savefig(ROOT/"seam.png",dpi=180)
