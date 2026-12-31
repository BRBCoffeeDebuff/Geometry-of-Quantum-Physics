# 66M · A fixed link that pays for a material mark

[Index](README.md) · [Prior work and test design](sidepair-protocol.md) · [Program](sidepair.py) · [Data](sidepair-data.csv) · [Mesh and current](sidepair-steps.csv) · [Trials](sidepair-trials.csv) · [Replay](README.md#replay)

A sharp frequency cutoff is convenient on paper. Can a time-independent device pass the [four-delay test](fivefringe.md) with a smooth, physical response and no switch that knows the arrival time?

**Yes in a one-excitation lattice model.** Couple a chain of resonators to two little side resonances. They send two selected colors almost entirely back. The other three cross a link and leave the material raised. The link pays for the rise by reducing the energy of the light. Every propagating output has positive energy in this calculation.

![The dips return the two unwanted bands. A late reading costs time because the input colors are narrowly spaced in frequency within each band.](sidepair.png)

The model predicts a mark on 60.00% of ordinary launches to the shown precision. The two coherent phase settings give **92.27% and 27.72%**. Remove the side resonances and both give 100%. Move both resonances by just .01 cycles per step and the contrast shrinks from 64.55 to 1.28 percentage points.

This buys a mechanism for exchange, with an important limitation. We specified a bit with an energy gap and made crossing the link flip it. We also supplied one photon. Those assumptions already do the work of fixing the available amount and limiting the number of marks. They need an independent explanation.

## A locally coupled Hamiltonian

Use [66J units](turncost.md), time in ticks and energy in cycles per tick times $2\pi A/\tau$ per unit. The dimensionless Schrödinger equation is $i\partial_t\psi=2\pi H\psi$. One field excitation can occupy a site $n$ on the integer line or one of two side sites at 0. The material bit costs $d=2.25$ when raised. The field on-site energy is $d+.5$ on the left ($n\le0$) and $.5$ on the right. Nearest-neighbor hopping is $-J$ with $J=.25$. On the link from 0 to 1 only, use
$$
 -J\bigl(|1\rangle\langle0|\otimes|\mathrm{raised}\rangle\langle\mathrm{ready}|+\mathrm{adjoint}\bigr).
$$
Thus a reverse crossing erases the charge. This link connects equal total on-site energies. The two side sites have field energies $d+e_j$, $e_j=.611,.811$, each coupled to site zero by $g=.025$ without changing the bit. The global Hamiltonian is fixed. Energy conservation is for the interacting system. Bare field energy is a scattering observable before and after passage.

Left and side sites with ready bit, and right sites with raised bit, form an invariant sector. In it the common offset $d$ leaves a uniform chain with two side states. The free leads have matched dispersion $x=.5-2J\cos k$, group factor $v=2J\sin k=\sqrt{x(1-x)}$ for $0<k<\pi$. Incident energy is $d+x$. Reflected energy stays $d+x$. The transmitted field carries $x$ and the mark keeps $d$. The right band has lower edge zero, with the incident support strictly above it. The sector is bounded below by the positive offset minus the norm of the side couplings, at most $\sqrt2 g$ in magnitude for this perturbation.

There are two extra resonant amplitudes at the junction, one bit and two semi-infinite leads. Counting the last left site as part of the junction gives three local field sites. The leads, source preparation and readout are resources too. This is a stationary nearest-neighbor model with bounded group speed, without an imposed advance or knowledge of future inputs. A lattice Hamiltonian has small propagation tails outside the group-velocity cone. This calculation does not establish relativistic microcausality.

## Scattering solution and guaranteed margins

Use incident and reflected waves $e^{ikn}+r e^{-ikn}$ on the left and $t e^{ikn}$ on the right. Matching at the link gives $r=t-1$ and the side equations give amplitudes $gt/(x-e_j)$. The site-zero equation is
$$
 (iv-V)t=iv,\qquad V=g^2\sum_j (x-e_j)^{-1},\qquad
 h=|t|^2=\frac{v^2}{v^2+V^2}.
$$
Take limits at the poles. Equal velocities give $|r|^2+h=1$. This is the familiar [side-coupled scattering law](sidepair-protocol.md) with the physical energy split specified on the outgoing lead.

Use five disjoint bands of half-width $a=.00005$ centered at $.011+j/5$, $0\le j<5$. Within each use amplitude $\cos(\pi s/(2a))/\sqrt{5a}$ at offset $s$, zero outside. Each band has mass $1/5$. The first four delay overlaps vanish by summing roots of unity. The two test inputs multiply the amplitude by $(1\pm e^{2\pi i(x-.20)})/\sqrt2$.

* On the lower three bands $v>.1$, $|V|<.0047$, so $h\ge1/(1+.047^2)$.
* On the upper two, $|V|\ge g^2(1/a-1/(.2-a))>12.49$. Hence $h<.00161$ there.
* Consequently $.59867<p<.60065$. The successful residual is below $.6(.211)+.4(.00161)<.13$ from the mean of the low bands and the leakage bound. The [66L certificate](fivefringe.md) therefore applies even without a scattering simulation.

The computed incident mean 2.661 divides into 1.184414 reflected, .126635 transmitted and 1.349951 held in matter. These are means across **all** launches. There is no clipping on the occupied right band. The mean outside the mark on successes is the transmitted term per trigger.

## How late is late enough?

Take the incoming scattering preparation with no bound component, and let the source waveform be centered at the junction at time zero in the free propagation convention. On the two link sites $n=0,1$ the exact wave packet is the Fourier integral with coefficient
$$
 F_n(x)= f(x)t(x)e^{ikn}/\sqrt{2\pi v(x)}
$$
and time multiplier $e^{-2\pi i(d+x)t_{\rm read}}$. The normalization follows by changing variables from momentum-normalized waves to $x$. The derivative of the probability on the right is the link current $4\pi J\Im(\psi_0^*\psi_1)$. Its integral over the real line is $\int |f|^2 h\,dx$ by Parseval and $v=2J\sin k$. The right mass starts at zero asymptotically since all incident velocities point right. Equivalently, integration by parts on the transmitted half-line at large negative times bounds each amplitude by a constant times $(|t_{\rm read}|+n)^{-1}$ and the sum of squared bounds tends to zero. The limiting right mass is the final bit probability.

For either time tail past magnitude $T$, the absolute integrated current is bounded by
$$
 2\pi J\sum_{n=0}^1\int_{|s|>T}|\psi_n(s)|^2ds
 \le 2\pi J\sum_{n=0}^1\frac{\|F_n'\|_2^2}{(2\pi T)^2}.
$$
For reproducibility, $|v'|\le5$, $|k'|\le10$ on the bands and $|t'|\le1000$. The last follows from $(|v'V|+v|V'|)/(v^2+V^2)$. On the lower bands $|V'|<.021$. Near a pole at distance $s\le a$, use $|V|\ge .999g^2/s$ and $|V'|\le g^2(s^{-2}+(.2-a)^{-2})$. The singularity cancels. The normalized incident amplitude derivative norm is $\pi/(2a)$ for the basic input and at most $\sqrt2\,\pi/(2a)+2\pi/\sqrt2$ for the coherent settings. All vanish continuously at the band edges. Differentiating $F_n$ now gives $\|F_n'\|_2<63,000$.

At $T=10^6$ the error on any final bit probability is below **.000316**. This sufficient wait is deliberately conservative. It also bounds changes between later **unobserved** times. The proof supplies no persistence after intervention or an incoming reverse pulse. The source is a scattering state, with no exact finite launch edge. For example, at time $-10^8$ the right probability is below $3.16\,10^{-8}$. Projecting the ideal state there onto a ready bit and normalizing would change later probabilities by at most .000178 by pure-state trace distance. This estimates a preparation tolerance, without deriving a finite source that prepares the left and side amplitudes.

A real apparatus must keep the mark stable, prevent reflections from lead ends and sustain coherence on the relevant time scales. Meter bandwidth and residual energy are separate asymptotic calibrations. The bit-current bound does not certify a finite-time calorimeter.

## Reproduction and limits

Run **python3 -B sidepair.py**, seed 66013. The script solves three simultaneous amplitudes for every energy, compares to the eliminated formula and checks energy and norm to $10^{-8}$. A second integration uses the two link waveforms on an FFT grid and the current over a full discretized period. That checks the flux convention. The separate time-tail proof is necessary because the grid is periodic. [Mesh refinement](sidepair-steps.csv) from 8 to 256 samples per band reduces the largest discrepancy against Gaussian quadrature from $2.4\,10^{-7}$ to below $3\,10^{-13}$. The coarsest two grids miss the requested tolerance.

[Illustrative asymptotic counts](sidepair-trials.csv) were 11,093 and 3,339 of 12,000 per phase. Use [the existing decision and tolerances](fivefringe.md), allocating finite readout and preparation errors inside the budget. There is no additional inferential test. Increasing the half-width a hundredfold takes activation to .77536 and the residual to .24989. That variant fails the calibration. The contrast alone is insufficient to accept the design.

This example removes a programmed shutter and a sharp spectral mask, at the expense of a prepared spectrum, a special link and a long-lived bit. It still assumes the one-excitation sector and a probability rule. What happens if the same contact receives a wave whose excitation number was never fixed?
