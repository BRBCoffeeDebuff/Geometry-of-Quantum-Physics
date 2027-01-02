# 75Y · What two overlapping pulses can leave behind

[Index](README.md) · [Prior work and test design](fractionalspread-protocol.md) · [Program](fractionalspread.py) · [Data](fractionalspread-data.csv) · [Grid](fractionalspread-mesh.csv) · [Random checks](fractionalspread-controls.csv) · [Trials](fractionalspread-trials.csv) · [Replay](README.md#replay)

Two brief flashes can look very much alike even when their nominal colors differ. Imagine a receiver that leaves exactly ten energy units for one and eleven for the other. Reading the deposit would identify the flash perfectly every time it left a mark. **How often can that happen?**

For the two histories in this picture, a receiver with equal success rates can do this on at most **15.85%** of trials. If the receiver instead marks 90% of the first inputs and 80% of the second, the ratio of deposited energy to nominal angular frequency must have a standard deviation at least **3.91% of its mean** among marks. We never had to choose a value for the unit of action. A second wire telling the receiver which flash was sent would invalidate both limits.

![Two finite oscillations look similar. As the instrument accepts more of them, a positive minimum relative spread develops.](fractionalspread.png)

The qualification **nominal** matters. Even a single quantum of light in a short wave packet can have a spread of frequencies. Conventional physics can give the energy of a particular spectral component as $\hbar\omega$ while the energy divided by the center frequency varies. The calculation rules out a stronger claim about the name on the source dial. It leaves the spectral law open.

## What the geometry gives

Take normalized pure histories $u_i$, overlap $g=|\langle u_1,u_2\rangle|$, positive frequencies $\omega_i$, positive prior probabilities $r_i$ and one common instrument. Use **all** degrees of freedom available to the receiver in defining the two histories. Let $p_i>0$ be the unconditional probabilities of a specified mark. Let $P_i$ be the conditional laws of a common energy reading $Q$ on those marks. No physical energy-conserving implementation is assumed in optimizing a readout. A restricted energy store can make attainment harder.

In fact only the following geometric condition on the measured laws is needed,

$$
 g\le f+\sqrt{p_1p_2}\,A,\qquad
 f=\sqrt{(1-p_1)(1-p_2)},\qquad A=\int\sqrt{dP_1\,dP_2}.
$$

For standard quantum mechanics apply Cauchy–Schwarz to the positive effect for each outcome, then the triangle inequality and refine partitions. All failures have been grouped together, giving them the greatest possible overlap. Equivalently the distance between square roots of the record probabilities cannot exceed the phase-aligned input chord $\sqrt{2-2g}$. No minimization over paths of light is required. Classical models obeying that same statistical condition have the same bound. A noiseless classical observer given both quadratures of a single field over the interval could read the frequency directly. That is a different observation model.

Set $c=(g-f)_+/\sqrt{p_1p_2}$. A value above one already rules out the instrument. For different frequencies and a nonzero constant action, $Q$ would have disjoint laws. Hence $c=0$ is necessary. With common rate $p$ this says $p\le1-g$, the known unambiguous discrimination limit. On a continuous family of normalized histories, one fixed instrument cannot make such exact nonzero deposits at positive rates throughout any interval. Fix one frequency with rate $p>0$ and approach it by others with positive rates. Their overlaps tend to one while $f\le\sqrt{1-p}<1$. Even allowing the nearby rates to approach zero does not help. Sharp spectral eigenstates at different frequencies do not have this continuity in norm.

## Sharp fractional bound

Let $w_i=r_i p_i/\sum_j r_jp_j$ be the composition of the marked sample. Put $Y=Q/\omega_i$ for a trial prepared with label $i$, and suppose $m=\mathbb E Y>0$ and $m_2=\mathbb E Y^2<\infty$. Define

$$
 K=\frac{w_1 w_2(\omega_1-\omega_2)^2 c^2}{w_1\omega_2^2+w_2\omega_1^2}.
 \qquad
 \boxed{\frac{\operatorname{sd}(Y)}{m}\ \ge\ \sqrt{\frac{K}{1-K}}.}
$$

The useful geometric quantity is the sine of the angle between the vector of readings and the constant function in the probability inner product. Its square is $1-m^2/m_2$. This makes the result insensitive to rescaling every energy by the same positive factor.

**Proof.** For any trial action $b$, write $v_i=w_i/\omega_i^2$, $v=v_1+v_2$, $\lambda_i=v_i/v$ and introduce the comparison law $D=\lambda_1 P_1+\lambda_2P_2$. Its posterior fraction for label 1 is $t=\lambda_1 dP_1/dD$. Completing the square at each reading gives

$$
 \mathbb E(Y-b)^2
 =v\int\big[(Q-b(t\omega_1+(1-t)\omega_2))^2
   +b^2(\omega_1-\omega_2)^2 t(1-t)\big]\,dD.
$$

The integral of $\sqrt{t(1-t)}$ is $\sqrt{\lambda_1\lambda_2}\,A$. Squaring and using Cauchy–Schwarz gives $\mathbb E(Y-b)^2\ge K b^2$ for **every** $b$. Divide by $b^2$ and minimize at $b=m_2/m$. The left side becomes $1-m^2/m_2$. This proves the result. Merely substituting the measured mean for $b$ gives a weaker bound. The conditional posterior calculation is covered by [prior work on binary decisions](fractionalspread-protocol.md).

**Equality.** Choose the two posterior values $t_\pm=(1\pm\sqrt{1-4\lambda_1\lambda_2 c^2})/2$. They straddle $\lambda_1$. Give them probabilities under $D$ with that mean. For a point of mass $d$, give its two conditional laws masses $dt/\lambda_1$ and $d(1-t)/\lambda_2$. Report $Q=b(t\omega_1+(1-t)\omega_2)$ for an arbitrary $b>0$. This makes the square vanish and $t(1-t)$ constant. Coincident posterior points or identical carriers require just one amount. In this construction $\mathbb E Y=b(1-K)$ and $\mathbb E Y^2=b^2(1-K)$ by conditional averaging, so the fractional bound is reached.

For an actual pure-state measurement use components $\sqrt{p_i\,P_i(j)}$ on the two success labels. Add failure vectors of lengths $\sqrt{1-p_i}$ with inner product $g-\sqrt{p_1p_2}c$ in a separate space. This is possible since the remainder is in $[0,f]$. The two columns have exactly the input Gram matrix after phase alignment, so an isometry on their span exists. This construction is a common measurement, even when the two inputs coincide. It can require an independent work supply and a programmable register. It does not derive a Hamiltonian for the detector.

## Worked example and falsification attempt

On the interval $[-1,1]$ use normalized complex envelopes $e^{i\omega_i t}/\sqrt2$ with $\omega_1=10,\omega_2=11$. Then $g=\sin(1)=.84147$. This finite interval is a model of accessible temporal modes. An abrupt rectangular mode is not a strictly positive-frequency free photon. For a different implementation use the measured **full** overlap. Orthogonal source tags reduce it to zero even if the wave traces are unchanged. With equal priors and the two mark rates .9 and .8, $c=.82502$. The optimal outputs at $b=1$ are 10.21048 and 10.78952. The relative spread is .039095. With equal priors and no misses it is .040057. A more concentrated intensity proportional to $\cos^2(\pi t/2)$ raises the first bound to .04440.

The [code](fractionalspread.py) refines midpoint overlaps from 8 to 8,192 cells against independent quadrature, builds the isometry, then independently rotates a projective measurement of the filtered pair and fits its energies by least squares. Agreement is better than $10^{-8}$, with refined overlaps within $10^{-6}$. We also tried 1,500 random complex isometries with three, five or twelve reporting outcomes and two failure coordinates. None beat the bound. These searches check the proof and give no independent empirical evidence.

## One fixed experimental comparison

Randomly interleave $2^{20}$ preparations of each pulse. Freeze a reference action $b$ before looking at the data. Record the actual local energy at a specified time and all mark and miss flags. Use a calibrated bounded readout $0\le Y/b\le2$ on marks. A clipped or noisy instrument tests its reported values only. Do not remove overflows or missed trials. On a mark tally a binary event with independent probability $(Y/b-1)^2$, on a miss tally zero. Let $L_i$ be its unconditional probability. This randomized scoring gives exact binomial limits. The proof implies

$$
 \sum r_iL_i\ \ge\
 \frac{r_1r_2(\omega_1-\omega_2)^2 (g-f)_+^2}
 {r_1p_1\omega_2^2+r_2p_2\omega_1^2}.
$$

Use one-sided exact limits at .001/4 for each upper $L_i$ and lower $p_i$. Widen each by .0001 for independently bounded systematic error. Use a lower overlap $g-.001$, propagate the lower mark probabilities in $f$ and conservatively substitute ones for $p_i$ in the denominator. Reject compatibility when the upper left side is below the lower right side. The four limits tolerate dependence between the mark and the randomized score. The overlap, pulse preparation, source isolation, common response, frequency ratio and readout calibration are physical prerequisites. The bound uses no assumption that the tested $b$ is the true mean.

In 20,000 synthetic repeats the median conservative floor was .001101. A receiver given the label and paying the nominal energy had upper loss about .000108, and failed in every repetition even with the adverse bias control. The optimal physical measurement within the unrestricted instrument model had upper loss about .001523 and never failed, including the adverse variant. Adding independent centered .05 action noise to the recorded ratio also passed. The single primary rule has risk at most .001 under its assumptions. Other designs are exploratory. A failure points first to extra information about the source, incorrect overlap, selection or miscalibration. There is no observed departure from quantum mechanics.

**Next.** Stop treating a carrier label as an exact frequency. Test whether a finite set of broadband preparations can check the energy law for the spectral components themselves.
