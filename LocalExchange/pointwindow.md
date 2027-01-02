# 71K · One time record for a whole ball

[Index](README.md) · [Prior work and test design](pointwindow-protocol.md) · [Program](pointwindow.py) · [Data](pointwindow-data.csv) · [Cost](pointwindow-cost.csv) · [Trials](pointwindow-trials.csv) · [Replay](README.md#replay)

**One stationary probe can replace the weighted sphere.** Keep the probe at the center, watch it for the time light takes to cross the diameter, and give the middle of the record the most weight. For a source-free wave, the result equals the [chord-weighted spatial average](ballprofile.md) at the midpoint of that record. This equality holds for each wave, without averaging over random phases.

The reading becomes available at the end. It estimates a quantity at the midpoint using both earlier and later samples. It does not send information backward in time or deliver data faster than light.

![A peaked time gate and an equal-time shell weight give the same response to source-free waves](pointwindow.png)

## A time record for a ball

Let $T=R/c$ be the half-duration of this gate, unrelated to the routing sweep. For any Cartesian component u satisfying the source-free wave equation in the double cone, set
$$
 w_R(x)=\frac4{\pi^2 R^3}\sqrt{1-|x|^2/R^2}_+,\qquad
 h_T(t)=\frac8{3\pi T}(1-t^2/T^2)_+^{3/2}.
$$
Both have unit integral on their respective spaces. Then
$$
 \int h_T(t)\,u(0,t)\,dt=\int w_R(x)\,u(x,0)\,d^3x .
$$
One geometric proof uses the same uniform four-dimensional Euclidean ball **as an integration device**. Its three-coordinate marginal is the chord profile. Its one-coordinate marginal is the time profile when the coordinate is converted to time by c. Rotational symmetry gives a common Fourier response $F(z)=8J_2(z)/z^2$, $F(0)=1$. For each traveling wave the two arguments $|k|R$ and $|\omega|T$ coincide. No new physical coordinate is required.

A local proof uses [Kirchhoff's formula](pointwindow-protocol.md). In units $R=c=1$, write M(t) for the average of the midpoint field over the sphere of radius t. Then $[u(0,t)+u(0,-t)]/2=\partial_t[tM(t)]$. The odd initial-velocity term disappears. Integrate by parts, using $-2t h_1'(t)=4\pi t^2 w_1(t)$. The boundary terms vanish. This proof needs the equation only in the region sampled. For operator-valued fields the equality is for the corresponding smears in the field norm. It does not assert that recording arbitrarily many noncommuting point readings has zero back action.

## Minimum over linear probes in the whole double cone

Keep the free Maxwell matrix and $a=c=1$. Calibrate to a uniform static magnetic field along e, with no response to a uniform electric field and unit magnetic vector response e. Every real linear smooth spacetime smear of E and B in $|x|+|t|<R$ reduces by the source-free Maxwell equations to an equal-time pair $B(f)+E(g)$ supported in the radius R ball. Indeed propagate each test slice back to time zero by the transpose of the free curl evolution and add the results. The symmetric hyperbolic Maxwell system has propagation speed one, including on unrestricted tests with stationary longitudinal components. This avoids introducing an instantaneous nonlocal transverse projection in the support argument. Constant solutions preserve the calibrated integrals.

At equal time the mixed entries are pure commutator in real smears, so the real variance is $\mathcal E(f)+\mathcal E(g)$. By [71J](ballprofile.md) this is at least $8/(3\pi^2 R^4)$, attained in the completion by either gate above. Extra electric components cannot lower it. For $a,c$ of 70U the magnetic bound is multiplied by $a/c$ at fixed R. The RMS scales as inverse area. This says nothing about converting the field variance to an elementary action deposit.

For comparison, the temporal gate corresponding to a spatial taper proportional to $(1-r^2/R^2)^3_+$ is proportional to $(1-t^2/T^2)^4_+$, by the derivative rule above. It gives the previously computed variance ratio $47.25/16$. The [fractional-power identity](pointwindow-protocol.md) also yields the time-only optimum from the third-power frequency weight. A finite duration does not impose a maximum frequency. A bandwidth-dependent apparatus needs its own analysis.

## Reproducible comparison

[Independent integrals](pointwindow-data.csv) use a temporal Jacobi quadrature and a radial Legendre integral of the angular mean of a plane wave. On 96 directions and phases in each of two bands the 12-point rule can miss the high band by .206. At 64 points free-wave discrepancies are below $7\times10^{-16}$. A shifted clock and a mass term both break the equality, seed 71011. A clock offset is therefore a leading control before making any dispersion inference.

In a programmable analogue drive the same calibrated plane wave into a center recorder and a spatial array. At peak phase and $|k|R=2$, the ideal difference is zero. With $\omega T=\sqrt8$ it is −.22614. Under independently verified Gaussian difference noise RMS .1 and absolute mean bias .01, reject equality below −.06 on the mean of 100 independent pairs. [Gaussian tails](pointwindow-trials.csv) are below $2.87\times10^{-7}$ and $2.93\times10^{-55}$. Treat missing data as part of the error model and retain all attempts. Non-Gaussian dropouts require recalculating the risks. A classical source-free wave and standard Maxwell evolution make the same prediction.

The [sign-only correlation estimate](pointwindow-cost.csv) is much harder. At three radii the Gaussian sign product mean is .003205. Splitting at half that mean between zero and the prediction, Hoeffding gives about 5.38 million independent pairs for both risks below .001 even with zero systematic error. At six radii the sufficient count exceeds 1.56 billion. These are conservative design counts, not fundamental minima. The time-versus-space test is the more practical comparison.

**Decision.** Keep the geometry of two projections of one ball. It turns an extended ideal measurement into one weighted local field coupling. A single successful frequency match still has aliases because $F$ oscillates. A useful converse must remove that ambiguity.
