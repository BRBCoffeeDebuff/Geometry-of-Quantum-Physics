"""Output conventions for the local exchange tests. No physical model is shared."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
ink, blue, orange, green, gray = "#143244", "#245d97", "#bb4814", "#047768", "#516879"
plt.rcParams.update({"font.size":10, "axes.spines.top":False, "axes.spines.right":False,
    "text.color":ink, "axes.labelcolor":ink, "axes.edgecolor":ink,
    "xtick.color":ink,"ytick.color":ink, "legend.frameon":False})


def save(file, rows):
    with (ROOT/(file+".csv")).open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow({k:format(v,".13g") if isinstance(v,float) else v
                             for k,v in r.items()})


def figure(file, title, size=(9.4,3.55)):
    fig, ax = plt.subplots(1,2,figsize=size,layout="constrained")
    fig.suptitle(title,fontsize=13)
    return fig, ax


def finish(fig, name):
    fig.savefig(ROOT/(name+".png"), dpi=135)
    plt.close(fig)
