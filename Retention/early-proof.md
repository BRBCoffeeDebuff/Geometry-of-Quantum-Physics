# 31Q · A sharp causal bound from a measured operation

[Plain-language explanation](early.md) · [Literature and limitations](early-protocol.md) · [Code](early.py) · [Record](README.md)

## 1. Which device class?

Adopt the clock and Fourier sign of [31P](echo-proof.md), subtract the same calibrated flight time in all comparisons, then label remaining slots $n\ge0$. Fix finite input and output polarization dimensions. Take a stationary, causal, passive linear response with success paths $\ell$ that the observer cannot resolve. The fields have zero prehistory. A polarization amplitude in path $\ell$ transforms by an analytic matrix $A_\ell(z)$ with $z=e^{i\omega\Delta}$. Assume finitely many paths and bounded analytic filters, allowing arbitrarily long memory. A missing photon is a failure. Every frequency has its **unnormalized** completely positive success operation

$$
\mathcal E_z(\rho)=\sum_\ell A_\ell(z)\rho A_\ell(z)^\dagger,\qquad
\sum_\ell A_\ell(z)^\dagger A_\ell(z)\le I .
$$

This restriction excludes frequency conversion, preloaded energy and a hidden label that records the absolute launch time. The path basis is fixed across the band within a given realization. Frequencies themselves may be coherent. Any stronger promise, such as a measured flash histogram, poses a different optimization problem.

Use the vectorization of [31O](surface-proof.md). Flatten each $A_\ell(z)$ into **one row** of a matrix $F(z)$ in output-input order, without complex conjugation. If $J(z)$ is the measured Choi matrix, then

$$
S(z)=J(z)^T=F(z)^\dagger F(z).
$$

The transpose follows directly from which index is conjugated in the Gram product. Assume $S$ is a positive semidefinite Laurent polynomial of finite order, including possibly deficient rank and isolated zeros. The assumption is about the measured data, not the duration of every competing device.

**Claim.** One finite passive realization of these data maximizes the cumulative probability of success by every deadline, for every input at once. The comparison holds separately for any one fixed analyzer on output polarization and an optional finite retained reference, repeated identically in every slot. The bound concerns summed unread paths. It is a consequence of the [established outer factor and Schur complement theorems](early-protocol.md). This section translates them to a physically admissible comparison.

## 2. Turn a deadline into a least-squares problem

First allow arbitrary column sequences $p$ in the flattened coordinate space. For a deadline $N$ take their polynomial prefix $p(z)=\sum_{n=0}^N p_n z^n$. Let $P_N$ keep just coefficients 0 through $N$. Define

$$
B_N(p)=\inf_{q}\int_{-\pi}^{\pi}
(p+z^{N+1}q)^\dagger S(z)(p+z^{N+1}q)\,\frac{d\theta}{2\pi},
\qquad z=e^{i\theta}.
$$

The infimum runs over arbitrary square-summable analytic vector series $q$. Polynomials suffice by density. There is no normalization constraint on the auxiliary continuation and it need not be a physical launch. In particular this is not optimization over paths reaching a future detector. The functional uses only the measured spectrum.

For any candidate $F$, the integral is the squared norm of $F(p+z^{N+1}q)$ by Parseval. Causality leaves the prefix $P_N Fp$ unchanged for every $q$. Therefore

$$
\|P_N Fp\|^2\le B_N(p).
$$

The operator Fejér–Riesz theorem gives a polynomial factor $F_*$ with $S=F_*^\dagger F_*$ whose multiplication range is dense in all causal sequences taking values in some fixed subspace $E$. This is the meaning of **outer** here. Drop unused constant output coordinates to regard $E$ as the whole path space. For rank zero take the zero filter. No square inverse or strict spectral lower bound is needed.

The part of $F_*p$ after $N$, shifted back to slot zero, belongs to that same sequence space over $E$. There exist $q$ with $F_*q$ arbitrarily close to its negative. Thus the remaining energy can approach zero and

$$
B_N(p)=\|P_N F_*p\|^2.
$$

