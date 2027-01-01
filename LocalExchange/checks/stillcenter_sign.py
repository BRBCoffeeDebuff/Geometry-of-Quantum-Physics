"""Two wrong signs of the original moving-center sweep. Run without -O."""
import gaincurve_bound as old

assert __debug__
p = old.F(7,10)
try:
    old.certificate(1,old.F(35,100),p)
except AssertionError:
    print("Degree 18 at T=1 failed the original error assertion. No result used.")
else:
    raise RuntimeError("The archived degree-18 control has changed.")

# Increase the polynomial degree, preserving the same coefficient accounting.
old.L = 32
old.mesh.cache_clear()
for x in [old.F(1,10),old.F(9,10)]:
    (_,a,b),err = old.certificate(1,x,p)
    assert abs(a-b)>6*err
    assert (a-b)*(p-x)<0
    print("x, first minus second, error bound", x, float(a-b), float(6*err))
