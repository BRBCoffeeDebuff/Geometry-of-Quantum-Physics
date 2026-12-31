"""Three scan directions miss a circulating change in a count table."""
from common import ROOT,style,read,blue,orange,gray,ink
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.6),gridspec_kw={"width_ratios":[.9,1.1]})
fig.subplots_adjust(left=.05,right=.963,top=.715,bottom=.16,wspace=.24)
fig.text(.044,.912,"Two different assignments can hide in identical histograms",weight="bold",size=15.7)
fig.text(.044,.824,"The changes cancel along every row, column and line of fixed total. Extra smoothing reveals them.",color=gray)
r=read("ports-data")
d=np.array([float(v["change"]) for v in r]).reshape(3,3)
a.imshow(d,cmap=LinearSegmentedColormap.from_list("diff",[blue,"#eef3f6",orange]),vmin=-.02,vmax=.02)
for i in range(3):
    for j in range(3):
        x=d[i,j]
        a.text(j,i,("+2" if x>0 else "−2" if x<0 else "0"),ha="center",va="center",size=14,
               color="white" if x else ink,weight="bold")
a.set(xticks=[0,1,2],yticks=[0,1,2],xlabel="Second output",ylabel="First output")
a.set_title("Change in percentage points",pad=12,size=12)
r=[v for v in read("ports-filter") if v["u"]==v["v"]]
col=lambda k:np.array([float(v[k]) for v in r])
b.axhline(0,color=gray,lw=1)
for k,l,c in [("excess1","First output",orange),("excess2","Second output",blue)]:
    b.plot(col("u"),col(k),lw=2.25,marker="o",ms=4,label=l,color=c)
b.set(xlabel="Common smoothing depth",ylabel="Squared speed minus limit",xlim=(-.03,2.04),ylim=(-.016,.021))
b.set_title("Positive values break a local bound",pad=12,size=12)
b.legend(frameon=False,loc="upper right",fontsize=10)
fig.savefig(ROOT/"ports.png",dpi=180)