The same $F_*$ works for every prefix. An optimal finite filter exists even if a minimizing square-summable continuation does not. Equivalently, the maximal prefix Gram is the Schur complement of the spectral Toeplitz operator onto the initial slots. This is the projection argument behind the prior theorem. For a finite number of free slots it gives a decreasing sequence of **upper bounds** when the integral is exact. If the unknown portion is singular use the Moore–Penrose inverse in the Schur complement.

## 3. Why this controls photon and wave measurements

For a pure input write $x_{i r,n}$ for the amplitude in polarization $i$, reference coordinate $r$ and slot $n$. A fixed successful analyzer with matrix $D_{b,or}$ acts on output polarization $o$ and the reference, with $D^\dagger D\le I$. The path amplitude at analyzer output $b$ is $F p^{(b)}$ with

$$
p^{(b)}_{oi,n}=\sum_r D_{b,or}x_{ir,n}.
$$

This just expands multiplication of amplitudes before squaring. Truncate the input through $N$ first by causality. Sum the bounds $B_N(p^{(b)})$ over analyzer coordinates. Since the same factor attains them all, the sum is sharp. Mixtures follow by linearity. With no reference and a classical input, this also bounds energy for a passive linear analyzer. The probability statement assumes the single-excitation law. This use of the transpose of $J$ permits arbitrary complex inputs, including entanglement. Neither a fixed polarization spectrum of one input nor the total transmission alone supplies the stipulated matrix data.

The total accepted probability over all slots is the same for every realization by Parseval. When that probability is positive and first moments exist the bound also minimizes conditional mean arrival, by summing the late tails. A time-dependent analyzer or a gate counting only one slot need not respect the cumulative order. A common fixed conversion of slot units to seconds multiplies mean differences by $\Delta$.

**Physical completion.** Unflatten the rows of $F_*$ into $A_{\ell,*}$. Their success operation on the circle is the measured one. The polynomial remainder $I-\sum_\ell A_{\ell,*}^\dagger A_{\ell,*}$ is positive. Apply Fejér–Riesz once more to factor it as $L^\dagger L$. Stack $L$ below all the success amplitudes to obtain a rectangular polynomial $V$ with $V^\dagger V=I$ on the circle. If its last coefficient is $V_m$ with $m>0$, then $V_m^\dagger V_0=0$. For the projection $P$ onto the range of $V_m$, $(I-P+z^{-1}P)V$ is still polynomial and isometric with smaller degree. Iterate. The final constant isometry extends to a unitary with extra empty input ports. Reversing the steps implements each $I-P+zP$ with constant mode mixing and one-slot delays, all causal and passive. This proves attainability with unrestricted ancillary rails. The selected factor need not fit a prescribed material, size or locality constraint. The construction does not determine an optical path length from the data.

## 4. Try to make the device choose the bound

Use two diagonal success matrices

$$
A_0=\mathrm{diag}(.60+.24z,\ .20z),\qquad A_1=\mathrm{diag}(0,\ .60).
$$

The two nonzero columns of the flattened matrix form an upper triangular block with diagonal $.60+.24z,.60$. It has a bounded analytic inverse in the disk. This gives an outer factor for a rank-two measurement on four flattened coordinates. Use a common loss output

$$
L=\mathrm{diag}(\ell_0+\ell_1z,\sqrt{.60}),\qquad
\ell_0\pm\ell_1=\sqrt{1-(.60\pm.24)^2}.
$$

Its squared magnitudes supply the missing powers for H and V at all frequencies. An alternative device mixes the paths, delays the selected unit direction $v$ by $d$ slots and undoes the mixing. Its flattened factor is $(I-vv^\dagger+z^dvv^\dagger)F_*$. This multiplying matrix is unitary on the circle. **Every** measured operation is unchanged, even with the same loss amplitude.

