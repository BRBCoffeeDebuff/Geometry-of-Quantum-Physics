"""Keep the waiting time visible as the transfer becomes nearly sharp."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.8))
fig.subplots_adjust(left=.075,right=.97,top=.70,bottom=.18,wspace=.31)
fig.text(.05,.905,"A nearly fixed energy change can still send a signal later",weight="bold",size=17)
fig.text(.05,.817,"Three spins at a fixed temperature. All source outcomes count. The links stay on during preparation and propagation.",color=gray)
data=read("arrival-data")
col=lambda r,k:np.array([float(q[k]) for q in r])
for g,color in ((.3,orange),(.1,blue),(.02,green),(0.,gray)):
    r=[q for q in data if q["case"]==str(g)]
    a.plot(col(r,"time"),col(r,"difference"),color=color,lw=2,label=f"g = {g:g}")
a.set(xlabel="Elapsed time",ylabel="Change in last-spin probability",xlim=(0,12),ylim=(-.02,.66))
a.legend(frameon=False,ncol=1,loc="upper left",fontsize=10)
a.set_title("The deadline matters",size=12,pad=13)
r=read("arrival-times")[::-1]
time=col(r,"time")
b.barh(np.arange(3),time,height=.46,color=[orange,blue,green])
b.set_yticks(np.arange(3),[f'g = {q["g"]}' for q in r])
b.invert_yaxis()
b.set(xlabel="Time to the first perfect occupation transfer",xlim=(0,149))
for i,(x,y) in enumerate(zip(time,col(r,"difference"))):
    b.text(x+2,i,f"{x:.1f}",va="center",color=ink,weight="bold")
b.set_title("All three nonzero links eventually work",size=12,pad=13)
b.text(55,.35,"The last-spin probability rises\nby 58 to 60 percentage points.",size=10,color=gray)
fig.savefig(ROOT/"arrival.png",dpi=180)
