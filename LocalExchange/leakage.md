# 61C · How much can a faint part of the pulse change the answer?

[Index](README.md) · [Prior work and test design](leakage-protocol.md) · [Program](leakage.py) · [Data](leakage-data.csv) · [Controls](leakage-tests.csv) · [Replay](README.md#replay)

Is it enough to show that almost all the pulse energy follows a single time profile? A receiver might ignore the main pulse, waiting for three tiny flashes in a particular pattern. Make the flashes weaker and the receiver proportionally more sensitive and the coincidence signal survives unchanged. Limit its sensitivity independently and a check on the energy **does** help. The uncertainty can then fall in proportion to the stray energy, even though two coherent waves interfere at the level of amplitudes.

![The fixed receiver loses its signal as energy falls. An increasingly sensitive family preserves it.](leakage.png)

## What the apparatus would have to establish

Use the three groups in [60Y](angles-filter.md). Write $p$ for the corresponding coincidence rate with both beams dimmed, $q$ for the crossed rate with only B dimmed and $r$ for the crossed rate with neither dimmed. All rates include silent trials in their denominators. The proposed quantum source gives $\Delta=p-q-r/2=0.00063104$ at the nominal weak setting. Ordinary intensity integration on classical waves gives $\Delta\le0$ under the earlier conditions. Allow a detector that uses the whole history, including one that demands light in several intervals.

For each laboratory assume the following.

* The pre-choice classical field is a square-integrable two-component complex amplitude $F(s)$ on a gate. The power at an ideal port is $F^\dagger P F$ for a fixed rank-one projector $P$. The opposite port is $I-P$. Use the weakest full path as the throughput unit and include that path's gain in $F$. Let $t,u$ bound every dim/full throughput ratio at A,B. No polarization-dependent pulse distortion is included.
* Conditional on the shared preparation and past memory, the laboratories respond independently. The same local probability function $f$ is used for every setting in the laboratory. It may depend on this preparation and memory. Choices are fresh. For nonnegative power histories $Y,Z$ require
$$
0\le f(Y+Z)-f(Y)\le L\int Z(s)\,ds .
$$
Here $L$ has units of inverse energy. The bound is uniform, including on backgrounds that bring a detector close to firing. Apply it to the conditional probabilities **before** sampling local random thresholds. A mean slope measured with the detector in one typical state is insufficient.
* Independently specify a normalized temporal mode $g$ in each laboratory and set $v=\int\bar g(s)F(s)\,ds$. The unwanted energy is
$$
E_{\rm tail}=\int\|F(s)-g(s)v\|^2\,ds .
$$
This reference can differ between laboratories. The bound needs an absolute energy in the calibrated units. A small fraction alone gives no upper limit for arbitrarily bright pulses.

## A linear error bound

Use the [axis error](angles-filter.md) $c=\max_{i\ne j}|n_i\cdot n_j|$ at A, $h=\sqrt{(1+c)/2}$ and assume strict positive margins

$$
d_A=\frac{1-t-(1+t)h}{2},\qquad d_B=\frac12-u .
$$

Then, with expectations over every source draw,

$$
\boxed{\Delta\le\frac{t}{d_A}L_A\,\mathbb E E_{{\rm tail},A}
                  +\frac{u}{d_B}L_B\,\mathbb E E_{{\rm tail},B}.}
$$

The constants are sufficient. We have no proof of optimality.

**Choose a reference polarization.** Set $e=v/\|v\|$ when possible, otherwise use any unit vector. The total energy $E_\perp$ along the orthogonal polarization $e_\perp$ is at most $E_{\rm tail}$ since the subtracted part is parallel to $e$. Alternatively minimize $E_\perp$ directly. Its minimum is the smaller eigenvalue of $\int FF^\dagger ds$. The eigenvalue of the ensemble mean matrix need not equal the mean of the per-pulse minima.

**Compare a dim port with several full ports.** For $e$, sort the absolute Stokes projections at A as $x\ge y\ge w$. Select both ports on the second and third axes as full comparisons. Since $x+y\le2h$ and $tx+y\le(1+t)h$, every dim fraction is at most $t(1+x)/2$ and every selected full fraction is at least $(1-y)/2$. At B select the stronger full port on each axis. It receives at least one half while any dim port receives at most $u$. Thus for any local dim projector $P$ and any selected full projector $Q$, put $M=zP-Q$ with $z=t$ or $u$. Then $e^\dagger M e=-D\le-d<0$, using the corresponding margin. The worst throughputs can only increase the upper bound on the actual dim-minus-full difference.

**Control interference.** In the basis $e,e_\perp$ complete the square in the first component of $F$. This gives the pointwise inequality

$$
F^\dagger M F\le\left(M_{22}+\frac{|M_{12}|^2}{D}\right)|e_\perp^\dagger F|^2
=\frac{-\det M}{D}|e_\perp^\dagger F|^2
\le\frac{z}{d}|e_\perp^\dagger F|^2,
$$

since $\det(zP-Q)=-z(1-\operatorname{tr}(PQ))$. The bound is nonnegative, so it also controls the positive part of the difference. Taking the pointwise maximum of the two power histories and using the response assumption bounds the excess of the dim probability over **each** selected full probability by $L(z/d)E_\perp$.

**Return to the six choices.** For the argument alone, lower every dim probability above the least selected full probability to that level. Leave all full probabilities fixed. Couple the resulting probabilities with one uniform random number per laboratory, independent between laboratories given the hidden draw. This preserves every observed joint distribution of the modified model, since each trial uses just one setting per side. A dim click then forces both full ports on two axes at A, or one full port on each axis at B. It also forces its own full choice. The [60Y count](angles-filter.md#a-proof-by-counting) gives a nonpositive score. Restoring the original probabilities increases the positive term by at most the sum of the two local bounds, since all factors lie in $[0,1]$. Restoring the crossed terms can only decrease the score. Averaging proves the claim, also conditionally on the past.

## Two ways the argument can fail

1. **Unrestricted sensitivity.** In the first slot send a unit-energy pulse at A. In three separate later slots send energy $2a$ each, polarized along $+x,+y,+z$ respectively. At A the receiver ignores the first slot and clips $G$ times the minimum of the last three port energies to $[0,1]$. The minimum is $a$ for each positive choice and zero for each negative one before attenuation. At B send a single unit pulse with Stokes vector $(1,1,1)/\sqrt3$ in the oriented coordinates. Use the clipped response $8(Y-0.23)$ to first-slot energy $Y$. At 49% and 100%, B always fires on positive signs and never on negative ones. The two crossed rates vanish and $\Delta=\min(1,Gta)/2$. With $G=1$ the score is proportional to the unwanted energy $6a$ for small $a$. With $G=1/(ta)$ the score stays at one half as $a\downarrow0$. Each member of this family has a fixed receiver across its settings. It refutes a uniform energy-only guarantee. It need not fit the entire squeezed table.
2. **Zero margin.** Use $e=(1,0)$, $P=P_{+z}$, $Q=P_{+x}$, $z=1/2$ and the real vector $(1,-\sqrt a)$. The reference has equal power in the two compared outputs after dimming. The excess is $\sqrt a-a/2$ with orthogonal energy $a$. No uniform linear inequality in $E_\perp$ holds for this local comparison. This example alone does not show that the final rate bound must have a square-root error at the boundary.

## Reproducibility and a precision target

The [code](leakage.py) checks 600 paired complex pulses at each of two geometries, seed 612136. It diagonalizes the proposed matrix bound separately, sums direct positive power differences over four slots and compares the actual and clipped rates. The [checks](leakage-tests.csv) pass at absolute tolerance $10^{-9}$. The two constructed limits use 51 deterministic energies with tolerance $10^{-10}$. Neither grid sizes nor random simulation counts are physical sample sizes.

With $c\le0.02$ and 0.5% relative path errors use $t=0.16(1.005/0.995)$, $u=0.49(1.005/0.995)$. The multipliers are 36.572 and 97.515 rounded up. If both laboratories certify $L\,\mathbb E E_{\rm tail}\le10^{-7}$ conditional on the past, the contribution to the signed mean $0.4\Delta$ is at most $5.364\times10^{-6}$. That leaves about $1.46\times10^{-5}$ for other upward errors within the [fixed test](angles-filter.md#a-calibrated-statistical-test). Keep its two million scheduled pumps, missing-event penalty, terminal product threshold 200 and nominal power 99.26%. The error bound is 0.005 plus the chance of incorrect calibration. Use this as one choice of assumptions for the same test, without counting it as a second independent result.

A mode sorter could reject $g$ and measure power in the remaining modes for both polarizations on randomly diverted pulses. Bound the unmeasured losses, reference leakage, dark subtraction, dynamic range and drift. Probing the receiver with weak additions on several backgrounds can refute a gain bound. Certifying it over all relevant inputs needs an independent physical model or a stronger engineering guarantee. We have neither this calibration nor evidence that the precision is attainable. If it fails, this rejection rule loses its justification.

The geometric calculation removes the need to measure a direction at a nearly dark instant. It leaves a substantive premise about the receiver. A positive score would test a restricted classical account using the same ordinary quantum benchmark as before.
