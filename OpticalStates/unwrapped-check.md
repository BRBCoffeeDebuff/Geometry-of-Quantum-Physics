# 38Z · What to measure

[Reader](unwrapped.md) · [Mathematics](unwrapped-proof.md) · [Before calculation](unwrapped-protocol.md)

## A preparation test

Assume a tunable offset rotor coupled to a mode in a one-photon number state. For example, the offset would have to be calibrated by independent spectroscopy of a charge ladder. Use the same rectangular exchange at $g=1/32$, duration $16\pi\hbar/E_0$, in two randomly interleaved preparations. In one set the initial offset to zero. In the other draw it uniformly on $[-1/4,1/4]$ and keep it fixed during the launch. A success requires a calibrated final vacuum reading and one added momentum unit. Record the momentum, remaining number, times and every loss or ambiguous result on all other trials. A thresholded vacuum report alone could confuse loss with transfer.

The [calculated rates](unwrapped-test.csv) are 0.999268 and 0.124356. With 16 independent launches **per setting**, reject the specified pair if the zero-offset set gives eight or fewer hits or the uniform set gives nine or more. This is the midpoint rule (0.561812). The family error is at most $2\exp[-2(16)(0.437456-0.02)^2]<0.0076$ by Hoeffding, conditional on a total adverse bias bound of 0.02 per rate. Bound each count both ways for ambiguous records and claim rejection only if it persists. The small sample suffices for a coarse contrast, not accurate rate estimation.

The main risk is offset drift compared with the narrow resonance. Independently measure the excitation frequency, kinetic curvature and offset distribution, use separate resonant oscillations and clock calibration for coupling and duration, and known photon and momentum standards for number errors, stray excitations, lifetime and readout response. Propagate the resulting uncertainty sets through the pulse model. If they do not meet the bias budget this sample design does not apply. All other variants are diagnostic. A discrepancy tests this preparation and exchange. Conventional quantum evolution is the calculation. A classical graded intensity without a calibrated detector has no unique count prediction. No experiment or topology test is claimed.

## Checks

* The [solver](unwrapped.py) evolves the complete tridiagonal ladder down to $k=-16$ by diagonalization. The analytic pair curve is only a comparator. [Independent integration](unwrapped-rk.csv) uses the product basis of seven momenta and seven photon numbers at common cutoff $k=-5$, propagating in the free interaction picture with DOP853. Coarse tolerances miss the $10^{-9}$ criterion by up to $4.36\times10^{-9}$ in probability. At relative tolerance $10^{-12}$ the largest state error is below $5.6\times10^{-14}$. The [main table](unwrapped-data.csv) has maximum work-balance residual below $2.1\times10^{-16}$.
* [Quadrature and cutoff](unwrapped-grid.csv) vary independently. Across the six strengths and four densities, 32 and 64 Gauss–Legendre points miss the 512-point result by up to 0.05125 and 0.02581. At 128 and 256 the maxima are $1.32\times10^{-11}$ and $1.76\times10^{-14}$ or less. Moving the cutoff to −6 or −24 changes rates by at most $2.3\times10^{-16}$. These are convergence checks, without a rigorous floating-point enclosure. The [301-point scan](unwrapped-scan.csv) draws the figure only.
* The uniform density is 2 on the band. The smooth density is $4\cos^2(2\pi q)$. For the scaled and narrow packets multiply the latter by a Gaussian of width $g/4$ and $g^{3/2}$ respectively and renormalize. Integrate to the band edge or twelve Gaussian widths, whichever is closer. The omitted Gaussian tails are below $10^{-30}$ in probability. At $g=1/256$ the rates in this order are 0.01641, 0.03238, 0.94172 and 0.99610. The narrow packet gives $g\sigma_\theta\sqrt{1-P_g}=0.49961$. The column **lower** bounds the concentration functional $E$ in the proof, before the amplitude correction.
* For the [integral](unwrapped-limit.csv), set $x=\sqrt{1+u^2}$. Integrate $(1-\cos\pi x)/(x\sqrt{x^2-1})$ from 1 to infinity, removing the lower singularity with $x=\cosh t$ up to 2. The upper nonoscillatory part is $\pi/6$. The cosine part uses Fourier quadrature. The last two tolerances agree through eleven decimal places.
* [Change the relative phases](unwrapped-mixture.csv) of the quadrature amplitudes. The histogram agrees with incoherent mixing within $1.2\times10^{-16}$ on that mesh. This illustrates the exact symmetry using a shared propagator. Half an atom of probability at rest gives 0.56181 at the primary strength. Turning off the drive gives zero. Fixed [off-resonance controls](unwrapped-control.csv) include the reverse steps. The pair approximation misses the asymmetry between offsets of opposite signs.

From the repository root use the [pinned environment](README.md#replay). There is no sampling seed. Grid nodes are integration points.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/unwrapped.py
python3 -B OpticalStates/unwrapped_plot.py
~~~
