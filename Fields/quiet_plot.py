"""Show the waveforms and the scaled frequency cost, not a fitted trend."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
read=lambda name:np.genfromtxt(root/f"quiet-{name}.csv",names=True,delimiter=",",dtype=None,encoding="utf-8")
modes=read("profiles")
edge=read("edge")
ink,blue,orange,green = "#172f46","#4c5da4","#b24a1e","#007462"
plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx)=plt.subplots(1,2,figsize=(13,6))
fig.subplots_adjust(left=.082, right=.97, bottom=.22,top=.72,wspace=.30)
fig.text(.063,.905,"How quiet can a short observation be?",size=21,weight="bold")
fig.text(.063,.837,"Two wave components define one local oscillator. Reducing its vacuum response requires higher physical frequencies.",size=12)
ax.set_title("A mode confined to the listening window",weight="bold",size=12,pad=14,loc="left")
row=modes[0]
s=np.linspace(-8,8,2001)
t=np.tanh(s/2)
g=np.exp(-.5*(s*row["sigma"])**2-1j*row["carrier"]*s)
g=g-row["squeeze"]*g.conj()
ax.plot(t,g.real,color=blue,label="Real part",lw=2.7)
ax.plot(t,g.imag,color=orange,label="Imaginary part",lw=2.7)
ax.axhline(0,color=ink,lw=.6,zorder=0)
ax.set_ylim(-1.1,1.22)
ax.set_xlabel("Physical time / window radius")
ax.set_ylabel("Relative input weight")
ax.grid(alpha=.17)
ax.legend(frameon=False,loc="upper right",fontsize=10)
ax.text(-.96,-.98,"Vacuum response   0.101%",size=11,weight="bold")
bx.set_title("The cost beyond the leading logarithm",weight="bold",size=12,pad=14,loc="left")
eig=read("eigen")[-1]["lowest"]
bx.axhline(eig,color=ink,ls="--",lw=1.5)
ex=edge[(edge["family"]=="airy") & (edge["step"]==.03125)]
bx.plot(ex["b"],ex["excess_scaled"],"o-",color=green,lw=2.4)
bx.set_xscale("log",base=2)
bx.set_xticks(ex["b"],[str(int(b)) for b in ex["b"]])
bx.set_ylim(2.876,2.978)
bx.set_xlabel(r"Cube root of the noise parameter   $a^{1/3}$")
bx.set_ylabel(r"Extra frequency cost   $(C-2a)/a^{1/3}$")
bx.grid(axis="y",alpha=.17)
bx.text(17,2.953,"Predicted limit   2.94583",weight="bold",size=11)
bx.text(15,2.897,"Calculated pulse family",color=green,weight="bold",size=11)
fig.text(.063,.083,r"Left   /   A test pulse.      Right   /   Smoothed Airy profiles, with vacuum budget $e^{-2\pi a}$ and combined frequency cost $C$.",fontsize=11)
fig.text(.063,.036,"The right panel tests a mathematical limit. Its smallest probabilities lie far beyond ordinary detector calibration.",fontsize=10.5)
fig.savefig(root/"quiet.png",dpi=165)
