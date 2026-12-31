"""27W. Compare boundary measurements and the impulse response."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from comb import example, sample
from join import ROOT

ink, blue, orange, gray, green = "#16394e", "#315c92", "#b54016", "#506878", "#007965"
plt.rcParams.update({"font.size":10.5, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
fig = plt.figure(figsize=(15.8, 6.7))
fig.text(.05, .915, "Can the first light arrive before the measured delay?", fontsize=21, weight="bold")
fig.text(.05, .842, "A single route and a network of split paths agree at all four test frequencies, even in the slopes of both output fields.", fontsize=12.2, color=gray)
gs = fig.add_gridspec(1, 3, left=.066, right=.97, wspace=.36, top=.68, bottom=.247)
a, b, c = [fig.add_subplot(gs[i]) for i in range(3)]
for ax, title in zip([a, b, c], ["1   Read four frequencies", "2   Send one short pulse", "3   Look between tones"]):
    ax.set_title(title, loc="left", pad=15, weight="bold", fontsize=12)
    ax.grid(axis="y", color="#dee7ea", lw=.8)
    ax.set_axisbelow(True)
k = 4
h = example(k)
f = np.linspace(-.15, 3.15, 1000)
field = sample(h, 2*np.pi*f/k, k)
a.axhline(1., lw=2.5, color=blue)
a.plot(f*25, field[:,0].real, color=orange, lw=2.4)
a.scatter(np.arange(k)*25, [1]*k, color=blue, s=64, edgecolor="white", lw=1.2, zorder=5)
a.set(xlabel="Frequency offset (GHz)", ylabel="In-phase field relative to one route",
      xticks=[0,25,50,75], yticks=[-1,0,1], ylim=(-1.17,1.23))
a.text(37.5, .52, "Same readings", ha="center", weight="bold", color=blue)
data = np.genfromtxt(ROOT/"comb-taps.csv", names=True, delimiter=",")
data = data[(data["K"]==k) & (data["slot"]%k==0)]
t = data["slot"]*10.
b.bar(t-5, data["pure_power"], width=10, color=blue)
b.bar(t+5, data["power"], width=10, color=orange)
b.set(xticks=t, xlabel="Extra travel time (ps)", ylabel="Pulse energy across both outputs",
      yticks=[0,.25,.5,.75,1], ylim=(0,1.17))
b.yaxis.set_major_formatter(PercentFormatter(1))
b.text(35, 1.035, "One route", color=blue, ha="center", weight="bold")
b.text(85, .68, "Network", color=orange, ha="center", weight="bold")
b.annotate("12.5% early", xy=(5,.145), xytext=(-9,.4), color=orange, weight="bold",
           arrowprops=dict(arrowstyle="->",color=orange,lw=1.3))
f = np.linspace(0., 1., 401)
field = sample(h, 2*np.pi*f/k, k)
c.axhline(1, lw=2.3, color=blue)
c.plot(f*25, field[:,0].real, lw=2.6, color=orange)
c.plot(f*25, abs(field[:,1])**2, lw=2.4, color=green, ls="--")
c.set(xticks=[0, 6.25, 12.5, 18.75, 25], xticklabels=["0", "6.25", "12.5", "18.75", "25"],
      xlabel="Frequency offset (GHz)", yticks=[-1,-.5,0,.5,1], ylim=(-1.18, 1.22))
c.scatter([12.5,6.25], [-1,.5], s=47, color=[orange,green], zorder=3)
c.annotate("Power in output 2", xy=(6.25,.5), xytext=(8,.79), fontsize=10, color=green,
           arrowprops=dict(arrowstyle="->", color=green))
c.text(12.5, -.675, "Sign flips", ha="center", color=orange, weight="bold")
c.text(12.5, -.46, "Field 1", ha="center", color=orange)
fig.text(.05,.078,"All times are relative to a shared flight. The apparatus conserves energy at every frequency. The curves are calculations.", fontsize=11.7, color=gray)
fig.savefig(ROOT/"comb.png", dpi=165)
