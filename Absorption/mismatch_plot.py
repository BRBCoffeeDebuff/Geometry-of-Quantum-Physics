"""Show the bright-wave failure and the measured tail that catches it."""
import matplotlib.pyplot as plt
import numpy as np
from mismatch import bright,L,A,D
from grid import f
from common import ROOT,read,style,ink,blue,green,gray,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.5,4.95))
fig.subplots_adjust(top=.72,bottom=.19,left=.075,right=.95,wspace=.48)
x=np.linspace(0,np.pi,701)
e,y,u,amp=bright(x,D)
a.plot(x/np.pi,y/1e6,lw=2.8,c=blue)
a.set_xlabel("Common angle in half turns")
a.set_ylabel("Late reading in millions",c=blue)
a.axhline(0,ls=":",c=gray)
a.set_ylim(-8.5,8.5)
t=a.twinx()
t.spines["right"].set_visible(True)
t.plot(x/np.pi,u,c=orange,lw=2.4)
t.set_ylim(-2.3,2.3)
t.set_ylabel("Difference after mixing",c=orange)
t.tick_params(axis="y",colors=orange)
a.tick_params(axis="y",colors=blue)
a.set_title("A tiny mismatch between axes",loc="left",pad=12,size=12)
rows=read("mismatch-sample")
data=[float(rows[i]["low"]) for i in (0,2)]
b.bar([0,1],data,color=[green,orange],width=.6)
b.set_xticks([0,1],["Intended pulse","Bright control"])
b.axhline(-.044,c=gray,ls="--")
b.set(ylim=(-.32,.04),ylabel="Mean lower score")
b.text(.49,.01,"Dashed line at −.044",ha="center",color=gray,fontsize=10)
b.text(0,data[0]-.024,"No alarms",ha="center",color=green,weight="bold")
b.text(1,data[1]-.024,"All alarms",ha="center",color=orange,weight="bold")
b.set_title("Both cross the score threshold",loc="left",pad=12,size=12)
b.set_xlim(-.55,1.55)
fig.text(.05,.92,"Keep the original readings before subtracting them",size=17,weight="bold")
fig.text(.05,.84,"The same small difference can come from very large inputs. Too many alarms make the test inconclusive.",c=gray)
fig.savefig(ROOT/"mismatch.png",dpi=180)
