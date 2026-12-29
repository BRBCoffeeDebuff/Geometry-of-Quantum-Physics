"""40F. Initial reserve versus net change, and why a single input misses it."""
from common import read,style,ROOT,green,blue,gray,orange
import matplotlib.pyplot as plt
import numpy as np

style(plt)
rows=[r for r in read("reserve-data") if float(r['r'])==1]
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.7))
fig.subplots_adjust(left=.072,right=.965,top=.727,bottom=.214,wspace=.29)
fig.text(.034,.91,"How much must the controller have before the pulse?",fontsize=18.5,weight="bold")
fig.text(.034,.832,"A unit displacement adds one quantum on average. Some launches gain much more, so the controller has to be ready.",color=gray)
for err,col,lab in [(0,green,"Exact histograms"),(.05,blue,"5% variation allowed")]:
    ds=[r for r in rows if float(r["eps"])==err]
    x=[np.sqrt(float(r["M"])) for r in ds]
    y=[float(r["minimum"]) for r in ds]
    a.plot(x,y,"o-",lw=2,color=col,label=lab,ms=4)
a.axhline(1,color=gray,lw=1.5,ls="--",label="Mean gain of ideal push")
a.set(xlabel="Square root of largest input number",ylabel="Minimum mean starting stock",ylim=(0,23),
      xlim=(-.5,33),xticks=[0,4,8,16,24,32])
a.set_title("Supply grows with the input range",weight="bold",pad=12,fontsize=12)
a.legend(frameon=False,loc="upper left",fontsize=9.5)
ds=[r for r in read("reserve-tail") if float(r["eps"])==0][:11]
x=np.arange(1,len(ds)+1)
for key,col,lab in [("required",green,"All inputs, 0 to 16"),("largest",orange,"Input 16 alone")]:
    y=[100*float(r[key]) for r in ds]
    b.plot(x,y,"o-",color=col,lw=2,label=lab)
b.annotate("Vacuum sets this point",(1,63.21),(2.45,66),fontsize=9.5,arrowprops=dict(arrowstyle="->",color=gray))
b.set(xlabel="Extra quanta required on one launch",ylabel="Chance stock must cover at least this many  (%)",
      ylim=(0,73),xticks=[1,2,3,4,5,6,7,8,9,10,11])
b.set_title("Different inputs set different limits",weight="bold",pad=12,fontsize=12)
b.legend(frameon=False,fontsize=9.5,loc="upper right",bbox_to_anchor=(1,.905))
fig.text(.034,.046,"The controller starts independently each time. This calculation allows free memory and asks only for the output count distribution.",color=gray,fontsize=9.7)
fig.savefig(ROOT/"reserve.png",dpi=180)
