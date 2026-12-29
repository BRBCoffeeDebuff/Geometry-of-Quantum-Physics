# 39W · Finite coupling and an independent counter

[Reader](twoaxis.md) · [Proof](twoaxis-proof.md) · [Screen](twoaxis-protocol.md) · [Replay](README.md#replay)

## Gaussian integration

Use an independent copy of the two momenta for the ket. Write $d=T(p,q)^t$, $d'=T(P,Q)^t$ in the $(e,s)$ basis,
$$
T=k\begin{pmatrix}-i&r\\0&c\end{pmatrix},\quad B=T^\dagger T,\quad
S=\exp[-(\|d\|^2+\|d'\|^2)/2+d^\dagger d'],\quad \delta=d'_e-d_e .
$$
Set $\ell=(p+i\epsilon q)/\sqrt2$ and use primed variables for the ket. With $x=k^2$, $\Delta=1+2x+r^2x^2$, the joint Gaussian integral with the factor $S$ has mass $1/\Delta$ and complex symmetric covariance
$$
C=\Delta^{-1}
\begin{pmatrix}(1+x)I&B\\B^t&(1+x)I\end{pmatrix}.
$$
Indeed $BB^t=x^2(1-r^2)I$. Inverting the precision matrix with off-diagonal blocks $-B,-B^t$ gives this expression. Its real part before inversion is positive definite. Wick pairings extend by Gaussian integration with complex coefficients.

The displaced photon overlap divided by $S$ is $1-|\delta|^2$. The blank gives 1. For the insertion $a_i^\dagger a_j$ the photon polynomial is
$$
\bar d_i d'_j(1-|\delta|^2)+\bar d_i [j=e]\delta
-[i=e]d'_j\bar\delta+[i=e][j=e].
$$
Use $a_j D(d)|1_e\rangle=d_jD(d)|1_e\rangle+[j=e]|d\rangle$ to check signs. The blank gives $\bar d_i d'_j$. Integrate each polynomial times $\bar\ell\ell'$ and $S$. The resulting number matrix $M$ is unnormalized. In particular, with $t=\epsilon r$,
$$
d_{\rm blank}=\frac{x(1-t)}{\Delta^2},\quad
p_{\rm hit}=\frac{xP(t)}{\Delta^3},\quad
\mathrm{tr}\,M=\frac{xL(t)}{\Delta^4},\quad
\Pr(\mathrm{hit},\Omega\mid1)=\frac{x(1+t)^2}{2(1+x)^4}.
$$
The last formula follows directly by integrating $-\ell\bar d_e e^{-\|d\|^2/2}$ and taking its squared modulus. The ascending coefficients of $P$ are $(2,2x-1,2x^2-2x+1,4x-x^2,x^2)$. The [rational checker](twoaxis_cert.py) lists $L$ as $(1-t)$ times a quintic. It brackets $r^2=96\pi^2/1225$ using the [39T bounds](matched_cert.py), then encloses every monomial and checks the counterexample with rational arithmetic before rounding the [printed bounds](twoaxis-bounds.csv). Decimal endpoints can coincide at the printing precision. The independent floating point pairing sum in [twoaxis.py](twoaxis.py) checks the polynomial evaluations.

The energy insertion uses the [39V](remains-proof.md) matrix with $H_{ee}=H_v=1/A$, $H_u=42/V$, $H_{es}=r(V-H_v)/c$ and $H_{ss}=(H_u-2r^2V+r^2H_v)/c^2$ for $c>0$. Contract with $M$ before conditioning. Averaging all outcomes gives added mean number $2x$ and added line energy $x(H_v+H_u)$ on either input. In the complete pair replace $H_u$ by $H_v$. At the primary local setting the blank energy cost is 0.473932. On photons the plus hit gives mean energy 0.58955 and the miss 5.06776, averaging to 4.78240 compared with 4.30847 incident. Energy units are $\hbar/\tau$. Probe preparation, clock, suspension, reading, reset and losses are unpriced.

## Independent checks

* Construct displaced vacuum vectors by the coherent-state recurrence, and the photon by applying $a_e^\dagger-\bar d_e$. Integrate amplitudes separately on a product Gaussian quadrature. This path uses neither the polynomial nor the Gaussian pairing answer. The [grid](twoaxis-grid.csv) changes nodes per axis from 12 to 24 at 14 levels per mode, then levels to 32 and finally both to 48 nodes and 56 levels. Across all 24 cases the largest final absolute discrepancy is below $2.2\,10^{-14}$, including the two held-out couplings and the complete pair. This is agreement of calculations, without trial sampling or a dynamical time step.
* The minus whole-mode null at $k=1$ broke an initial assumption that all nonzero couplings give a nonempty selected ensemble. The table now leaves those conditional fields blank. Integrating **amplitudes** matters. The wrong total-number parity after a signal has numerical weight below $10^{-20}$ at the primary point in the [four-record table](twoaxis-counter.csv). Removing the relative sign or using separate incoherent pointer counts would lose the phase contrast.
* Run the solver and [plotter](twoaxis_plot.py) per [Replay](README.md#replay). No random seeds. The [curve](twoaxis-curve.csv) is descriptive. No choice of its best point enters the test.

## Proposed test

Send a calibrated one-photon wave in $e$ into the line with the two pulses of [§1](twoaxis-proof.md#1-which-quarter-turn-fits). Set $k=0.2$. Randomly blind the identity of one coherent pointer projection for a batch. Allow the entire outgoing pulse to reach an independent mode-selective counter in $e$, with enough delay and separation for recovery. A complete-mode monitor is an ideal downstream reference and may require a longer window. Calibrate its selection with displaced pulses, its efficiency $\eta=0.8$ with reference number states and independent dark probability $b=0.001$ with blocked light. Record both bits on **every** launch. The other modes count toward total vacuum in the theory, yet this counter sees only $e$.

For the selected amplitude array $C_{nj}$ the meter-only probability is $(1-b)\sum_{nj}|C_{nj}|^2(1-\eta)^n$. Subtract from the hit rate for both bits. To fill in the other cells average the displaced blank no-count function $(1-b)\exp(-\eta|d_e|^2)$ over both momenta, multiplying first by $1-\eta+\eta^2|d_e|^2$ for a displaced photon. This last factor follows by normal ordering the no-count operator. The unsorted downstream marginal is invariant under changing the selected projection.

The joint rate is 0.002779 for plus and 0.103081 for minus. For 500 independent one-photon launches assign at most 26 joint events to plus and more to minus. Under absolute bias bounded by 0.003 in each rate the [binomial errors](twoaxis-test.csv) are below $9\,10^{-18}$ and $7.28\,10^{-5}$. This is a single preselected discrimination comparison. For a two-sided model check on a known sign, reject only outside the union of central 99% binomial intervals over the bias band, one primary sign. Repeat settings are controls. Calibrate relative phase, meter response, mode mismatch, vacuum contamination, multiphoton fraction, coincidence alignment, efficiency and dead time independently. A fraction $\xi$ of arbitrary interlopers can shift the rate by up to $\xi$ alone. If the total systematic bound cannot be met, recompute before collecting confirmatory data. No experiment was performed.

Classical linear waves with the same drives give the same endpoint response and unsorted mean added energy. They require a preparation and readout law to predict these conditional number records. Standard quantum optics gives the calculations above. A failure would challenge this source, meter and monitor model together. Neither a successful discrimination nor an empty field identifies a detector's deposited action.
