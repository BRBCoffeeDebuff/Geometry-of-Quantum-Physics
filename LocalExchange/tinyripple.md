# 64R · A nearly perfect balance can hide a large error

[Index](README.md) · [Prior work and test design](tinyripple-protocol.md) · [Program](tinyripple.py) · [Data](tinyripple-data.csv) · [Trials](tinyripple-trials.csv) · [Clock blur](tinyripple-blur.csv) · [Replay](README.md#replay)

How accurately must the [four mixer settings](fourphases.md) agree before we can trust a squared-amplitude law? Suppose we can vary the inputs as finely as we please and the change in summed response is below one part in a thousand **everywhere**.

Even then, at two nearly identical input ratios, the same detector could report a positive result with probabilities **.9 and .1**. It can have an ordinary sinusoidal timing fringe at both ratios. The failure is in how fast the response changes with the mixture of colors.

![A response with 153 cycles in log amplitude ratio keeps the balance error below .000574. A small ratio change reverses the fringe.](tinyripple.png)

## A uniform counterexample

Write $z=(a,b e^{i\phi})$, $x=\log(b/a)$ and $I=a^2+b^2$. Use
$$
 F_K(z)=I/2+Aab\cos\phi\cos(Kx),\qquad A=.8.
$$
Set the extra term to zero on the axes. This continuous, phase-blind, degree-two homogeneous response lies between $.1I$ and $.9I$. A complementary event can have response $I-F_K$. All pure-mode and attenuation calibrations work.

For a setting with midpoint angle $\gamma$ and $r=\cos\gamma>0$, one alignment shifts the log ratio in the surviving two-color arm by $\log r$, the other by $-\log r$. The other exit contains only one color. Since the open and closed sums agree for any constant interference coefficient, the absolute defect normalized by incident $I$ is bounded by
$$
 \boxed{A r\,|\sin(K\log r/2)|.}
$$
In detail, after centering the phase the interference part of the difference is $A r(ab/I)\cos(\phi+\gamma)[\cos(K(x\pm\log r))-\cos(Kx)]$. Use $2ab/I=1/\cosh x$. At $r=0$ both interference terms vanish.

Choose $K=2\pi n/\log3$ for an integer $n$. Every one-pass alignment in 64P is exact. The two-pass ratio is $7/9$. At $n=153$ the defect ceiling is .000573963, approached to within $10^{-8}$ by direct propagation. The [scan](tinyripple-data.csv) through a million cycles finds many smaller values. The scan uses floating point. The [rational check](checks/clock_bounds.py) also certifies a ceiling below .000574 and a distance above .39999 at 153 cycles, using a logarithm series with its geometric tail. Arbitrarily small errors follow analytically below.

For any candidate Hermitian quadratic form $Q$, subtract its normalized readings at $\phi=0,\pi$ and multiply by $\cosh x$. This gives a constant independent of $x$. For $F_K$ the result is $A\cos(Kx)$. If their maximum difference in normalized readings is $d$, the contrasts differ by at most $2d\cosh x$. Compare $x=0$ and $x=-\pi/K$. Then
$$
 d\ \ge\ \frac{A}{1+\cosh(\pi/K)}.
$$
The lower bound tends to .4 and at 153 cycles is already above .39999. Half the identity gives an upper bound of .4. **There is no uniform stability theorem with an error tending to zero** under the stated continuity and phase assumptions alone.

## Why adding any fixed finite list of such phases is insufficient

For finitely many nonzero ratios $r_i$, put $u_i=\log r_i/\log3$. Divide the unit cube in $m$ coordinates into $L^m$ equal boxes. Two of the $L^m+1$ fractional vectors $ju\bmod1$ share a box. Their index difference $n$ makes every $nu_i$ within $1/L$ of an integer. Either these indices are unbounded along a subsequence, or there is an exact common return and one can use its multiples. This is the elementary simultaneous approximation argument. All balance errors can tend to zero together.

The reasoning extends to a finite collection of fixed linear optical networks acting **diagonally in the two colors**. For output amplitudes $(u_i z_1,v_i z_2)$ every nonzero pair introduces only a fixed shift $\log|v_i/u_i|$. Hold the coefficient $\cos(Kx)$ frozen at the input value in all ports. Wherever every quadratic form satisfies the proposed summed comparison, these frozen responses agree exactly. Simultaneous approximation makes the error from unfreezing arbitrarily small, uniformly in the input after division by $I$, since there are only finitely many outputs of bounded gain. This argument requires the diagonal form. Mixing the two colors directly, a continuum of settings, an independent regularity bound or a sufficiently restrictive input model changes the problem.

## Controls and what is still measurable

Run **python3 -B tinyripple.py**. Independent complex propagation through the physical couplers checks both powers. In locating a near extremum the phase of the *difference* of two cosines requires the sine of their midpoint to have unit magnitude. An initial grid check aimed at zero midpoint instead, failed and was corrected. A held-out $r=1/2$ reveals a defect .39591 for this particular 153-cycle example. Adding that ratio cannot uniformly protect against a newly chosen response.

[45A](../OpticalStates/fourcopies-proof.md#why-the-exact-result-is-fragile) already exhibits high angular harmonics passing an approximate test. [Here](tinyripple-blur.csv) a response with $\cos(831\phi)$ passes both traversals within .00049. A wrapped Gaussian phase blur with standard deviation .15 radians retains a fraction $e^{-.15^2 k^2/2}$ of harmonic $k$, effectively erasing that example. The ratio counterexample uses only $k=1$ and retains 98.88% of its angular contrast. A clock with limited resolution does not in itself repair the theorem.

For a targeted test set $b/a=1$ and .99641620 and compare the two opposite-sign contrasts corrected by $\cosh x$. Prepare normalized coherent two-mode inputs with single-excitation readout. A fixed effect gives equal corrected contrasts. A classical intensity measurement with the same matrix makes the same prediction. The [simulated difference](tinyripple-trials.csv) is about 1.593. With 5,000 independent launches in each of four cells, count all trials including missed and invalid reports as specified zeros. For an absolute difference above .25, with bias bounded by .04, the two-sided sampling risk is at most
$$
 2\exp[-2(5000)(.21)^2/(2+2\cosh^2(\pi/K))]<3\times10^{-48}.
$$
This one preselected alternative is easy to see only if the inputs are controlled. At the two extrema, a log-ratio deviation below .00015 changes each cosine coefficient by less than .009 before the factor .8, using $1-\cos u\le u^2/2$. Include all remaining phase, normalization, calibration and detection effects independently. The required ratio precision worsens inversely with $K$. There is no reason to expect this engineered ripple in nature.

The exact theorem survives. Its use as a global inference from noisy tests fails. What remains attractive is a direct inequality for a **specific observed part of the clock**, which would avoid extrapolating the law to all fields.
