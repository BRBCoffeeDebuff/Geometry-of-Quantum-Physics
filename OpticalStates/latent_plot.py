"""A finite impossible probability and the price of a weak herald."""
import numpy as np
from common import read, ROOT, style, gray, blue, orange, green
import matplotlib.pyplot as plt

style(plt)
fig,ax=plt.subplots(1,3,figsize=(13,4.9))
fig.subplots_adjust(left=.058,right=.977,bottom=.225,top=.72,wspace=.40)
fig.text(.03,.91,"Loss can hide a negative entry. A joint test can expose it.",weight="bold",fontsize=18)
fig.text(.031,.823,"Half transmission    /    A and B test an impossible source    /    C uses a physical pair source",fontsize=11,color=gray)
a=ax[0]
idx=np.arange(3)
a.bar(idx-.17,[.7,-.1,.4],width=.34,color=orange,label="Proposed input")
a.bar(idx+.17,[.75,.15,.10],width=.34,color=blue,label="After loss")
a.axhline(0,ls=":",color=gray)
a.set(xticks=idx,xlabel="Excitation index",ylabel="Table entry",ylim=(-.16,.99))
a.legend(frameon=False,loc="upper right",fontsize=9)
a.set_title("A   A convincing disguise",loc="left",weight="bold",pad=11)
a=ax[1]
t=[r for r in read("latent-data") if float(r["a"])==.5 and float(r["lam"])==1/16 and float(r["gain"])<=128]
a.axhspan(-.07,0,color="#fff0e9")
a.axhline(0,color=gray,ls=":")
a.semilogx([float(r["gain"]) for r in t],[float(r["conditional_scaled"]) for r in t],"o-",color=orange,base=2)
a.set_xticks([1,2,4,8,16,32,64,128],["1","2","4","8","16","32","64","128"])
a.annotate("First negative\non this grid",xy=(8,-.0033),xytext=(14,.145),
           arrowprops=dict(arrowstyle="->",color=gray),fontsize=10)
a.set(xlabel="Amplitude gain",ylabel="Event / positive reference rate",ylim=(-.07,.4))
a.set_title("B   A forbidden outcome",loc="left",weight="bold",pad=11)
a=ax[2]
t=[r for r in read("latent-pairs") if float(r["a"])==.5]
for name,k,c in [("Exactly one before loss","latent_one",green),("Chance to herald","single",blue)]:
    a.semilogx([float(r["lam"]) for r in t],[float(r[k]) for r in t],"o-",base=2,color=c,label=name)
a.set_xticks([1/256,1/64,1/16,1/4],["1/256","1/64","1/16","1/4"])
a.legend(frameon=False,loc=(.04,.38),fontsize=9)
a.set(xlabel="Pair parameter",ylabel="Probability",ylim=(-.06,1.07))
a.set_title("C   Quality versus rate",loc="left",weight="bold",pad=11)
fig.text(.031,.047,"B counts one herald click and two quiet outputs. In C the top curve is conditional on the herald. The lower curve counts every launch.",color=gray,fontsize=10)
fig.savefig(ROOT/"latent.png",dpi=180)
