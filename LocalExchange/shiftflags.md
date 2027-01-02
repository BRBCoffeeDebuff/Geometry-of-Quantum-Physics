# 90B · Which coincidences expose a hidden phase error?

[Index](README.md) · [Prior work and test design](shiftflags-protocol.md) · [Program](shiftflags.py) · [Data](shiftflags-data.csv) · [Optical calculation](shiftflags-optics.csv) · [Graph gaps](shiftflags-trials.csv) · [Controls](shiftflags-controls.csv) · [Precision](shiftflags-budget.csv) · [Records](shiftflags-records.csv) · [Replay](README.md#replay)

Can we catch a mismatch using ordinary output counters in place of the [two-photon converter](pairdrain.md)? Give the second photon a frequency shift, send the two into opposite sides of a balanced beam splitter, and record both outputs. Sometimes **one photon on each side is evidence that two alternatives failed to cancel**. The frequencies tell us which coincidences have that meaning.

At three frequencies choose no shift with probability $3/7$, one step up with probability $2/7$ and one step down with probability $2/7$. In an ideal apparatus an aligned pair never raises a flag. Every pair completely outside the aligned space raises one with probability at least $3/7$. Ordinary interference with no shift can miss an error entirely.

![The guaranteed fraction of errors caught as the band widens, and an illustrative whole-run limit from counted flags](shiftflags.png)

The blue schedule uses small shifts more often. The gray curve is a numerical upper bound on the best possible worst-case performance with any one common random integer translation in this setup. These guarantees address joint state preparation, conditional on the photon count, calibrated operations and measurement rule.

## The flag and why it works

Each input has one photon in labels $0,\ldots,d-1$, $d\ge2$, with equal spacing $\Omega$ in angular frequency and a common carrier. Pick a signed integer $r$ independently of the input and translate the second arm by $r\Omega$. This requires a coherent device and, conventionally, work $\hbar r\Omega$ per translated photon. Provide room for shifted lines outside the original band. Do not wrap them around. The two polarizations, spatial profiles and arrival envelopes must match.

**Count a flag** when both output ports have a photon and both measured labels are in
$$
I_r=\{0,\ldots,d-1\}\cap\{r,\ldots,r+d-1\}.
$$
All triggers remain in the denominator. No tag, one tag, a bunched event or a coincidence outside the overlap contributes zero. Include equal labels in the definition since their ideal coincidence amplitude vanishes. Real ports need sufficient frequency and time resolution. If a tag is ambiguous, handle its possible effect as a calibration error.

For a pure input with amplitudes $z_{ij}$, substitute
$$
a_i^\dagger\to(c_i^\dagger+e_i^\dagger)/\sqrt2,\qquad
b_j^\dagger\to(c_{j+r}^\dagger-e_{j+r}^\dagger)/\sqrt2 .
$$
The amplitude for labels $i,k$ in opposite ports is $(z_{k,i-r}-z_{i,k-r})/2$. Both input strings have total $s=i+k-r$. In the overlap both exist. Outside it, a single amplitude can give a coincidence even for a perfect input. The two assignments of distinct output labels therefore contribute $|z_{k,i-r}-z_{i,k-r}|^2/2$. This is the [frequency-shifted Hong–Ou–Mandel interference law](shiftflags-protocol.md).

The probability adds across totals without measuring the total in advance. In a fixed sum with $n$ splits index them by the first label measured from its smallest allowed value. The two possible first labels are now $i,k\in\{0,\ldots,n-1\}$. Their required shift is $i+k-(n-1)$, since the original endpoint labels add to $s$. Write $p_r$ for the shift distribution. For amplitudes $f$ on this interval the flag probability is the quadratic form

$$
F_n(f)=\tfrac12\sum_{i<k}p_{i+k-(n-1)}|f_i-f_k|^2.
$$

Every constant amplitude within each sum gives zero. All the following inequalities on vectors extend to mixtures and arbitrary spectator systems. In particular the test compares only alternatives with the same total energy. Knowing the common launch phase is unnecessary. Independently drifting phases within the translation device would change the test.

## A guaranteed schedule

Write $H_m=\sum_{r=1}^m 1/r$, $H_0=0$. Use
$$
c=(3/2+2H_{d-2})^{-1},\qquad
p_0=3c/2,\qquad p_{\pm r}=c/r\quad(1\le r\le d-2).
$$
All other shifts have zero weight. Let $F$ be the total flag effect and $P$ the [ideal aligned projector](pairarrival.md). Then
$$
\lambda_d(I-P)\le F\le I-P,\qquad
\lambda_d=\frac{3}{3+4H_{d-2}}.
$$
The lower coefficient is attained for this schedule. The upper bound holds because the effect cannot exceed identity and vanishes on $P$.

**Proof.** Reflect the interval by $R f_i=f_{n-1-i}$. Symmetry of the schedule makes the even and odd subspaces orthogonal for this form. On odd functions the unshifted test alone gives $p_0\|f\|^2$, with equality at $n=2$. On even functions, reverse the second summation index in the ordered double sum to obtain
$$
F_n(f)=\frac c2\sum_{i<j}\frac{|f_i-f_j|^2}{j-i}.
$$
The only possibly missing distance $d-1$ connects equal endpoints for an even function.

This is [Onofri's discrete Tuck operator, Appendix A](https://arxiv.org/pdf/physics/0407098#page=11) with sign and normalization adjusted. For completeness let $Lf(i)=\sum_{j\ne i}(f(i)-f(j))/|i-j|$. On $f(i)=i^k$, factor the difference of powers. For each exponent $a=0,\ldots,k-1$ we obtain
$$
i^{k-1-a}\left(\sum_{j<i}j^a-\sum_{j>i}j^a\right).
$$
The leading term is $2i^k/(a+1)$ by summing powers. Thus polynomials of degree at most $k$ are invariant with diagonal coefficient $2H_k$. Symmetry makes the orthogonal polynomial of each degree $0\le k<n$ an eigenvector. Its reflection parity is $(-1)^k$ by uniqueness of the monic orthogonal polynomial. Outside the constant, the first even degree is two, giving $cH_2=3c/2$. At $n=1,2$ no nonconstant even direction exists. This proves the bound.

Uniformly sampling the same $2d-3$ shifts instead gives $F_n(f)=n\|f\|^2/[2(2d-3)]$ on centered vectors. At 128 lines the worst-case probabilities are 0.00395 for uniform sampling and 0.12161 for the inverse-distance schedule.

## Is a constant sensitivity possible?

Let $\lambda^*_d$ maximize the worst probability over **all** single-shift distributions chosen before the run with this flag. Reflection maps $p_r$ to $p_{-r}$ without changing the minimum. Mixing the two cannot decrease it. Use a symmetric schedule and drop useless shifts. For $n=2$ a guarantee $\lambda$ requires $p_0\ge\lambda$. For each $3\le n\le d$ test the centered quadratic $f_i=(i-(n-1)/2)^2-(n^2-1)/12$. Its norm squared is $n(n^2-1)(n^2-4)/180$. On even functions the energy is $\frac12\sum_{r>0}p_r\sum_i|f_{i+r}-f_i|^2$ over valid pairs. Summing the squared differences yields
$$
\lambda\le\sum_{r=1}^{n-2}
p_r\frac{30r^2(n-r)((n-r)^2-1)}{n(n^2-1)(n^2-4)}.
$$

Multiply by $1/(n+3)$ and sum over $n$. For a fixed $r$, extending its positive terms to infinity gives coefficient
$$
\sum_{n=r+2}^{\infty}\frac{30r^2(n-r)((n-r)^2-1)}
{(n-2)(n-1)n(n+1)(n+2)(n+3)}
=\frac{3r}{2(r+1)}\le\frac32.
$$
Indeed the reciprocal denominator is $\int_0^1 t^{n-3}(1-t)^5\,dt/120$. Substitute $k=n-r$ and sum $\sum_{k\ge2}k(k^2-1)t^{k-2}=6/(1-t)^4$. Now $2\sum_{r\ge1}p_r\le1-\lambda$. Consequently
$$
\frac{1}{1+\frac43 H_{d-2}}\le\lambda^*_d\le
\frac{1}{1+\frac43\sum_{n=3}^d1/(n+3)} .
$$
Both sides have leading term $3/(4\log d)$ with natural logarithm. A single random shift loses sensitivity slowly but unavoidably. This result says nothing about adaptive receivers or nonlinear interactions. The finite upper bounds in the graph use the individual quadratic inequalities in a linear program before summing them.

## A failed stronger claim and a five-line solution

The harmonic schedule is not exactly optimal for every finite band. At five lines its guarantee is $9/31$. In the five-split sector set the two endpoints equal and the three interior values equal, then subtract the mean. The Rayleigh quotient is $5(p_1+p_2+p_3)/6$, so together with $p_0\ge\lambda$ we get $\lambda\le5/17$.

Take $(p_0,p_{\pm1},p_{\pm2},p_{\pm3})=(5,4,2,0)/17$ per signed shift. Odd functions already pass the lower bound. For the five-split even vector $(a,b,c,b,a)$ put $u=a-b,v=b-c$. Its squared centered norm is $(6|u|^2+4\operatorname{Re}(\bar u v)+4|v|^2)/5$. Multiplying the energy by 17 gives $4(|u|^2+|v|^2)+2|u+v|^2$, at least five times the squared centered norm. The three- and four-split even quotients are $3p_1/2$ and $p_1+p_2$, both $6/17$. Hence **$5/17$ is exact**. The finite optimum in general remains open.

## What can be measured

For the seven-arm, three-frequency example, select a random pair as in [89Z](cappedpairs.md). If $q$ is the true ideal flag probability, the whole preparation has leakage at most $(63/8)q/(3/7)$. A detector with joint survival at least 0.49 on all genuine flags and additional downward probability bias at most 0.00002 gives $q\le(q_{\rm recorded}+0.00002)/0.49$. This needs a uniform calibration or a verified effect inequality, including coherent misalignment. Extra false positives alone weaken the bound safely. False negatives, accidental masking and adversarial loss need an independent bound.

Use 100,000 independent triggers for this flag and 100,000 others for the full total distribution. With **three hypothetical flags**, the exact one-sided binomial upper limit at error 0.005 is 0.000109771 rounded up. With ideal rounded counts, the [89Z histogram procedure](cappedpairs.md) at error 0.005 and variation bias 0.0002 gives 0.009080. At simultaneous confidence at least 99%, adding the square root of the leakage bound gives **0.07884** rounded up. This excludes an invariant event discrepancy of 0.10 or more. Ten flags instead give 0.10275 and are inconclusive. The full histogram remains a demanding independent measurement. No loss correction for that instrument follows from the pair efficiencies.

For a fully dephased uniform pair, the probability is $\operatorname{Tr}(F)/9=13/63$ before loss. With identical independent 70% efficiency per photon and no background the expected flag rate is 0.10111 versus zero for a perfect shared start. The zero-, one- and two-tag rates are 0.09, 0.42 and 0.49 with sufficiently resolved number detection including bunched arrivals. The simulated dephased run gave 10,159 flags in 100,000 trials compared with expectation 10,111 and standard deviation 95.3. Check dark gates, timing overlap, translated sidebands, source number, counter recovery and replay of every shift independently. The model uses common temporal modes and a trigger window wide enough to collect each pulse. Unmodeled contamination beyond the bias allowance invalidates the precision claim.

**Broken controls.** The even three-split amplitude $(1,-2,1)/\sqrt6$ never flags without translation. At three lines, dropping the overlap condition falsely flags 15.87% of ideal aligned pairs. Wrapping the shifted line at the edge falsely flags 22.90% at phase increment 1.26 radians. Complete distinguishability gives 34.13% for the aligned intensity profile. An initial test expecting a response from reversing only the $(0,0)$ amplitude failed. That sector has only one split and its phase is invisible. Reversing $(0,1)$ instead gives a 9.52% flag rate.

Run **python3 -B LocalExchange/shiftflags.py** in the [pinned environment](README.md#replay), seed 90002. Literal two-boson amplitudes with the $\sqrt2$ factor for coincident occupation reproduce the operator within $10^{-9}$ including the reserved nine-line case. The graph calculation tested every width up to 128 at the largest band. The linear program gives an upper bound using selected test vectors, checked at $10^{-7}$, with no statistical interpretation.

The shortest conventional derivation is the beam-splitter substitution above. Classical fields obey the same single-mode mixer equations. Their intensity readouts require a counting and phase model to predict coincidences. This test assumes one photon in each arm and the quantum probability rule. It gives a way to read the geometric error with a different receiver. It has yet to explain an individual event or the energy it deposits.
