"""The finite frequency argument and what an azimuthal control can fake."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT
from square import shape,TSTAR

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(a,b,c)=plt.subplots(1,3,figsize=(15.,6.25),gridspec_kw={"width_ratios":[.91,.96,1.]})
fig.subplots_adjust(left=.047,right=.967,bottom=.245,top=.71,wspace=.363)
fig.text(.04,.90,"Four tagged waves, one angle law",size=21,weight="bold")
fig.text(.041,.825,"Assume each tag has its own response to angle. Can changing the distant setting leave the local statistics unchanged?",size=12.2,color=gray)
a.set_title("Exchange one pair",loc="left",weight="bold",pad=16)
u=shape(TSTAR)
rows=np.genfromtxt(ROOT/"axes-settings.csv",delimiter=",",names=True)
for i,j in enumerate((2,3)):
    y=np.array([rows[j][q] for q in 'abcd'])
    a.bar(np.arange(4)+.34*(i-.5),y,width=.305,color=[blue,orange][i],label=["Axis 1","Axis 2"][i])
a.set(ylim=(-.95,1.14),yticks=[-.8,-.4,0,.4,.8],xticks=np.arange(4),xticklabels=list('abcd'),
      ylabel="Cosine to the tagged direction",xlabel="Tag directions")
a.axhline(0,color=ink,lw=.9)
a.legend(fontsize=9.8,ncol=2,loc="upper center",columnspacing=1,frameon=False,handlelength=1.1)
b.set_title("Predicted response",loc="left",weight="bold",pad=16)
angle=np.linspace(0,180,300)
b.plot(angle,.5+.5*np.cos(angle*np.pi/180),lw=2.8,color=green)
b.scatter([0,90,180],[1,.5,0],color=green,s=41,zorder=4)
b.set(ylim=(-.03,1.035),xlim=(-3,183),xticks=[0,45,90,135,180],
       xlabel="Angle on the sphere (degrees)",ylabel="Chance of A given a tag")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.text(21,.27,"Same curve for\nall four tags",color=green,weight="bold")
c.set_title("How the test can fail",loc="left",weight="bold",pad=16)
for i,(lab,y) in enumerate([("North",[.375,.125,.5]),("South",[.125,.375,.5])]):
    c.bar(np.arange(3)+.34*(i-.5),y,width=.305,color=[blue,orange][i],label=lab)
c.set(ylim=(0,.625),xticks=[0,1,2],xticklabels=["+ and A","− and A","All A"],ylabel="Probability per launch",xlabel="Azimuthal control at 90°")
c.yaxis.set_major_formatter(PercentFormatter(1,0))
c.legend(fontsize=9.8,ncol=2,loc="upper center",columnspacing=1,frameon=False,handlelength=1.1)
for p in (a,b,c):
    p.grid(color="#ced9e1",lw=.65,axis="y")
    p.set_axisbelow(True)
fig.text(.04,.09,"The two axes on the left exchange a and b while leaving c and d unchanged in projection. Repeating that comparison fixes the tag weights.",size=10.8)
fig.text(.04,.045,"On the right, both analyzer directions are perpendicular to a and b. An extra directional dependence changes joint readings but keeps the total.",size=10.5,color=gray)
fig.savefig(ROOT/"axes.png",dpi=165)
