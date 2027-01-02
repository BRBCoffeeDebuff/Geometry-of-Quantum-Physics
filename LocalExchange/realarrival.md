# 86E · Real couplings lose an early arrival advantage

[Index](README.md) · [Prior work and test design](realarrival-protocol.md) · [Program](realarrival.py) · [Data](realarrival-data.csv) · [Linear programs](realarrival-trials.csv) · [Random controls](realarrival-random.csv) · [Replay](README.md#replay)

At the same stop and with the same cap on the direct connection, a receiver can collect **39.02%** in the best device with real couplings and **62.21%** with a suitable phase on a loop. This is for one resolved input and one resolved output. Hiding more real intermediate modes cannot close the gap.

The reason is interference. With real couplings the first change at the output is imaginary. The two-link contribution starts real. A loop phase can bring those signals into step. That short-time picture motivates the test. A separate optimization establishes the numbers at finite time.

![Sharp probabilities for a resolved output with real or arbitrary couplings](realarrival.png)

Here “real” permits rephasing the modes once to put the Hamiltonian, source and receiver directions into real form together, up to overall endpoint phases. This is a particular reversal symmetry of a fixed device. A time-dependent sequence of real matrices is outside this comparison.

## One variable suffices

Take [86D](weakdirect.md) with $P=vv^T$, $u,v$ real orthogonal unit vectors, and $H$ real symmetric with launch frequencies in $[-1,1]$. Let $|v^THu|\le d\le1$ and $0<t\le\pi$. The **sharp** maximum probability is the larger of

$$
\sin^2(\min(td,\pi/2))
$$

and

$$
\max_{2d-1\le y\le1}
\frac{(\cos(ty)-\cos t)^2+(\sin(ty)-(y-2d)\sin t)^2}{4}.
$$

The first uses two frequencies. The second uses three, with the outer two at the ends of the band. The time range extends past the initially planned $\pi/2$.

### Proof

By spectral resolution the transition amplitude, up to conjugation, is $\int e^{itx}\,d\mu(x)$ with **real signed** weights $\mu_j=v^TE_j u$. They sum to zero, have total variation at most one by Cauchy–Schwarz, and their first moment has absolute value at most $d$. Conversely any such weights are realizable by two unit vectors having components $\sqrt{|\mu_j|}$ and $\mathrm{sign}(\mu_j)\sqrt{|\mu_j|}$, padded on disjoint spare axes if necessary. A real orthogonal change of basis puts these at the specified ports.

Write $\mu=(A-B)/2$ for probability distributions $A,B$ by adding common mass if necessary. Their means differ by at most $2d$. For any fixed direction in the complex plane the problem is now linear. Choose the direction of a maximum-modulus solution. Compactness gives a maximizer. The mean and scalar objective of each distribution lie in the compact convex hull of a planar curve, so finite lists suffice. On those lists take a vertex of the weight polytope. There are two normalization equations and at most one further independent active constraint. Thus three nonzero weights suffice in total, with the moment restriction tight if three are needed. This also covers $d=0$.

One distribution must be concentrated at a single point. If this lies outside or at one end of the other's support, all distances $l$ from it have the same orientation. Their mean is at most $2d$. The modulus is bounded by the average of $\sin(t l/2)$ by the chord formula. This function is concave on $0\le l\le2$ for $t\le\pi$. Jensen gives at most $\sin(\min(td,\pi/2))$, attained with two points separated by $\min(2d,\pi/t)$.

Otherwise three distinct frequencies are needed. **Their span must be two.** If smaller, translate the three into the open band. The modulus and mean difference stay unchanged. Now vary all three frequencies slightly with weights fixed and signed first moment held constant. At a maximum, project onto the direction $\phi$ of the translated amplitude. Differentiating the projected objective $\sum_j\mu_j\cos(tx_j-\phi)$ along these variations shows that all three $\sin(tx_j-\phi)$ are equal, since the moment constraint has derivatives $\mu_j\ne0$. Three distinct arguments with the same sine span at least $2\pi$, impossible inside this open band. The optimum is nonzero, for instance by [60F](early.md).

Thus the two outer atoms are at $-1,1$ and the singleton is between them. Exchange signs and reflect the band if needed to give the singleton $y$ a mean advantage $2d$. The other distribution then has mean $y-2d$. Taking the modulus of the resulting half difference gives the second expression. Every point in that expression is feasible by the explicit real construction above. The endpoints include coincident-node limits. This proves both inequalities.

## Numerical audit and proposed witness

Use $t=\pi/2$, $d=0.35$. The interior frequency is about 0.17385. The real maximum is 0.39016016, compared with 0.27300475 using two modes alone. The complex broken control in [86D](weakdirect.md) exceeds the real maximum by 0.23197. With $d=0.75$ the two-mode curve itself is optimal at this stop. No general requirement for a third mode follows.

The code bounds grid error for the one-variable objective $|Z|^2$. Its second derivative has absolute value at most $(t+1)^2/2+t^2$ by $|Z|\le1$, $|Z'|\le(t+1)/2$ and $|Z''|\le t^2/2$. Linear interpolation on a mesh of size $h$ adds at most this constant times $h^2/8$. With 65,536 intervals this is below $10^{-8}$ across the table, excluding floating-point roundoff. Construct the real matrices and compare adaptive evolution with exponentiation separately. A direct linear program over signed weights on up to 129 nodes and 97 projection directions comes within $0.000019$ on the four fine checks, including $t=1.314,d=0.287$. Sign reversal and frequency reflection allow directions in just the first quadrant. The green dots are grid searches. All 96 random controls, seed 8605, obey the limit. No grid supplies experimental counts.

**One preselected experiment.** Independently ensure $t\le\pi/2$ and $d\le0.35$. Earlier devices are covered by slowing the entire generator to the nominal time. Verify port isolation, initial emptiness and spectra, then bound total upward probability bias from imperfect preparations, timing and readout by 0.02. Reject the fixed real resolved-port description for at least 460 definite target detections in 1,000 independent launches. The conditional Hoeffding bound is below 0.007. Count misses in the denominator. Ordinary complex quantum mechanics and classical waves can both account for an excess. For continuous power use the calibrated lower confidence limit instead. A counter that sums multiple unresolved orthogonal modes changes the question. That possibility needs its own bound.
