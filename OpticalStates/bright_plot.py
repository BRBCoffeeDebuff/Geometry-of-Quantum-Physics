"""39E. The chord, tangent, and an observable upper bound with variable action."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,green,orange,gray,ink,ROOT

style(plt)
data=read('bright-data')
r=read('bright-test')[0]
fig,(ax,bx)=plt.subplots(1,2,figsize=(12,5.2))
fig.subplots_adjust(top=.72,bottom=.225,left=.08,right=.972,wspace=.28)
fig.text(.038,.91,"How bright must a classical pulse be?",weight="bold",fontsize=19)
fig.text(.038,.835,"The starting energy may vary from launch to launch. A continuous trajectory has to pass through intermediate momenta.",color=gray)
x=np.linspace(-.08,1.06,401)
ax.plot(x,x*x,color=blue,lw=2.4)
ax.plot(x,x,color=green,lw=1.9)
ax.axhline(0,color=orange,lw=2)
ax.scatter([0,1],[0,1],color=ink,s=34,zorder=7)
ax.text(.11,.54,"Chord to one",color=green,fontsize=10.5)
ax.text(.59,.22,"Kinetic energy",color=blue,fontsize=10.5)
ax.text(.32,-.11,"Tangent at rest",color=orange,fontsize=10.5)
ax.set(xlim=(-.05,1.05),ylim=(-.17,1.14),xticks=[0,.25,.5,.75,1.],yticks=[0,.25,.5,.75,1.],
       xlabel="Receiver momentum change",ylabel="Energy in reference units")
ax.set_title("The two resonance conditions",weight="bold",fontsize=12,pad=12,color=ink)
m=float(r['Jmin'])
bx.axvspan(-.1,m,color='#dfefe9')
bx.axvline(m,color=green,ls='--',lw=1.45)
bx.text(m-.16,.98,"Cut at ≈4.126",ha='right',fontsize=10,color=green)
bx.text(m-.16,.872,"hits excluded",ha='right',fontsize=10,color=green)
bx.axhline(.5,color=orange,ls='--',lw=1.4)
bx.text(.13,.546,"Half-step test",color=orange,fontsize=10)
for i,row in enumerate(data):
    a=float(row['action'])
    if a>8:continue
    vals=[float(r['k']) for r in read('bright-scan') if float(r['action'])==a]
    bx.scatter([a]*len(vals),vals,color=blue,s=12,alpha=.71)
bx.set(xlim=(-.18,8.3),ylim=(-.17,1.14),xlabel="Initial wave action",ylabel="Final momentum change",
       xticks=np.arange(9))
bx.set_title("Computed outcomes at 32 phases",weight="bold",fontsize=12,pad=12,color=ink)
fig.text(.038,.052,"For an initially stationary receiver and the specified sweep at strength 1/128. The shaded exclusion holds for every phase.",color=gray,fontsize=10)
fig.savefig(ROOT/'bright.png',dpi=180)
