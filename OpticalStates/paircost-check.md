# 40E · A certificate, two independent integrations and a possible test

[Reader](paircost.md) · [Proof](paircost-proof.md) · [Predeclared comparison](paircost-protocol.md) · [Replay](README.md#replay)

## Bound all histories with one polynomial witness

Let $Y=(x,z)$ denote the two derivatives from [§4](paircost-proof.md#4-why-the-two-weights-have-opposite-parity). Write $L=l^TY$, $Q=Y^T GY$ in orthonormal coordinates, with $G$ positive semidefinite. The dual of $N=\|x\|+\|z\|$ is $N_*(r)=\max(\|r_x\|,\|r_z\|)$. For any trial $Y_0$ and $\mu\ge0$ use
$$
\frac{L(Y_0)^2}{\max(N(Y_0)^2,Q(Y_0)/\delta)}
\ \le B(\delta)\le\
\left[N_*(l-\mu GY_0)+\mu\sqrt{Q(Y_0)\delta}\right]^2 .
$$
The lower side rescales a nonzero trial. The upper side splits the load and uses Cauchy–Schwarz for $G$ and the dual norm inequality. This needs no assumption of optimality or smoothness of a maximizing pair.

**Search for the witness.** Use $N(Y)^2=\min_{0\le r\le1}(\|x\|^2/r+\|z\|^2/(1-r))$ with the endpoint limits. At fixed multiplier $\lambda$ solve $(D_r^{-1}+\lambda G)Y=l$ with $D_r$ diagonal in the two blocks, entries $r,1-r$. The quadratic maximum of $2L-N^2-\lambda Q$ can be found by maximizing over $r$ as well. The expression before maximizing over $Y$ is jointly concave by the quadratic perspective. The derivative of the resulting value at interior $r$ is the difference of the squared block norms of $l-\lambda GY$. Normalize $Y$ by $N$, and search for a multiplier giving $Q=\delta$ unless the blank constraint is slack. The certificate does not rely on the root search.

An initial root search overflowed for degree four at $\delta=0.001$. At this coarse resolution it is the **energy** constraint that is slack. The scaled solution $G^{-1}l$ already works with derivative norm about 0.9443. The [solver](paircost.py) checks that branch on well-conditioned matrices and guards the multiplier search. Very large bases can make $G$ almost singular, so the unregularized inverse is skipped above condition number $10^{12}$. The [grid](paircost-grid.csv) reports finite-space values for degrees 4 through 96. The dual column there refers to that finite space only.

**Independent rational check.** Use the [rounded degree-24 coefficients](paircost-trial.csv) divided by $10^{12}$ in ordinary shifted Legendre polynomials $P_n(2t-1)$ for the derivatives, odd indices for $x$, even for $z$, starting at one. The multiplier is stored in the same units. The squared derivative norms are the sums of squared coefficients divided by $2n+1$. For these unnormalized polynomials use [Sadov's logarithmic moments](paircost-protocol.md) on equal parities and integrate the Legendre derivative recurrence on opposite parities,
$$
G_{nm}=
\begin{cases}
2/[\pi(n+m)(n+m+2)(1-(n-m)^2)] & n-m\ {\rm even},\\
(-1)^{n+1}(n-m)/[2(2n+1)(2m+1)] & |n-m|=1,\\
0&\text{otherwise}.
\end{cases}
$$
The derivative $g'$ has coefficients $(-F/10,F/10)$ at 1 and 3 with $F=\sqrt{288\pi}$. Thus the ordinary load coefficients against the basis are $(-1)^{n+1}F(G_{n3}-G_{n1})/10$. For a residual of these pairings use the **dual** squared norm, multiplying each square by $2n+1$ and summing by parity.

The [checker](paircost_cert.py) uses fractions and integer square roots. Truncate the dual sum at $M=256$. Beyond it and for $m\le M/2$ one has $|G_{nm}|\le8/(3n^4)$, using $\pi>3.14$, $n>256$ and $n^2/4-1$ in the last denominator. Thus the omitted squared residual for either block is at most
$$
\left[\tfrac83(F/5+\mu\sum_j |Y_{0j}|)\right]^2 /(2M^6),
$$
since $2n+1\le3n$ and the tail of $n^{-7}$ is at most $1/(6M^6)$. First compute this bound with the rational substitutes for $F,\pi$, then include the perturbation of the full residual norm.

The bracket for $\pi$ is $[3.141592653589793238,3.141592653589793239]$, obtainable for example by the alternating arctangent series in Machin's identity with 16 terms for each arctangent. The rational $F$ differs by less than $10^{-16}$ by squaring. Since on zero-mean derivatives $\|K\|\le1/\pi$ by [40D](faint-proof.md) and $\|H\|\le1/\pi$ by Poincaré, the operator error from $\pi$ is below $10^{-18}$ and load error below $10^{-15}$. With $N(Y_0)<2$, $\mu<1000$, $10^{-14}$ covers each of the errors in $Q(Y_0),L(Y_0)$ and the residual norm. The checker rounds square roots and endpoints outward. Only the intervals in the [certificate table](paircost-bound.csv) carry this guarantee.

|Blank allowance / energy allowance|Lower|Upper|
|---:|---:|---:|
|1|0.2434668980|0.2434668981|
|0.1|0.2075977561|0.2075977562|
|0.03|0.1783288865|0.1783288869|
|0.01|0.1564549872|0.1564549968|
|0.003|0.1249696689|0.1249701091|
|0.001|0.0955374884|0.0955428866|

The upper endpoints bound $J/E$ at every energy for the stated ratios. The lower endpoints concern the limiting optimum. The reciprocal of the primary coefficient is about 6.39. It is the best limiting ratio of **allowed** energy to joint success when $d/E=0.01$, and the per-setting construction approaches it with mean energy close to the allowance. This does not fix an energy on any trial.

## Three numerical cross-checks

1. [Time integrals](paircost-integral.csv) bypass the logarithmic moments. Split the square on its diagonal, write the lower triangle as $(t,tv)$ and substitute $t=s^6,1-v=w^6$ to integrate the endpoint logarithms by Gauss quadrature. Change the order from 24 to 60 to 132. The final absolute errors in $Q,L^2$ were below $9\,10^{-15}$ for all six ratios.
2. [Disk calculation](paircost-disk.csv) takes $t=(1+\tan(\theta/2))/2$ on the circle. For the Fourier series of the complex trace $a+i b$, the harmonic extension multiplies coefficient $c_n$ by $r^{|n|}$. Stretching is $2\pi\sum |n||c_n|^2$ and signed area is $\pi\sum n|c_n|^2$. Thus the defect is $4\pi\sum_{n<0}|n||c_n|^2$. This is the conventional one-sided spectrum derivation of the loop picture. For an even grid split the Nyquist contribution equally between signs. From 256 to 65,536 samples the largest absolute error falls from $5.3\,10^{-5}$ or less to below $2.1\,10^{-9}$. The reversed sign exchanges the two spectral halves. The real control has zero signed area. The [drawing mesh](paircost-mesh.csv) uses 4,096 samples and the [time weights](paircost-shapes.csv) are a separate display grid.
3. [Finite coupling](paircost-data.csv) uses the banded momenta in the proof, with widths 0.2, 0.02 and 0.002. Use the degree-24 solution, two real drives and three physical modes spanning their two labels and the photon. Integrate **amplitudes** for the probe projection. The displaced blank overlap for labels $z,z'$ is $\exp(z^\dagger z'-(\|z\|^2+\|z'\|^2)/2)$. For a displaced incident photon multiply this by $1-|\langle e,z'-z\rangle|^2$ as in [39W](twoaxis-check.md). For joint vacuum use $-\langle z,e\rangle e^{-\|z\|^2/2}$. The [independent number expansion](paircost-fock.csv) constructs coherent vectors by recurrence and applies $a_e^\dagger-\overline{z_e}$, at 5, 10 and 16 levels per mode, with 4, 6 and 10 nodes per momentum band. Maximum absolute errors versus the 12-node overlap calculation fell from $4.1\,10^{-6}$ or less to below $1.9\,10^{-15}$. At zero drive all three rates vanish and conditional columns are left empty. The width 0.002 at $E=10^{-6}$ gives $J/E=0.1561422$, consistent with the finite band factor $(1-0.002/2)^2$.

Run [paircost.py](paircost.py), which calls the checker, then [paircost_plot.py](paircost_plot.py) per the [replay](README.md#replay). The checker also runs independently against the rounded trial file. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic quadratures with no time stepping, random seeds or experimental trials.

## An accessible rejection of the commuting description

Keep $E=0.1$, width 0.02, forward phase. Interleave independent calibrated cubic photons and blanks. Record every signal and every downstream monitor click. On photons measure the signal fraction $p$ and fraction $j$ with **both** a signal and a downstream click. On blanks measure $d_{\rm act}$. With a calibrated whole-line monitor whose click effect dominates $0.8(I-|\Omega\rangle\langle\Omega|)$, $J\ge p-j/0.8$. The inequalities $p>0.010$, $j<0.004$, $d_{\rm act}<0.003$ imply $J>0.005>d_{\rm act}$. This tests the [normal selected operations](paircost-proof.md#3-an-oriented-boundary) without measuring the energy of every attempt.

Under the finite design $p=0.0162682$, $J=0.0150668$, $d_{\rm act}=0.0009637$. If the monitor background on vacuum is at most 0.001 and its effect is diagonal in photon number, $j\le p-0.999J=0.00121646$ rounded upward. Take 30,000 launches per input with absolute systematic shifts bounded by 0.0003 in each probability. Require at least 348 photon signals, at most 88 joint monitor clicks and at most 61 blank signals. The [three one-sided binomial tails](paircost-test.csv) with Bonferroni allocation sum to less than 0.0413 under the boundary tests, and the summed miss bound on the stated design is below 0.000202. This is one primary comparison. The other phase and widths are controls. Precalibrate source mixtures, all-mode efficiency, optical loss, coincidence gating, dark events, dead time, phase errors and unwanted feedback. Extra statistical calibration uncertainty needs an allocation of its own. Failure to meet the cuts is inconclusive. No data were collected. A violation would constrain the meter model within conventional quantum optics.
