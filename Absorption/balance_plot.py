"""Compare movement and net change and show the ongoing cost."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,orange,green,gray
from balance import rate

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10,4.85),gridspec_kw={"width_ratios":[1.2,1]})
fig.subplots_adjust(top=.72,bottom=.16,left=.075,right=.97,wspace=.27)
# After 20 consecutive A payments, 20 consecutive B payments.
x = [1.]
net,gross = [0.],[0.]
for bit in [1]*20+[0]*20:
    y = x[-1]+.5-bit
    x.append(min(1,max(0,y)))
    net.append(net[-1]+x[-1]-y)
    gross.append(gross[-1]+abs(x[-1]-y))
a.plot(gross,color=orange,lw=2.8,label="Both directions")
a.plot(net,color=blue,lw=2.8,ls="--",label="Net to A")
a.legend(frameon=False,loc="upper left")
a.set(xlim=(0,40),ylim=(-1,20),xlabel="Launch number",ylabel="Transferred energy in units")
a.set_title("A receives 20, then B receives 20",loc="left",fontsize=12,pad=13)
a.text(38,18.6,"18",ha="right",color=orange,weight="bold")
a.text(38,.1,"0",ha="right",color=blue,weight="bold")
k = np.linspace(0,4,401)
b.plot(k,[rate(v) for v in k],color=blue,lw=2.6)
t = read("balance-data")
b.scatter([float(r["K"]) for r in t],[float(r["free_mean"]) for r in t],
          color=green,zorder=4,s=50,ec="white")
b.annotate("One unit stored per site\n1/6 moves per launch",xy=(1,1/6),
           xytext=(1.18,.335),arrowprops={"arrowstyle":"->","color":ink})
b.set(xlim=(-.15,4.14),ylim=(0,.54),xlabel="Capacity of each store",ylabel="Units per launch")
b.set_title("Independent fair destinations",loc="left",fontsize=12,pad=13)
for ax in a,b:
    ax.grid(axis="y",alpha=.17)
fig.text(.05,.92,"The two lamps can settle their debts and still move energy",weight="bold",size=16)
fig.text(.05,.835,"Half a unit arrives on each side. Right panel shows the long-run minimum and 4,096-gate means.",color=gray)
fig.savefig(ROOT/"balance.png",dpi=180)
