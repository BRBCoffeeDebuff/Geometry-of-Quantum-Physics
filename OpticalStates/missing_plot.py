"""Three limits involving a missing first mark."""
import matplotlib.pyplot as plt
from common import ROOT, read, style, ink, gray, orange, blue, green

style(plt)
fig,ax = plt.subplots(1,3,figsize=(13,4.9))
fig.subplots_adjust(left=.068,right=.976,bottom=.22,top=.73,wspace=.4)
fig.text(.032,.91,"One missing term can supply the reference",weight="bold",fontsize=19)
fig.text(.034,.829,"A click on a weak tap tests the first term. Small losses can restore it.    /    36R",color=gray,fontsize=11)
a=ax[0]
for q,col,name in [("thermal",orange,"Thermal"),("squeezed",blue,"Squeezed")]:
    rows=[r for r in read("missing-data") if r["source"]==q]
    a.plot([float(r["tap"]) for r in rows],[float(r["ratio"]) for r in rows],
           "o-",ms=4,lw=2,color=col,label=name)
a.set(xlabel="Tap fraction",ylabel="Event probability / tap fraction",ylim=(-.005,.23))
a.set_title("A   Same silence at zero",loc="left",weight="bold",pad=10)
a.legend(frameon=False,loc=(.025,.39),fontsize=10)
a=ax[1]
for eta,col,name in [(1,blue,"No loss"),(.99,green,"1% lost"),(.98,orange,"2% lost")]:
    t=[r for r in read("missing-herald") if float(r["transmission"])==eta and float(r["tap"])==.001]
    a.semilogx([float(r["kept"]) for r in t],[float(r["one_given_success"]) for r in t],
               "o-",ms=4,color=col,label=name)
a.set(xlabel="Fraction kept for use",ylabel="One excitation given acceptance",ylim=(0,1.05))
a.set_title("B   Filtering at a cost",loc="left",weight="bold",pad=10)
a.legend(frameon=False,loc="lower right",fontsize=10)
a=ax[2]
rows=read("missing-escape")
for key,col,name in [("first",blue,"Exactly one"),("odd",orange,"Any odd total")]:
    a.plot([float(r["alpha"]) for r in rows],[float(r[key]) for r in rows],
           lw=2,color=col,label=name)
a.set(xlabel="Amplitude of either wave",ylabel="Difference-port probability",ylim=(-.01,.30))
a.set_title("C   A false sign of purity",loc="left",weight="bold",pad=10)
a.legend(frameon=False,loc=(.39,.36),fontsize=10)
fig.text(.034,.044,"A requires main silence and a tap click. B uses a separate guard and a 0.1% tap. C mixes independent random choices between two opposite waves.",color=gray,fontsize=10)
fig.savefig(ROOT/"missing.png",dpi=180)
