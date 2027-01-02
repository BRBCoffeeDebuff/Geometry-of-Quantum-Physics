"""Replay just Notes 51L through 51Z and check their tracked outputs."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from verify import ROOT, hashes


def main():
    studies = ("clocklaw", "latepair", "edgeclock", "clockrate", "clockarc",
               "foldclock", "clocktest", "nearclock", "onlyclock", "clockbits",
               "anglebins", "triplet", "polyclock", "halfturn", "sixclock")
    expected = {k: v for k, v in hashes(ROOT).items() if Path(k).stem.split("-")[0] in studies}
    with tempfile.TemporaryDirectory(prefix="phase-free-clock-") as scratch:
        dest = Path(scratch) / "OpticalStates"
        dest.mkdir()
        env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
                   MPLCONFIGDIR=str(Path(scratch)/"mpl"), XDG_CACHE_HOME=scratch, MPLBACKEND="Agg")
        for src in ROOT.glob("*.py"):
            shutil.copyfile(src, dest/src.name)
        subprocess.run([sys.executable, '-B', 'clockcertificate.py'], cwd=dest, env=env, check=True)
        for name in studies:
            for suffix in (".py", "_plot.py"):
                subprocess.run([sys.executable, "-B", name+suffix], cwd=dest, env=env, check=True)
        actual = hashes(dest)
    changed = sorted(k for k in expected.keys() | actual.keys() if expected.get(k) != actual.get(k))
    if changed:
        raise SystemExit("Missing, unexpected or changed files\n" + "\n".join(changed))
    print("Reproduced", sum(k.endswith(".csv") for k in actual), "tables and",
          sum(k.endswith(".png") for k in actual), "figures byte for byte.")


if __name__ == "__main__":
    main()
