"""Second construction for 29E. Retain the ordinary precision failures.
Build the pulse matrices by orthogonalizing real vectors in decimal arithmetic.
Use only the overlaps through n. No prediction formula enters the apparatus.
"""
from decimal import Decimal as D, localcontext
from math import pi
import numpy as np
from scipy.linalg import block_diag
from common import read, save
from reach import K, TOL


def vectors(n,h,digits):
    with localcontext() as ctx:
        ctx.prec = digits
        size = n+1
        # Construct vectors in order by forward substitution.
        g = [(-D(str(h))**2*i*i/2).exp() for i in range(size)]
        data = []
        for j in range(size):
            p = [D(0)]*size
            for i,u in enumerate(data):
                p[i] = (g[j-i]-sum(x*y for x,y in zip(u,p)))/u[i]
            p[j] = (1-sum(x*x for x in p)).sqrt()
            data.append(p)
        # The original list yields the coordinate frame. Its shifted
        # sublist plus the initial vector gives the second frame.
        frame = []
        for v in data[1:]+data[:1]:
            p = v[:]
            for u in frame:
                dot = sum(x*y for x,y in zip(p,u))
                p = [x-dot*y for x,y in zip(p,u)]
            r = sum(x*x for x in p).sqrt()
            frame.append([x/r for x in p])
        return np.array(frame,float).T


def run(n,h,digits):
    d = n+1
    frame = vectors(n,h,digits)
    out = []
    for theta in (0.,pi/2,pi):
        other = frame.astype(complex)
        other[:,-1] *= np.exp(1j*theta)
        step = block_diag(frame,np.exp(-1j*K*h)*other)
        Y = np.kron(np.array([[0,1],[1,0]]),np.eye(d))
        left = np.eye(2*d)[:,0]
        right = Y@left
        loss = []
        gramerr = 0.
        for j in range(n+2):
            diff = Y@left-np.exp(1j*K*h*j)*right
            loss.append(float(np.vdot(diff,diff).real/4))
            if j<=n:
                gramerr = max(gramerr,abs(left[0]-np.exp(-.5*(j*h)**2)))
            left = step@left
            right = step@right
        out.append((max(loss[:-1]),loss[-1],gramerr))
    return np.array(out)


def main():
    rows = []
    for rec in read("reach-data"):
        if rec["case"]!="Gaussian":
            continue
        n,h = int(rec["n"]),float(rec["h"])
        a = run(n,h,70)
        b = run(n,h,110)
        ideal = float(rec["expected"])
        err = max(abs(b[:,1]-ideal*np.array([0.,.5,1.])))
        residual = max(np.max(b[:,0]),np.max(b[:,2]))
        diff = np.max(abs(a-b))
        assert max(err,residual,diff)<TOL
        rows.append(dict(n=n,h=h,first_method=rec["status"],largest_train=max(b[:,0]),
                         endpoint=b[2,1],relative=abs(b[2,1]/ideal-1),
                         intermediate=b[1,1],ideal=ideal,error=err,
                         gram_error=max(b[:,2]),change=diff))
    print(len(rows),"second constructions. Worst absolute error",
          max(r["error"] for r in rows),"worst relative",max(r["relative"] for r in rows))
    save("reach-precision",rows)


if __name__=="__main__":
    main()
