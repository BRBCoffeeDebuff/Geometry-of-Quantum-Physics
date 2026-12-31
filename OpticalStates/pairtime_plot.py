"""40P. Draw the common clock test from the output tables."""
import matplotlib.pyplot as plt
import numpy as np
from common import style,ROOT,read,gray,orange,blue,green,ink


def columns(name,keys):
    return np.array([[float(row[k]) for k in keys] for row in read("pairtime-"+name)]).T


def draw():
    style(plt)
    fig,(a,c)=plt.subplots(1,2,figsize=(11.8,4.6),layout="constrained")
    r,low,high,both=columns("shapes",["r","slow","fast","shared"])
    a.axvspan(.35,.45,color="#e9e4d7")
    a.axhline(0,color=gray,alpha=.4,lw=1)
    for y,l,col,dash in [(low,"2",blue,"--"),(high,"14",orange,":"),(both,"Both",green,"-")]:
        for j in range(3):
            region=slice(100*j,100*(j+1))
            a.plot(r[region],y[region],dash,lw=2.4,color=col,label=l if j==0 else None)
    a.set(xlabel="Fraction in the second output",ylabel="Wave amplitude",xlim=(0,1))
    a.set_title("The best shape changes with color",loc="left",color=ink,pad=12)
    a.legend(title="Band center",frameon=False)
    b,shared,adapted=columns("curve",["b","shared","adapted"])
    c.plot(b,100*adapted,lw=2.5,color=orange,label="Retune for each band")
    c.plot(b,100*shared,lw=2.5,color=green,label="Use one shape for both")
    c.fill_between(b,100*shared,100*adapted,color="#e9e4d7")
    sel=np.isclose(b,14)
    for y,col,dy in [(adapted,orange,1.0),(shared,green,-1.6)]:
        val=y[sel][0]*100
        c.scatter([14],[val],s=44,color=col,zorder=4)
        c.text(14,val+dy,f"{val:.2f}%",color=col,ha="center")
    c.set(xlabel="Second band center   (first fixed at 2)",ylabel="Average pass rate (%)",
          xticks=[2,5,8,11,14,17,20],xlim=(2,20),ylim=(54,74))
    c.set_title("One clock, two colors",loc="left",color=ink,pad=12)
    c.legend(frameon=False,loc="lower right")
    fig.savefig(ROOT/"pairtime.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
