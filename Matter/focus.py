"""Additional phase-only input. Counts in an aperture are never renormalized."""
import numpy as np
from free import grid, images, mean, velocity, save, TOL


def study():
    rows, shapes = [], []
    for divisions, bandwidth in [(128, 36), (256, 72), (512, 144)]:
        k,x = grid(2*np.pi, divisions, bandwidth)
        for law in ["ordinary","single","convex","cubic","quartic"]:
            for sign in [1,-1]:
                data = images(k, x, 0, law, .5*sign)
                intensity = data[-1][:,0]
                p = intensity*(x[1]-x[0])
                second = x**2 @ p
                ideal = .25 + mean(lambda y: (velocity(y,law)-sign*y)**2)
                if divisions == 512:
                    assert abs(p.sum()-1) < TOL and abs(second-ideal) < TOL
                    if sign == 1:
                        for xx, val in zip(x,intensity):
                            if abs(xx) <= 9:
                                shapes.append(dict(law=law,x=xx,density=val))
                row = dict(divisions=divisions,margin=bandwidth,law=law,sign=sign,
                           center=x @ p,second=second,reference=ideal,error=abs(second-ideal))
                for radius in (2,4,8):
                    outside = abs(x) > radius
                    row["lost"+str(radius)] = p[outside].sum()
                    row["missed_second"+str(radius)] = x[outside]**2 @ p[outside]
                rows.append(row)
    save("focus",rows)
    save("focused-images",shapes)
    print("Final second moment error", max(r["error"] for r in rows[-10:]))


if __name__ == "__main__":
    study()
