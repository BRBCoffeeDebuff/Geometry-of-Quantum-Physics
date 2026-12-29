"""40E. The time weights and the reversal test."""
import numpy as np
from common import read,style,ROOT,green,gray,blue,orange
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.0,5.65))
fig.subplots_adjust(top=.737,bottom=.222,left=.075,right=.965,wspace=.28)
fig.text(.034,.916,"Two shapes, one choice of phase",fontsize=19,weight="bold")
fig.text(.034,.845,"Keep the pulse and drives fixed. Change which combination of the two probes gives the signal.",color=gray)
rows=read("paircost-shapes")
t=[float(r["t"]) for r in rows]
a.axhline(0,color=gray,lw=.8)
for key,col,lab in [("a",blue,"Even weight"),("b",green,"Odd weight")]:
    a.plot(t,[float(r[key]) for r in rows],lw=2.5,color=col,label=lab)
a.set(xlim=(0,1),ylim=(-.17,.24),xlabel="Time in pulse durations",ylabel="Weight in the selected amplitude")
a.set_title("One weight changes sign at midpoint",weight="bold",pad=11,fontsize=12)
a.legend(loc="upper left",frameon=False,fontsize=9.5)
rows=[r for r in read("paircost-data") if float(r["width"])==.02 and float(r["E"])==.1]
x=np.arange(2)
for key,col,offset,lab in [("joint",green,-.17,"Successes on photons"),("dark",orange,.17,"Signals on blanks")]:
    y=[10000*float(r[key]) for r in rows]
    b.bar(x+offset,y,.32,color=col,label=lab)
    for j,v in enumerate(y):
        b.text(j+offset,v+4,f"{v:.1f}",ha="center",color=col,weight="bold",fontsize=10)
b.set(xticks=x,xticklabels=["Selected phase","Reversed phase"],ylabel="Events per 10,000 launches of each input",ylim=(0,211))
b.set_title("Reversing the phase reverses the advantage",pad=11,weight="bold",fontsize=12)
b.legend(frameon=False,ncols=2,loc="upper center",fontsize=9)
fig.text(.034,.05,"Success requires a signal and vacuum on the whole outgoing line. The calculated mean energy added by either setting is 0.098 ℏ/τ.",color=gray,fontsize=9.7)
fig.savefig(ROOT/"paircost.png",dpi=180)


mesh=read("paircost-mesh")
xy=np.array([[float(r["x"]),float(r["y"])] for r in mesh]).reshape(33,256,2)
fig,axes=plt.subplots(1,3,figsize=(12.,4.85))
fig.subplots_adjust(top=.704,bottom=.175,left=.037,right=.978,wspace=.22)
fig.text(.039,.89,"How the same loop changes the noise",weight="bold",fontsize=19)
fig.text(.039,.804,"Fill the two wave histories from the boundary. Reversing one sign leaves the stretching unchanged and flips the signed area.",color=gray)
for ax,sign,heading,sub,col in zip(axes,[1,-1,0],["Forward loop","Reflected loop","One weight alone"],
              ["0.08897 − 0.07897 = 0.01000","0.08897 + 0.07897 = 0.16794","0.05043 − 0 = 0.05043"],[green,orange,blue]):
    X=xy[:,:,0]
    Y=xy[:,:,1]*sign
    for j in range(0,256,8):
        ax.plot(X[:,j],Y[:,j],color=col,lw=.7,alpha=.6)
    for i in range(2,32,3):
        ax.plot(np.r_[X[i],X[i,0]],np.r_[Y[i],Y[i,0]],color=col,lw=.75,alpha=.65)
    ax.plot(X[-1],Y[-1],color=col,lw=2.3)
    if sign:
        for j in [0,36,220]:
            ax.annotate("",(X[-1,j+2],Y[-1,j+2]),(X[-1,j-2],Y[-1,j-2]),
                        arrowprops=dict(color=col,arrowstyle="-|>",mutation_scale=16,lw=1.7))
    else:
        for j in [1,-1]:
            ax.annotate("",(.108+j*.058,j*.014),(.108-j*.058,j*.014),
                        arrowprops=dict(color=col,arrowstyle="-|>",mutation_scale=15,lw=1.5))
        ax.text(.105,.047,"Out and back",ha="center",fontsize=10,color=gray)
    ax.plot(0,0,"o",color=gray,ms=5)
    ax.set(xlim=(-.036,.245),ylim=(-.14,.14),aspect="equal")
    ax.axis("off")
    ax.set_title(heading,weight="bold",color=col,fontsize=13)
    ax.text(.5,-.049,sub,ha="center",transform=ax.transAxes,weight="bold",fontsize=10.5)
fig.text(.039,.04,"Stretching minus twice the signed area gives the leading blank probability per energy scale. The grid is a mathematical construction.",fontsize=9.8,color=gray)
fig.savefig(ROOT/"paircost-loop.png",dpi=180)
