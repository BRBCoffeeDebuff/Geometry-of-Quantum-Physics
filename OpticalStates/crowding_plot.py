"""46O. Guarantee and a nearly camouflaged example under the same trial budget."""
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
rows=read('crowding-data')
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.85))
for key,label,col in [('arc','Two delays',orange),('binary','Binary labels',blue),
                      ('redundant','Redundant binary labels',green)]:
    rr=[r for r in rows if r['design']==key]
    a.loglog([int(r['d']) for r in rr],[float(r['guarantee']) for r in rr],
             marker='o',lw=2.1,c=col,label=label)
a.set_xticks([4,8,16,32,64],labels=[4,8,16,32,64],minor=False)
a.set_xticks([],minor=True)
a.set(xlabel="Optical paths",ylabel="Proved minimum failure probability")
a.legend(fontsize=9,loc='lower left',frameon=False)
a.set_title("Half the energy misdirected on one path",loc='left',weight='bold',fontsize=11.7)
b.set_title("How easy is it to hide at 17 paths?",loc='left',weight='bold',fontsize=11.7)
b.set_xscale('log')
for i,(key,name,col) in enumerate([('arc','Two',orange),('binary','Five',blue),
                                  ('redundant','Thirty-one',green)]):
    r=next(r for r in rows if int(r['d'])==17 and r['design']==key)
    x,y=float(r['guarantee']),float(r['adversary'])
    b.plot([x,y],[i,i],lw=3,c=col,alpha=.75)
    b.scatter(x,i,marker="o",s=66,c=col,label="Guaranteed floor" if i==2 else None)
    b.scatter(y,i,marker="D",s=56,c=col,label="Constructed fault" if i==2 else None)
b.set_yticks([0,1,2],['2','5','31'])
b.axvline(2.e-6,c=gray,ls=':',lw=1.5)
b.text(2.9e-6,.18,"Twice the assumed\none-in-a-million bias",color=gray,fontsize=9.3)
b.set(xlim=(1.e-9,.022),ylim=(-.45,2.75),xlabel="Failure probability per launch",
      ylabel="Delay patterns, plus baseline")
b.legend(loc="upper left",fontsize=9,ncol=2,frameon=False,columnspacing=1.)
fig.tight_layout(pad=1.3,w_pad=2.)
fig.savefig(ROOT/"crowding.png",dpi=180)
