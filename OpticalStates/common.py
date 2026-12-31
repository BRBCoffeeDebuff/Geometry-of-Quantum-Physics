"""Shared table and plotting conventions for optical reconstruction studies."""
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def save(name,rows):
    with (ROOT/(name+".csv")).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".13g") if isinstance(v,float) else v for k,v in row.items()})


def read(name):
    with (ROOT/(name+".csv")).open() as f:
        return list(csv.DictReader(f))


ink,blue,orange,gray,green="#12394c","#355f99","#b74416","#546d7a","#067363"


def style(plt):
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                         "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                         "axes.labelcolor":ink,"axes.edgecolor":ink})
