"""Rebuild only this directory in temporary storage and compare all outputs."""
import os
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
import subprocess
import sys

root = Path(__file__).resolve().parent
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
           MKL_NUM_THREADS="1", PYTHONHASHSEED="0")


def outputs(where):
    return {p.name:p.read_bytes() for p in where.iterdir() if p.suffix in (".csv",".png")}


with TemporaryDirectory() as scratch:
    work = Path(scratch)
    env["MPLCONFIGDIR"] = str(work/"matplotlib")
    env["XDG_CACHE_HOME"] = str(work/"cache")
    copyfile(root/"common.py", work/"common.py")
    # 61F reads 61E's cells. The alphabetical pass also puts 62B before 62C.
    # 78V reads the 78T checks, generated after 78S. Run it after the alphabetical group.
    # 84M and 84O reuse the star propagator in 84K after its alphabetical run.
    deferred = {"exceptions.py", "clockerror.py", "metervariance.py", "repeatgate.py", "rewired.py"}
    for p in sorted(root.glob("*.py"), key=lambda p: (p.name in deferred, p.name)):
        if p.name in {"common.py","verify.py"}:
            continue
        copyfile(p, work/p.name)
        print(p.name, flush=True)
        subprocess.run([sys.executable,"-B",p.name],cwd=work,env=env,check=True)
    a,b = outputs(root),outputs(work)
    different = sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))
    if different or not a:
        raise SystemExit(f"Check outputs (including library and font versions) {different}")
    print(sum(k.endswith(".csv") for k in a),"tables and",
          sum(k.endswith(".png") for k in a),"figures reproduced byte for byte")
