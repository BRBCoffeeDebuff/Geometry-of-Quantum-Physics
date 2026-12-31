"""Plot sensitivity to the weakest process direction and two matched linear fits."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from common import ROOT, read, style, blue, ink, gray, green, orange

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,5.95),gridspec_kw={"width_ratios":[1.2,1]})
fig.subplots_adjust(left=.09,right=.98,bottom=.257,top=.714,wspace=.22)
fig.text(.042,.92,"How much can a surface learn from polarization?",weight="bold",size=16)
fig.text(.042,.843,"Four responses are needed between the endpoints. Two suffice if every source and analyzer uses linear polarization.",color=gray)
data = read("surface-data")
angle = np.linspace(0,180,601)
z = np.cos(np.deg2rad(angle))
for x,c in ((.35,blue),(.61,orange),(1.,green)):
    u = x*(1-z)
    h = u*u/(4*(1+u))
    a.plot(angle,100*h*(1-abs(z))/(1+z*z+4*h),label=f"{x:.2f}",color=c,lw=2.3)
    q = [row for row in data if float(row["x"])==x]
    a.scatter([float(r["degrees"]) for r in q],[100*float(r["e0"])/sum(float(r[f"e{i}"]) for i in range(4)) for r in q],color=c,s=22,clip_on=False)
a.set(xlim=(0,180),ylim=(0,9),xticks=range(0,181,30),xlabel="Scattering angle (degrees)",ylabel="Smallest eigenvalue / trace (%)")
a.grid(axis="y",alpha=.18)
a.legend(title="Incident energy / rest energy",loc="upper left",frameon=False,fontsize=9.6,title_fontsize=9.6,ncols=3,columnspacing=.9,handlelength=1.45)
a.set_title("How visible is the fourth response?",size=12,loc="left",weight="bold",pad=13)
m = np.array([float(r["difference"]) for r in read("surface-probes")]).reshape(4,4)*100
b.imshow(m,cmap=LinearSegmentedColormap.from_list("delta",[blue,"#eef4f6",orange]),vmin=-5,vmax=5)
marks = ["0°","90°","45°","Circular"]
b.set(xticks=range(4),xticklabels=marks,yticks=range(4),yticklabels=marks,xlabel="Input",ylabel="Analyzer")
b.set_xticks(np.arange(.5,3.),minor=True)
b.set_yticks(np.arange(.5,3.),minor=True)
b.grid(which="minor",lw=2,color="white")
b.tick_params(axis="both",which="both",length=0)
for spine in b.spines.values():
    spine.set_visible(False)
for i in range(4):
    for j in range(4):
        v=m[i,j]
        b.text(j,i,"0" if abs(v)<1e-6 else f"{v:+.1f}",ha="center",va="center",
               weight="bold" if abs(v)>.1 else "normal",color="white" if v<-4 else ink)
b.set_title("Fit minus electron, in percentage points",size=11.65,loc="center",weight="bold",pad=13)
fig.text(.044,.089,"Right, a 90° scattering emulator with incident energy equal to the rest energy. Angles on its polarizers start perpendicular to the plane.",size=9.55,color=gray)
fig.text(.044,.043,"Only two of these 16 transmission probabilities change for this particular fit. Both involve a linear and a circular setting.",size=9.55,color=gray)
fig.savefig(ROOT/"surface.png",dpi=180)
