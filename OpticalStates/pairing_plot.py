"""Plot measured-mode slopes from full forward and reverse optical products."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from common import style,ROOT,read,blue,gray,green,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,5.1),sharey=True)
fig.subplots_adjust(left=.077,right=.973,top=.725,bottom=.216,wspace=.12)
fig.text(.055,.91,"A test for phase errors that preserve total volume",size=16,weight="bold")
fig.text(.055,.838,"Start with empty inputs, run the reverse, mix in a spare mode and run forward. Zero angle restores the empty input.",size=11)
rows=read("pairing-words")
for ax,rule,sub in [(a,"volume","Original prescription"),(b,"lower","After reducing the blank response by half")]:
    ax.axhspan(100,101,color="#fae9df")
    ax.axhline(100,color=gray,lw=.7)
    for tag,n,c,name,ls in [(rule,1,blue,"One pass","-"),(rule,2,green,"Two passes","--"),(rule,3,orange,"Three passes","-")]:
        z=[r for r in rows if r["rule"]==tag and int(r["passes"])==n]
        x=[float(r["angle"]) for r in z]
        y=[100*float(r["quiet"]) for r in z]
        ax.plot(x,y,color=c,lw=2,ls=ls,label=name)
        if n==3:
            ax.scatter([x[5]],[y[5]],color=c,s=22)
            ax.text(x[5]+.007,y[5]+.03,f"{y[5]:.2f}%",color=c,fontsize=10)
    ax.set_title(sub,loc="left",fontsize=12,pad=10)
    ax.set_xlabel("Signed mixer angle (rad)")
    ax.set_xlim(-.1,.1)
    ax.set_ylim(96,101.12)
    ax.set_xticks([-.1,-.05,0.,.05,.1])
    ax.xaxis.set_major_formatter(FormatStrFormatter("%.2f"))
    ax.grid(axis="y",alpha=.16)
a.set_ylabel("Predicted silence (%)")
a.legend(frameon=False,loc="lower left",fontsize=10)
b.text(-.092,100.73,"Above 100% is impossible",color=orange,fontsize=10)
fig.text(.053,.046,"Calculated examples with determinant one. The first also fails a separate tap test. Reducing the response removes that particular failure.",fontsize=10,color=gray)
fig.savefig(ROOT/"pairing.png",dpi=180)
