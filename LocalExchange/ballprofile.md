# 71J · A chord gives the quietest ball average

[Index](README.md) · [Prior work and test design](ballprofile-protocol.md) · [Program](ballprofile.py) · [Data](ballprofile-data.csv) · [Bandwidth](ballprofile-band.csv) · [Trials](ballprofile-trials.csv) · [Replay](README.md#replay)

**Draw a circle of radius R. At distance r from its center take the length of the chord perpendicular to that radius.** Use this length as the weight given to the magnetic field at every point a distance r from the center of a spherical probe. Average the results, with the weights normalized to sum to one.

This elementary construction does two jobs. Of all equal-time magnetic probes of the same uniform-field response inside the ball, it minimizes the free vacuum variance, up to field-invisible gradients. Two far-apart probes aimed along the line between them attain the leading $3/8$ coefficient from [71I](realangle.md). A profile that simply counts every point equally has infinite ideal noise.

![Chord weights and the approach to the three-eighths coefficient with increasing separation](ballprofile.png)

## An independent calculation

Use unit radius, $a=c=1$ and inverse Fourier measure $d^3k/(2\pi)^3$. For the transverse magnetic field in [70U](travelfrequency.md) the real equal-time variance form on vector tests is
$$
 \mathcal E(f)=\tfrac12\langle f,|D|\Pi f\rangle,\qquad
 |D|=\sqrt{-\nabla^2},\quad\Pi(k)=I-\frac{kk^T}{|k|^2}.
$$
Fix $\int f(x)d^3x=e$ for a unit vector e. The candidate is $f_*(x)=e\,w(x)$ with
$$
 w(x)=\frac4{\pi^2}\sqrt{1-|x|^2}_+ .
$$
Its integral is one by radial integration. Work first with smooth compactly supported variations and then in the field norm completion. The profile itself is admissible. Its transform is $8J_2(k)/k^2$ with k here the length of the wave vector. The energy integral converges at infinity as $O(k^{-2})$ in the radial integrand. Shrinking the support slightly and smoothing gives compact interior approximations in norm by continuity of dilation and convolution. Equal-time smears can likewise be approached by arbitrarily short smooth time averages within the double cone using the light-shell measure.

The [known ball identity of Dyda](ballprofile-protocol.md) gives $|D|w=8/\pi^2=:b$ in the interior. To include the transverse projector put $u=|D|^{-1}w$. Then $-\nabla^2u=b$ there. By radial symmetry and regularity at zero $u=\text{constant}-b|x|^2/6$ in the ball. Consequently
$$
 \tfrac12|D|\Pi(e w)
 =\tfrac12(b e+(\nabla\nabla u)e)
 =\frac{b}{3}e\quad\text{inside}.
$$
This is the needed constant **vector** first variation, including nonradial tests. Thus $\mathcal E(f_*)=8/(3\pi^2)$ and
$$
 \mathcal E(f)=\frac{8}{3\pi^2}+\mathcal E(f-f_*)
$$
whenever the response agrees. The pairing with $f_*$ also proves continuity of the uniform response in this fixed-support norm, so the identity extends to the completion. Equality allows precisely the transverse-null changes. A compactly supported gradient contributes no signal to a divergence-free field. This calculation is a short alternative to varying every detector shape separately.

### Why the same chord reaches the long-range coefficient

For physically disjoint equal-time points separated along e by d, the free longitudinal component covaries as $1/(\pi^2 d^4)$ by the derivative kernel of [71G](meterdistance.md). Both normalized chord weights have unit integral and zero first spatial moment. Taylor expansion on their fixed supports therefore yields
$$
 \rho_*(d)=\frac{3}{8d^4}+O(d^{-6})
$$
for unit radius. With radius R the variance scales as $R^{-4}$, while the leading distant covariance is unchanged. The correlation is $(3/8)(R/d)^4$ to leading order, independent of the common field strength. Since the [upper bound over all real localized packets](realangle.md) has precisely that coefficient, the fixed profile reaches it asymptotically. At three radii its correlation divided by $q^2$ is only .23654. There is no inference of optimality at finite separation.

The square root describes a chord in ordinary geometry. It can also be obtained by marginalizing a uniform four-dimensional ball onto three coordinates. Neither construction requires another physical spatial direction.

## Controls

For a radial unit vector component the variance equals $\int_0^\infty k^3 F(k)^2dk/(6\pi^2)$. With the chord the integral is 16. The tail beyond K is exactly
$$
 16[J_0(K)^2+2J_1(K)^2+J_2(K)^2],
$$
as follows by differentiating with the Bessel recurrences and using decay at infinity. [Numerical integrals](ballprofile-band.csv) confirm the endpoint identity and the value 47.25 for a taper proportional to $(1-r^2)^3_+$. For a flat ball $F=3(\sin k-k\cos k)/k^3$, leaving a logarithmically divergent variance. Its truncated integral rises from 21.92 to 30.00 as the cutoff grows from 100 to 600. A physical bandwidth alters the optimization problem.

[Position-space and wave-number calculations](ballprofile-data.csv) agree to $2\times10^{-12}$ absolute or better at refinement, including 20 radii. The chord-weighted real-space integration uses $r=\sin\theta$ at the edge. The spectral method corrects the variance tail exactly and truncates the oscillating numerator. Their difference is an empirical consistency check.

A Gaussian analogue calibrated to the same response to a spatially uniform field gives probabilities .68269 and .43938 inside one nominal chord RMS unit. Choose the chord law at 1,680 or more hits in 3,000 independent attempts, requiring total probability bias at most .02 including bandwidth and losses. [Worst binomial errors](ballprofile-trials.csv) are below $8.21\times10^{-32}$ and $1.56\times10^{-28}$. Direct simulations at two sizes pass five-error checks, seed 71010. This tests relative noise for prescribed spectra. Resolving the much smaller distant covariance would require a separate design.

**Assessment.** This is a genuine simplification for the leading coefficient and a specific spatial measurement. Standard field theory gives the same answer. The assumed Maxwell spectrum supplies the noise kernel. Nothing here determines a quantum of action, causes a detector click or establishes a new propagation law.
