import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.7,4.2),layout="constrained")
r=read("spectralprice-data")
for name,label,color in [("trial","Half-transfer trial",blue),("single","One harmonic",green),
                          ("riding","Harmonic follows carrier",orange)]:
    z=[t for t in r if t["name"]==name]
    L=[int(t["L"]) for t in z]
    axes[0].loglog(L,[max(1e-14,abs(float(t["physical_abs"])-float(t["ideal_abs"]))) for t in z],
                    "o-",ms=4,color=color,label=label)
    axes[1].semilogx(L,[float(t["physical2"])/float(t["ideal2"]) for t in z],
                     "o-",ms=4,color=color,label=label)
axes[0].loglog(L,[.25*(1+2**.5)/l for l in L],":",color=gray,label="Uniform allowance")
axes[0].set(title="The absolute shift becomes reliable",xlabel="Carrier index",ylabel="Error in mean absolute sideband order")
axes[0].legend(frameon=False,fontsize=8,loc="lower right",bbox_to_anchor=(1,.10))
axes[1].set(title="The squared shift can stay wrong",xlabel="Carrier index",ylabel="Positive-ladder result / envelope prediction",ylim=(0,1.15))
axes[1].legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"spectralprice.png",dpi=180)