For an H flash and $v=(1,1)^T/\sqrt2$ the earliest first-slot probability .36 falls to .18 for any positive $d$. At $d=1$ the second-slot probability rises from .0576 to .2088, a counterexample to a slot-by-slot bound. At all times combined both transmit .4176. The conditional mean increases by $d/2$ slots. The common earliest slot stays populated, so this is not a change of origin. Arbitrarily long waits are compatible with the identical spectrum. These devices realize the same conventional dynamics. A rule selecting the extremal device from the spectrum has no physical justification in this class.

## 5. Numerical and experimental checks

Run in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B Retention/early.py
MPLBACKEND=Agg python3 -B Retention/early_plot.py
~~~

* [Direct network](early-data.csv). Propagate polarization amplitudes in time including an explicit loss port and a path basis rotation. Separately sample $S$ in frequency using the delayed network. From those samples, discard the factor and compute $B_N$ by block least squares. Integrated power equals one including the loss channel. The bounds from 128 frequencies with 24 free slots agree with direct prompt propagation to $10^{-9}$ on all checked prefixes. The harness includes a complex path projection, a Bell pair, coherent complex inputs, and joint output and reference analyzers. Seed 3117000. These cases check the proof, not independent experimental trials.
* [Refinement and failures](early-refine.csv). In a one-slot query with $M$ continuation slots and a degree-one spectrum, more than $M+1$ equally spaced exact samples suffice to integrate the finite quadratic form without aliasing. With $M=8$ and only eight samples the apparent optimum falls essentially to **zero**. The continuation can wrap into the first slot on that grid. This is an invalid bound. With 64 or 512 samples it is .360000019. At 16 free slots and 512 samples the difference from .36 is under $10^{-13}$. The small singular-value threshold in the finite pseudoinverse is $10^{-12}$ relative to its largest singular value.
* For a scalar factor $(1+az)/(1+a)$ with $0<a\le1$, the exact first-slot bound for a unit flash is $1/(1+a)^2$. With $M$ free slots the excess is
  $a^{2(M+1)}/[(1+a)^2\sum_{j=0}^M a^{2j}]$.
  Indeed the tail after removing the common scale is $(a+q_1,aq_1+q_2,\ldots,aq_M)$ with $q_0=1$ implicit. The vector $((-a)^M,(-a)^{M-1},\ldots,1)$ annihilates every adjustable column. Projecting the fixed part on this remaining direction gives the expression, also valid at $M=0$. All sufficiently sampled scalar checks match to $10^{-9}$. For $a=.4$ eight slots suffice at $10^{-6}$. For $a=1$ the spectral zero on the circle leaves an excess $1/[4(M+1)]$. Even 128 free slots still give .251938 instead of .25. Exact cancellation would require the non-square-summable sequence of alternating unit coefficients. The finite solver's slow convergence is real, independent of counting noise.

**Proposed test of selection in an emulator.** Use an independently characterized single-photon time mode, H polarization, passive network and a clocked photon counter on each success path. Record first slot, all late arrivals and all other launches. The spectrum must be measured independently of these timings, with a justified finite-degree model. Independently check baseline, spectral coverage, coherence, polarization extinction, path mixing, arrival jitter, detection efficiencies, source brightness, multiple excitations, dead time, pileup and accidental counts. A late or missing signal is never removed from the denominator. A calibrated first-slot prediction including all uncertainties must be within .03 of the stated probability for each alternative.

At 2,048 independent attempts, reject mandatory fastest transfer if at most 552 first-slot records occur (fraction below .27). The [exact binomial tails](early-design.csv) at .33 and .21 bound false rejection by $1.88\times10^{-9}$ and miss by $5.87\times10^{-11}$. The [simulation](early-test.csv) gave 697 versus 363. Seeds 3117001–2. The higher exposure checks sampling only. The 12 marginal binomial ranges jointly cover at least 99% under the simulation. Calibration would need its own simultaneous guarantee. A failure to reject challenges the predicted slowing only at the promised sensitivity. A low count by itself cannot refute the upper bound. The comparison applies to a specific hypothesis that an optical device must realize that bound despite the hidden path control. A guide engineered to wait is already a mathematical counterexample. There is no claimed fundamental-physics anomaly.
