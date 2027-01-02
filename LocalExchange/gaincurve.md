# 74N · The finite sweep fails a remote consistency test

[Index](README.md) · [Prior work and test design](gaincurve-protocol.md) · [Program](gaincurve.py) · [Data](gaincurve-data.csv) · [Certificate](checks/gaincurve_bound.py) · [Enclosures](checks/gaincurve-bound.csv) · [Refinement](gaincurve-checks.csv) · [Quantum comparison](gaincurve-quantum.csv) · [Rank](gaincurve-rank.csv) · [Distances](gaincurve-distance.csv) · [Trials](gaincurve-trials.csv) · [Replay](README.md#replay)

**The proposed extension of the sweep to a remote preparation fails.** Imagine that your colleague can choose how to sort the distant half of a pair. You receive no label, message or setting from them. Ordinary quantum mechanics predicts exactly the same statistics in your laboratory either way. If the two needles on your device report the full deposits of [Note 12](../PhaseRouting/README.md) for the state associated with each distant label, those needles give the choice away.

This is a reason to reject that extension. It provides no evidence that a signal can travel faster than light. A programmed oscillator experiment has a perfectly ordinary way to obtain the difference. Someone supplies the two gains to the local controller. We cannot assume those numbers are available for free on one member of an entangled pair.

![The two choices trace different curves of the two local deposits. Even a coarse event separates the certified ranges at duration 32. The dashed common rate is illustrative.](gaincurve.png)

**A coarse comparison already suffices.** At duration 32, count the fraction of all launches for which *both* local branches receive at least .20 of the original action. Allow each reading an error of .01 of the original action. The first basis requires a fraction of at least 55.54%. The second allows at most 12.38%. The gap survives even if another 2% of launches at each setting are spoiled arbitrarily. No label or timing coincidence is needed.

## The assumption being tested

Let $L,R$ be orthogonal modes. Give the two laboratories the state
$$
 (|LL\rangle+|RR\rangle)/\sqrt2 .
$$
At the remote end choose a real orthonormal basis with coordinates
$$
 (\sqrt p,\sqrt{1-p}),\qquad(\sqrt{1-p},-\sqrt p),\qquad 0<p<1.
$$
Ordinary contraction gives those same two local rays, each with weight $1/2$. **The added premise** is that each conditional local record has exactly the direct sweep law for that ray, with squared gains $(p,1-p)$ or its swap, fixed incident action $N>0$, common duration and independent uniform residual share $x$. No apparatus setting here changes locally. The words “direct sweep law” already make a strong assertion that a fixed detector can perform a gain-dependent operation on an unknown input. Neither the pair nor that assertion is derived in Note 12.

In the model use two signed action changes divided by $N$, $q=(q_1,q_2)$. They equal two outgoing column intensities in the original conservative sweep. The phase-independent reset does not change them. Swapping the gains exchanges their joint coordinates in distribution by $x\mapsto1-x$. Thus the event on the plot has the same probability for **each** remote label in a given basis. Even changing the relative frequencies of those two labels cannot repair the gap. Missing labels need separate treatment.

**Shortest conventional comparison.** The two unnormalized local projectors sum to $I_2/2$ for every basis. For any fixed local instrument the probability of a record event with effect $E$ is therefore $\operatorname{tr}(E)/2$. This includes an arbitrary rotor coupling to an independent local apparatus, all delays, misses marked at infinity, saturation and losses, provided the same instrument is used. Adding all remote effects, including misses, gives the identity. No specific value for the common rate follows without a calibrated instrument. This comparison uses no conversion from fractional action to a photon count. The [decomposition principle is prior work](gaincurve-protocol.md).

## Exact result at every positive finite duration

Fix $0<T<\infty$ and any reference $p_0$ strictly between 0 and 1. The two unconditioned **exact analog pair** laws at $p_0$ and $p$ in this extension are mutually singular for Lebesgue-almost every $p$. That means some event has probability one in the first and zero in the second. The curves can cross. Singularity concerns their probability measures, not disjoint pictures. The exceptional set can depend on $T,p_0$. For example $1-p_0$ gives the same equal-weight mixture. The theorem is separate from the specific two-basis interval result.

The reason is a mismatch of dimensions. At a fixed gain the single hidden number traces a curve. When both the gain and the hidden number vary, **two independent directions** appear in the two readings. It takes a proof to exclude accidental collapse of the whole surface to one curve at a special time.

### 1. Two freestanding detunings

In physical time measured in the inverse frequency unit, put $s=t/T$,
$$
 a(t)=-.2+1.4s^2(3-2s),\quad b(t)=.4\sin^2(\pi s)/\sqrt2 .
$$
Starting at $(1,0,0)$, solve
$$
 i\dot u=a u+b(v+w),\quad i\dot v=b u+d v,\quad i\dot w=b u+e w .
$$
Let $F(d,e)=(|v(T)|^2,|w(T)|^2)$. We use arbitrary real $d,e$ only to prove a property of this analytic map. The propagator amplitudes are entire in the two detunings by the uniformly convergent Dyson series on compact parameter sets. The populations and their Jacobian determinant are real analytic.

First remove the last arm. Its absence defines a two-mode transfer $f(d)=|v(T)|^2$. For large real $d$, integrate the formula
$$
 v(t)=-i\int_0^t e^{-id(t-r)}b(r)u(r)\,dr
$$
by parts once. The norm is one and $\dot u$ stays bounded independently of $d$, so $v(t)=O(1/|d|)$ uniformly for fixed $T$. Hence $f(d)\to0$.

**It cannot vanish identically.** Otherwise the entire *amplitude* vanishes for all complex $d$. Take $d=iY$ with $Y>0$ and multiply both amplitudes by $e^{-Yt}$ to obtain $U,V$. Then
$$
 U'=(-Y-ia)U-ibV,\qquad V'=-ibU .
$$
Writing $A(t)=\int_0^t a(r)\,dr$ and $B=\max|b|$, variation of constants gives
$$
 V(t)=-i\int_0^t b(r)e^{-Yr-iA(r)}\,dr+R(t),\qquad
 \|R\|_\infty\le TB^2\|V\|_\infty/Y.
$$
Since $b(r)=\kappa r^2+O(r^4)$ near zero with $\kappa=.4\pi^2/(\sqrt2 T^2)>0$, the integral is uniformly $O(Y^{-3})$. Absorb the remainder bound for large $Y$, so $R=O(Y^{-4})$. At $t=T$ the first term is $-2i\kappa/Y^3+O(Y^{-4})$ by integrating the leading power against the exponential. Thus $V(T)\ne0$ for large $Y$. This argument uses no physical amplifier or imaginary frequency. It proves nonvanishing by analytic continuation. Consequently $f'$ is nonzero on some interval.

### 2. The two-output Jacobian cannot vanish identically

Send the real detuning $e$ to $+\infty$ with $d$ in a compact interval. The same integration by parts bounds $w=O(1/e)$. Duhamel's formula on the remaining pair then gives $F_1\to f(d)$ and $F_2\to0$ uniformly. Also $\partial_d F_1\to f'$ uniformly. To check that step, the differentiated three-component solution starts at zero and is driven by the vector $(0,v,0)$ in its Schrödinger equation. Its norm is at most $T$ by unitarity. Its center derivative in time is bounded independently of $e$, so integration by parts in the last arm gives $\partial_d w=O(1/e)$. Apply the same two-component comparison, with the additional source difference $v-v_{\mathrm{two\ modes}}=O(1/e)$.

Assume $\det DF$ is identically zero. Choose a closed interval of $d$ where $f'$ has a strict sign and is bounded away from zero. For all sufficiently large $e$, $F_1(\cdot,e)$ is strictly monotone there, with ranges containing the same nonempty open interval $J$ inside the limiting range. At each $c\in J$, follow the unique level $d=d(c,e)$ with $F_1=c$. Along it,
$$
 \frac{d}{de}F_2(d(c,e),e)=\frac{\det DF}{\partial_d F_1}=0 .
$$
The limit at infinity is zero. Thus $F_2$ vanishes on an open strip of levels and by analyticity everywhere. This contradicts the nonzero two-mode limit with the arms interchanged. Therefore the determinant is nontrivial for **each** fixed $T>0$.

### 3. Return to the physical square

On $0<x,p<1$ the map to $(d,e)$ is
$$
 (x,p)\mapsto\left(\frac{x}{x+p},\frac{1-x}{2-x-p}\right),\qquad
 \det\frac{\partial(d,e)}{\partial(x,p)}
 =\frac{p-x}{(x+p)^2(2-x-p)^2}.
$$
The equal-score diagonal collapses to the single detuning pair $(1/2,1/2)$. Off the diagonal the image contains an open set. Thus the composed analytic map $Q(x,p)$ to the two populations also has nontrivial determinant. By [Mityagin's zero-set theorem](gaincurve-protocol.md) its critical points have planar measure zero.

Take $S$ to be the two reference curves $Q([0,1],p_0)$ and $Q([0,1],1-p_0)$ together. They are smooth compact images of intervals, with zero planar area. On the regular set $Q$ admits a countable cover of neighborhoods with smooth local inverses. Each inverse sends area-zero sets to area-zero sets, by taking smaller compact neighborhoods where it is Lipschitz. Including the critical set, $Q^{-1}(S)$ has area zero. Fubini gives zero $x$-length on almost every slice $p$, and likewise on almost every reflected slice $1-p$. The reference always lands in $S$. The other basis almost surely misses it. This proves the claim and also works for absolutely continuous conditional share laws.

For these fixed good alternatives, shrinking the neighborhood of the compact reference set to zero sends its alternative probability to zero by continuity from above. This supplies no uniform resolution for a chosen laboratory. The rank argument fails with vanishing coupling, at $T=0$, or on a source concentrated at the tie. In the slow limit, at equal tag weights both basis mixtures converge weakly to the same pair of single-port point masses for uniform shares. Exact discrimination at finite time and agreement on coarse measurements in the limit are consistent.

## A certificate that does not need exact readings

For $p=.70$ and $.02$, use $T=32$ and the single symmetric event on the plot. The [integer program](checks/gaincurve_bound.py) reuses [Note 13's Taylor residual bounds](../PhaseRouting/FollowUp/deposits.md#computer-assisted-proof-for-the-specified-pulse), changing the rational detunings and interval test. In both cases they lie in $[0,1]$, so the original error estimates apply. At the midpoint of each dyadic cell let $m$ be the calculated smaller population and $\epsilon$ the certified norm error. Add $3\epsilon$ to the probability uncertainty. Across that cell add 16 times the larger departure of $d-e$ at an endpoint from its midpoint value. This is the integrated operator norm after removing a common phase, because the frequencies move oppositely. The probability change for any projector is at most the ray angle traveled. The minimum inherits the same bound.

Count as guaranteed only cells with lower value at least .21, and exclude only cells with upper value below .19. Unresolved cells count against both conclusions. This gives the following [continuum enclosures](checks/gaincurve-bound.csv), including a possible .01 error of each reading.

| Remote basis | Guaranteed | Possible at most | Ideal 1,024-node estimate |
|---|---:|---:|---:|
| .70 | 2275/4096 | 1357/2048 | .63379 |
| .02 | 11/128 | 507/4096 | .10840 |

The minimum difference before additional corruption is $1768/4096=.431640625$. This is a computer-assisted proof conditional on the stated integer evaluation and error bounds. No statistical independence of mesh points is used.

## A decision with finite data

This is first a **consistency test on paper**. An emulator can compare the two ensembles with the gain sent explicitly. A remote test would require an independently established, fixed local meter realizing the conditional action law with no gain message. No such meter has been demonstrated. Independently calibrate $N$, both signed rotor changes, duration, clock alignment, background, coupling and all routes by which the settings could leak. In a paired experiment select spacelike separated random settings, store a complete row for every scheduled trial, and compare unconditional local records before joining to any remote labels. Keep no-read events as failures of the threshold with time $+\infty$. Count tags lost, clock failures, corrupt inputs and unresolved local records within the error budget. There is no intrinsic timestamp model here. Inspect unconditional times, misses and all local marginals for instrument dependence. The formal rule uses only the prespecified split event.

Permit at most .02 total variation change from arbitrary replacements at each setting after the meter allowance. Equivalently, couple to an ideal population with at most .02 corrupted launches per setting. Then the predicted difference is at least .391640625. For $n=2048$ independent trials per setting reject this extension if
$$
 \widehat P_{.70}-\widehat P_{.02}<.391640625-\sqrt{\log(1000)/n}=.3335637\ldots.
$$
The one-sided Hoeffding error is at most .001 conditional on the calibrations. For a true zero difference the chance of failing to reject is at most $\exp(-n\,(.33356)^2)$. Of 20,000 [simulated experiments](gaincurve-trials.csv) the rule rejected all equal-rate cases and one case at the least favorable boundary used in the simulation. Any observed dependence would first require an audit of the apparatus, pairing, clocks and model. No claims of observed signalling or detector counts follow.

## Reproduction and decision

* Run `python3 -B LocalExchange/gaincurve.py` in a disposable copy with seed 74014. The unshifted complex DOP853 integrator in physical ports is independent of the integer calculation in sum and difference coordinates. At .70 the duration-32 estimates on 256, 512 and 1,024 nodes are .63281, .63281 and .63379, against .63406 in the [12,800-node archive](checks/quarterreturn-archive.csv). At .02 they are .10938, .10742 and .10840. [Refinements and swaps](gaincurve-checks.csv) agree to $10^{-7}$. [Numerical derivatives](gaincurve-rank.csv) are diagnostics. [An independent quantum calculation](gaincurve-quantum.csv) tests the same complete 15-outcome local measurement on both projected tags and sums all outcomes of the remote apparatus.
* [Finite resolution](gaincurve-distance.csv) matters. At duration 128 every tested .02 point was within .01 in each coordinate of a sampled reference point, against about 7.5% at duration 32 on the finest reference grid. Proximity to a mesh is descriptive. The measured split fraction uses neither curve fitting nor a nearest-point classifier.
* At repository root use `python3 -B LocalExchange/checks/gaincurve_bound.py` for the separate exact interval check. Use `--write` only to regenerate its table in a disposable copy. No baseline tables change.

**Decision.** Abandon the extension that treats the full finite-time deposits of the programmed oscillator as readable outputs for each remotely assigned ray. This conclusion does not require fractional photons or a theory of collapse. The next question is whether a fixed local instrument could approximate this whole family of direct records even without a remote laboratory.
