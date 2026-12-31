"""40T. The locality check and the cost of deleting an instant."""
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,orange


def draw():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.8),layout="constrained")
    rows=read("lightline-capacity")
    L=[float(r["log_ratio"]) for r in rows]
    for col,c,label,ls in [("trial",blue,"Trial sheet","--"),("boundary",green,"Minimum stretch","-")]:
        a.loglog(L,[float(r[col]) for r in rows],ls,color=c,lw=2.5,marker="o",label=label)
    a.set_xticks([1,4,16,64,128],labels=[1,4,16,64,128])
    a.set_xlabel("Log of the radius ratio")
    a.set_ylabel("Squared slope integrated over the sheet")
    a.set_title("The cost of making a hole at one instant",loc="left",color=ink,pad=11)
    a.legend(frameon=False)
    rows=read("lightline-curve")
    mu=[float(r["late"]) for r in rows]
    for col,c,label,ls in [("local",green,"Local identity","-"),
                          ("global_rule",orange,"Global phase rule","-"),
                          ("vacuum",blue,"No early drive","--")]:
        b.plot(mu,[100*float(r[col]) for r in rows],ls,color=c,lw=2.5,label=label)
    for r in read("lightline-data")[:2]:
        x,y=float(r["late"]),100*float(r["fock"])
        b.scatter([x],[y],color=orange,s=40,zorder=10)
        b.text(x+.11,y+(1 if x else -3.4),f"{y:.2f}%",color=orange)
    b.set(xlabel="Mean occupation added later",ylabel="Earlier positive readings (%)",
          xlim=(-.07,3),ylim=(45,89))
    b.set_title("A later switch cannot change an earlier record",loc="left",color=ink,pad=11)
    b.legend(loc="center right",frameon=False,fontsize=10)
    fig.savefig(ROOT/"lightline.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
