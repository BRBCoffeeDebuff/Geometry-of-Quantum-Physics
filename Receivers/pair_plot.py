"""The allowed receiver polygon and its contraction toward perfect disagreement."""
from common import ROOT,read,style,blue,green,orange,gray,ink
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,6.1))
fig.subplots_adjust(left=.085,right=.967,top=.73,bottom=.22,wspace=.29)
fig.text(.035,.926,"Two halves of a wave, sent to a random pair of receivers",weight="bold",size=16)
fig.text(.035,.85,"Each receiver can have its own sensitivity. How many answers must change if the light reaches it by the other arm?",color=gray)
rows=[r for r in read("pair-curves") if r["m"]=="4"]
x,y=[100*np.array([float(r[k]) for r in rows]) for k in ("zero","double")]
a.fill_between(x,y,100-x,color="#d8ede7")
a.plot(x,y,lw=2,color=green)
a.scatter(x,y,color=green,s=36)
a.text(31,30,"One answer per receiver",weight="bold",color=green,ha="center",size=10)
a.text(31,26,"for either arm",color=green,ha="center")
u=[r for r in read("pair-models") if r["model"]=="source"]
z,c,e=[float(u[2][k]) for k in ("zero","both","using_both")]
a.plot([0,100*z/(1-e)],[0,100*c/(1-e)],c=orange,lw=2.6)
a.scatter([100*z],[100*c],c=orange,s=52,zorder=4)
a.scatter(100*z/(1-e),100*c/(1-e),edgecolors=orange,facecolors="white",s=60,zorder=3,lw=1.8)
a.annotate("Prediction",xy=(z*100,c*100+.7),xytext=(10,8.8),color=orange,size=10,
           arrowprops=dict(arrowstyle="->",color=orange))
a.annotate("First possible fit",xy=(48.5,1.8),xytext=(37,10.9),color=orange,size=10,
           arrowprops=dict(arrowstyle="->",color=orange))
a.set(xlim=(-1,58),ylim=(-2,40),xticks=np.arange(0,56,10),yticks=np.arange(0,41,10),
      xlabel="Neither selected receiver reports (%)",ylabel="Both report (%)")
a.set_title("Four receivers   /   all launches",loc="left",pad=13,weight="bold",size=12)
for key,label,col in (("using_both","Use misses and doubles separately",blue),
                      ("using_score","Use the single-report rate",green)):
    t=np.array([float(r[key])*100 for r in u])
    m=np.array([int(r["m"]) for r in u])
    b.plot(m,t,"o-",markersize=4.5,lw=2.1,color=col,label=label)
    b.text(4.25,t[2]-3.7,f"{t[2]:.1f}%",color=col,weight="bold",size=10)
b.set(xlim=(1.85,17),ylim=(-2,80),xlabel="Number of available receivers",
      ylabel="Minimum share of changed answers (%)",xticks=[2,4,6,8,10,12,14,16])
b.set_title("Allow the arms to be distinguishable",loc="left",pad=13,weight="bold",size=12)
b.legend(frameon=False,loc="lower right",fontsize=9.8)
fig.text(.035,.04,"The orange point is predicted for 97% single photons, 2% vacuum and 1% pairs at 80% efficiency. The hidden answers are model variables.",size=10,color=gray)
fig.savefig(ROOT/"pair.png",dpi=180)
