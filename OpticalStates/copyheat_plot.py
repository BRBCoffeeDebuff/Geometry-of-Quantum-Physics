"""47E. Price of keeping the phase while copying a path."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.8))
t=read('copyheat-scan')
for k,c in [(1,blue),(2,green),(3,orange)]:
    s=[r for r in t if int(float(r['copies']))==k]
    a.plot([float(r['remaining']) for r in s],[float(r['price']) for r in s],lw=2.4,
           c=c,label=f"{k} observer"+("s" if k>1 else ""))
    a.axvline(np.exp(-k/2),ls=':',lw=1,c=c)
a.scatter([np.exp(-2)],[1.24645048],c=green,zorder=4)
a.set(xlabel="Minimum remaining visibility",ylabel=r"Excess signal energy / $k_{\rm B}\Theta$",
      xlim=(0,.72),ylim=(0,4.3))
a.legend(loc="upper right",frameon=False,fontsize=9.5)
a.set_title("Each observer needs a readable signal",loc="left",weight="bold",fontsize=11.8)
r=read("copyheat-test")[0]
a0,a1,a2=map(float,[r['product_opt'],r['price'],r['seed']])
b.barh([1,0],[a0,a1],height=.42,color=blue,label="Signal")
b.barh([0],[a2],height=.42,left=a1,color=orange,label="Preparing noise")
for i,v in enumerate([a1,a0]):
    b.text(.5*v,i,f"{v:.3f}",color='white',weight='bold',ha="center",va="center")
b.text(a1+.5*a2,0,f"{a2:.3f}",color='white',weight='bold',ha="center",va="center")
b.set_yticks([0,1],['Shared noise','Independent'])
b.set(xlabel=r"Energy and preparation cost / $k_{\rm B}\Theta$",xlim=(0,1.82),ylim=(-.53,1.84))
b.legend(loc="upper left",ncol=2,frameon=False,fontsize=9.5)
b.set_title("One shared source shifts the cost",weight="bold",loc="left",fontsize=11.8)
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"copyheat.png",dpi=180)
