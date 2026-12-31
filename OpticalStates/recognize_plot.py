"""39U. A nearly optimal amplitude measurement and a poor photon counter."""
import matplotlib.pyplot as plt
from common import read,style,ROOT,green,blue,gray,orange
import numpy as np
style(plt)
fig,(a,c)=plt.subplots(1,2,figsize=(11.8,5.5),gridspec_kw={"width_ratios":[1.12,1]})
fig.subplots_adjust(top=.735,bottom=.222,left=.069,right=.966,wspace=.27)
fig.text(.035,.91,"How many photons would this meter recognize?",fontsize=19,weight="bold")
fig.text(.035,.833,"Allow 100 false alarms per million blanks. The same pulse and meter that read a signed amplitude well miss most single photons.",color=gray)
r=read("recognize-data")[1]
z=np.linspace(-5,5,801)
u=np.exp(-z*z/2)/np.sqrt(2*np.pi)
h=float(r["threshold"])
eta=(float(r["position"])-float(r["dark"]))*np.sqrt(2*np.pi)*np.exp(h*h/2)/(2*h)
for x,col,l in [(u,gray,"Vacuum"),(u*(1+eta*(z*z-1)),blue,"One photon")]:
    a.plot(z,x,color=col,lw=2.3,label=l)
for i in [-1,1]:
    a.axvspan(i*h,i*5,color=orange,alpha=.12)
    a.axvline(i*h,color=orange,lw=1,ls="--")
    a.text(i*4.43,.19,"Yes",color=orange,rotation=90,weight="bold",fontsize=10,ha="center")
a.set(xlim=(-5,5),ylim=(0,.45),xlabel="Pointer position in blank standard deviations",ylabel="Probability density",xticks=[-4,-2,0,2,4])
a.set_title("Which positions count as a hit?",pad=11,fontsize=12,weight="bold")
a.legend(loc="upper right",bbox_to_anchor=(.905,.94),fontsize=9,frameon=False)
for k,i,col,name in [("diagonal",3,gray,"Level alone"),("position",2,blue,"Position"),("quantum_lower",1,green,"Best pointer test"),("sharp",0,orange,"Ideal quadrature")]:
    x=float(r[k])*1.e6
    c.barh(i,x,height=.52,color=col)
    c.text(32,i,name,color="white",va="center",weight="bold",fontsize=10)
    c.text(x+25,i,f"{x:,.0f}",va="center",weight="bold",color=col)
c.set(xlabel="Expected hits per million photon trials",xlim=(0,1610),ylim=(-.63,3.63),yticks=[])
c.spines["left"].set_visible(False)
c.set_title("Same false-alarm limit",pad=11,fontsize=12,weight="bold")
fig.text(.035,.05,"The last bar allows an exact reading of the coupled field component. A perfect counter with access to the entire optical mode would see every photon.",color=gray,fontsize=9.7)
fig.savefig(ROOT/"recognize.png",dpi=180)
