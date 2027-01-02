# 83D · A qubit between two photon numbers

[Index](README.md) · [Prior work and test design](twonumbers-protocol.md) · [Program](twonumbers.py) · [Data](twonumbers-data.csv) · [Endings](twonumbers-checks.csv) · [Gates](twonumbers-gates.csv) · [Cuts](twonumbers-cuts.csv) · [Trials](twonumbers-trials.csv) · [Replay](README.md#replay)

Suppose a pulse contains 943 photons across the signal and its reference. The early portion can contain 710 photons or 711, with the late portion making up the difference. The apparatus can put the first 710 aside the same way in both cases and keep the remaining uncertainty in two coherent levels. The late measurement can then interfere the alternatives, even though their photon numbers during storage were different.

In a deliberately prepared test with these two possibilities the error rate of one reading is about **1.33 per million**. Erasing the phase between the possibilities and leaving the reader unchanged raises its error to **7.20%**. This comparison tests a particular apparatus. A reader designed for erased inputs could do better.

The more interesting effect is smaller. Conditional on how the pulse ends, those two early alternatives have slightly different relative weights. This moves the receiver's effective setting even though no information went back in time. In one calculation the change reduces the [previously derived cost of forgetting](memoryprice.md). In others it raises the cost. A full device must account for *all* possible early numbers.

![With three quarters arriving early the adjacent charge design beats the earlier local coefficient. Reversing its orientation hurts. Direct calculations approach the predicted ratios for two cuts.](twonumbers.png)

## The missing term in the earlier argument

Use [82V](lastphoton.md) with one unknown common phase for both portions. The label is one of three equally likely phases. Within each portion the signal and reference retain their relative phase. There is no other phase standard, preshared entanglement or channel beyond a qubit and ordinary flags. A wrong exclusion or absent report costs one. Define
$$
 z=1+\frac{\mu}{\mu+R}(e^{2\pi i/3}-1),\quad e=z^n,\quad g=z^N.
$$
Here $\mu$ and $R$ denote mean photon numbers in the signal and reference. $N$ is the total, $n$ one possible early allocation and $f$ the fraction of both rails sent early. Write $C(z)$ for the unit-diagonal Gram with forward cyclic entries $z$ and conjugate reverse entries.

Given $N$, the coherent pulse has early allocation amplitudes $\sqrt{P_N(j)}$, where $P_N$ is binomial with parameters $N,f$. Definite charge shift refinement allows a single Kraus map into two distinct memory charges to retain two early allocations $n,n+d$. Each of those numbers maps to only one of the two memory levels. Its output on the three labels is a scalar row with a rank-one Gram. Call the trace-one Grams $A,B$ and their unnormalized traces $a,b$. Terms for missing sectors vanish.

The memory states are orthogonal but can interfere at the end. For this flag the normalized final Gram is
$$
 X_N=m_N A\circ C(g/e)+(1-m_N)B\circ C(g/(e z^d)),\qquad
 \frac{1-m_N}{m_N}=\frac ba
 \prod_{j=0}^{d-1}\frac{(N-n-j)f}{(n+1+j)(1-f)} .
 \tag{1}
$$
Indeed the two output columns stack vertically, with late states of counts $N-n$ and $N-n-d$. The final apparatus can resolve $N$ because the shift is known and the **sum** of memory and late charges resolves it. The two pieces occupy the same combined total. Measuring the early number would turn these superposed columns into a mixture. The pure-state Gram optimization is then unavailable on that mixture.

With a recorded early count [83C](memoryprice.md) could use the same normalized early Gram for every late ending. Formula (1) shows exactly where that argument fails.

## Building a complete pair of alternatives

In this construction the three cyclic rotations of each rank-one Gram sum to the original early triple's Gram. Equivalently
$$
 \mathrm{tr}A=\mathrm{tr}B=1,\qquad
 \sum_i A_{i,i+1}=e,\qquad\sum_i B_{i,i+1}=e z^d.
 \tag{2}
$$
All indices are cyclic. Thus one can use three ordinary flags, each keeping **both** possibilities in the qubit. In each sector the three rows are an isometry on the occupied input span, by equality of Grams. This permits allocating a fraction of each early sector to such a pair, provided the shares across all pairs later sum to one.

We use the [83B target](shiftedtarget.md) $N_*=\nu-b_*$, where $\nu=\log(2)/(-\log|z|)$ and $b_*=S_2/S_1$. Let $Z(g)$ be the Hermitian square root of $C(g)$ with only the largest root positive. For $v=o+r(-2,1+s,1-s)$ and $o=(1,1,1)/3$, choose $r$, the target share $p=m_{N_*}$ and the two rank-one Grams so that
$$
 p A\circ C(g_*/e)+(1-p) B\circ C(g_*/(e z^d))
 = Z(g_*)\,\mathrm{diag}(v)\, Z(g_*), \qquad g_*=z^{N_*}.
 \tag{3}
$$
The target is a setting calculated from the source, not the realized ending. The parameter $s$ specifies the direction on the [83A curve](thresholdcurve.md). We explored $s=0,1,5/4$ and both assignments of the two rank-one components.

In the label Fourier basis (2) fixes the three diagonal entries of each matrix to the corresponding residue probabilities $q_k(e)=(1+2\Re(e\omega^{-k}))/3$ with $\omega=\exp(2\pi i/3)$, or those for $e z^d$. Each matrix thus needs two free phases. Along with $r,p$ this gives six real unknowns for the three complex off-diagonal conditions in that basis. At infinite reference power and $n/\nu\to f$ the two sets of diagonals coincide. Equation (3) then asks for a two-term split of a rank-two Gram with fixed Fourier diagonal. After scaling the diagonal to one, this is [known correlation matrix theory](twonumbers-protocol.md#further-screen-before-constructing-a-two-sector-operation). At finite power we solve the six conditions and verify the full matrix separately.

## Local error calculation

Put $\epsilon=3\mu/R$, $t=\nu-N$, $x=4|g|^2-1=\epsilon t+O(\epsilon^2)$ for fixed $t$. Keep $d$ fixed and $n/\nu\to f$. Expanding the odds in (1) gives
$$
 m_N=p+\epsilon(t-b_*)\,\eta p(1-p)+o(\epsilon),
 \qquad \eta=\frac{d}{2\log(2)(1-f)}.
$$
When evaluating leading terms let $e_0=2^{-f}\exp(if\log(2)/\sqrt3)$, $g_0=2^{-1}\exp(i\log(2)/\sqrt3)$ and let $A,B,p,v$ denote their limiting design values. Write
$$
 D=p(1-p)(A-B),\qquad T=\partial_x H_x(v)|_{x=0},
$$
where $H_x(v)$ is the matched early matrix of 83C. Equivalently $T_{ii}=0$ and $T_{ij}=e_0 c\, Z(g_0)_{01}(1-3v_k)/g_0$ on cyclic triples, with $c=1/(8\sqrt\beta)$ and $\beta=1/4+2\Re g_0^3$. This follows by differentiating the signed root's diagonal and using $Z(g)^2=C(g)$.

Pull (1) back through entrywise multiplication by $C(g/e)$. Compared with the matrix matched to the actual ending, (3) and the odds expansion give a difference
$$
 \epsilon(t-b_*)(\eta D-T)+o(\epsilon).
$$
Both terms have zero diagonal sum and zero cyclic sum by construction. At every ending the pulled-back matrix has the same two sums as the target. Consequently the linear functional subtracted in [83C, Eq. (2)](memoryprice.md) is the joint error exactly, since it is invariant under the three cyclic shifts. The signed gap has no first variation along that difference. Taylor expansion as in [83C, Eq. (4)](memoryprice.md) gives the leading branch excess for positive $t$,
$$
 c^2\epsilon^3 t(t-b_*)^2 K_{\rm pair}+o(\epsilon^3),\qquad
 K_{\rm pair}=\mathcal Q(T-\eta D)/c^2 .
$$
Here $\mathcal Q$ is the quadratic form in 83C. The component proportional to $D$ is absent when the early count is recorded. In the program the coefficient comes from the second-degree part of the trace identity after minimizing over both spectral-weight variations. The individual conditional relative excess multiplied by $R$ tends to $3\mu K_{\rm pair}(t-b_*)^2/t$ at a fixed positive shortfall.

## What survived the direct checks

| Early share | Optimal coefficient with recorded early count | Pair $d=1$ | Pair reversed | Pair $d=2$ |
|---:|---:|---:|---:|---:|
| 0.50 | 0.057525 | 0.141766 | 0.775822 | 0.996745 |
| 0.75 | 0.285036 | 0.154163 | 2.409912 | 1.765872 |

These are local coefficients for $s=5/4$, except for the count-resolving optimum. They omit the common shortfall factor. Direction, order, cut and charge spacing all matter. For $f=3/4$, $d=1$, $\mu=0.5$, $R=65{,}536$ and $n=45{,}426$, the ending $N=60{,}565$ gives a scaled relative penalty of 33.4015 versus 33.3806 predicted.

Run `python3 LocalExchange/twonumbers.py` in the [replay environment](README.md#replay). The [direction and spacing table](twonumbers-data.csv) and [continuous split scan](twonumbers-cuts.csv) are exploratory. [Finite-count checks](twonumbers-checks.csv) solve (3) then optimize the late weights from the full three-state Gram. [Independent gates](twonumbers-gates.csv) use binomial number amplitudes and singular value decompositions of the actual stacked columns. The same three flags apply in both sectors. The sum of flag probabilities, row orthogonality, Gram and error comparisons pass $10^{-9}$ tolerances. These are floating-point checks. The existence of a smooth design in an open neighborhood and the cost on an entire laser ensemble need separate proofs.

**Possible calibration.** For the example at the start fix $\mu=0.5$, $R=1024$, $f=0.75$ to specify the amplitudes, then deliberately prepare total 943 and just the two allocations, with squared weights 0.66076731554 and its complement, and coherent positive relative sign. These are engineered states. The launch is not selected from a laser sample. Use the three cyclic flags, undo the label rotation, and report uniformly at random on the complement of the planned reading span. Independently calibrate phase, number and every gate. Complete phase erasure between the two allocations gives error 0.0720433 against the coherent prediction 0.000001326 for this fixed reader. Count every missing answer as an error. Reject that complete-erasure control at at most one error among 90 independent trials. With absolute rate uncertainty 0.000020 the [exact binomial risks](twonumbers-trials.csv) give size 0.009564 and power over 0.99999. The table includes 30,000 repetitions, seed 83004. This diagnostic was selected during exploration. It is a prospective single comparison and supplies no evidence yet. It cannot test the much smaller difference between optimized receivers.

**Decision.** The previous variance argument needs modification when a qubit carries two distinct charges. A local improvement is possible. The next task is to assemble all the required early branches into one trace-preserving instrument, certify the limiting split and charge for every imperfect ending. Without those steps there is no counterexample for the all-launch comparison.
