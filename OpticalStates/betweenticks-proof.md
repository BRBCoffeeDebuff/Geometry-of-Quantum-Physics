# Continuous interpolation, the mean split and a uniform timing test

[Reader](betweenticks.md) · [Checks](betweenticks-check.md) · [Literature and protocol](betweenticks-protocol.md)

## Exact least-cost curve

Use the [six calibrated delays](sixdelays-proof.md) with the same fixed effects $0\le A_i=2E_i\le I$, $\sum_i A_i=2I$ and $q_i=\langle A_i\rangle$. Time $t$ is in delay steps. The six distinct labels $S_j$ exhaust the pairs of four ports. At mean frequency $B=5/12$ above the edge, the spectral measure is uniform on $k/6$ for $0\le k<6$. The six sampled states $v_j$ are orthonormal and span the orbit. Remove the irrelevant carrier. The [periodic interpolation formula](betweenticks-protocol.md) follows by applying the inverse discrete Fourier transform,
$$
 v_t=\sum_{j=0}^5 f(t-j)v_j,\qquad f(u)=\frac16\sum_{k=0}^5 e^{-2\pi iku/6}.
$$
Every $A_i$ must act on $v_j$ by the eigenvalue $\mathbf1_{i\in S_j}$ from saturation. Thus, with removable singularities filled by continuity,
$$
 w_j(t)=|f(t-j)|^2=\frac{\sin^2(\pi(t-j))}{36\sin^2(\pi(t-j)/6)},\qquad
 q_i(t)=\sum_{j:i\in S_j} w_j(t).
$$
The weights sum to one by unitarity. This determines the curve regardless of the unobserved parts of the isometry. At integer $t$ it gives the assigned pair, and at nonintegers all $q_i$ lie strictly between zero and one.

For each label let $\bar j$ designate the complementary pair. Summing the readings at the two ports of $S_j$ gives $1+w_j-w_{\bar j}$ because every other pair shares one port. Hence the low sum $L$ is $1-\max_j(w_j-w_{\bar j})$. At every half step the six weights are two each of $(2+\sqrt3)/9,1/18,(2-\sqrt3)/9$. This gives
$$
 L\ge1-2\sqrt3/9=0.61509982\ldots
$$
with equality throughout the midpoints for the order $12,13,14,34,24,23$.

## Does reordering help over a full period?

Write $S(t)=\sum_i q_i(1-q_i)$. This continuous score vanishes exactly for whole pairs and is at most one. Let $H_d$ be the uniform full-period average of $w_jw_{j+d}$. The Fourier coefficients of $|f|^2$ are $(6-|k|)/36$ for $|k|<6$. Therefore
$$
 H_d=\frac{36+2\sum_{k=1}^5(6-k)^2\cos(2\pi kd/6)}{1296}.
$$
For circular separations $0,1,2,3$ the numerators are $146,24,8,6$. The matrix of pair intersection sizes equals all ones plus the identity minus the complement permutation. Consequently
$$
 \langle S\rangle=1-6H_0+2\sum_{\text{three complementary couples}}H_d
 \ \in [19/54,47/108].
$$
Opposite and adjacent placements respectively attain the endpoints. Since the two high deficits sum to $L$, as do the low readings, their combined squared sum is at least $L^2$. Thus $S\le2L-L^2$. Jensen gives $\langle L\rangle\ge1-\sqrt{1-19/54}>0.1949$. This is a lower bound, with no claim of sharpness for the mean of $L$.

## Finite costs and imperfect readings

In fact exact pairs have probability zero for **any absolutely continuous delay law** on a translated orbit with spectrum bounded below and all four ports known to light at least once. Apply [Hegerfeldt's theorem](betweenticks-protocol.md) to each of the four positive effects. A nonzero response is positive almost everywhere. A finite union of the exceptional sets is null. This statement needs no cap, budget minimum or discreteness of spectrum. It has no implication about isolated delays, an atomic clock or discretized readings.

For a finite-resolution result retain the cap. Write $B$ for the mean cycles per step above a lower edge. Suppose $0\le\ell<1/2$ and $L\le\ell$ at all six calibration times with distinct labels. Each such point belongs to exactly one closed good set, defined by a prescribed pair having outside sum at most $\ell$. Different good sets require overlap at most $2\sqrt{\ell(1-\ell)}$ by the [two-effect estimate](sixdelays-proof.md). Meanwhile the [Margolus–Levitin estimate, Eq. 8](https://arxiv.org/pdf/quant-ph/9710043#page=4) for two times distance $d$ apart gives, after removing the carrier,
$$
 1-4Bd\le\Re c-(2/\pi)\Im c\le\sqrt{1+4/\pi^2}\,|c|,\qquad c=\int e^{-2\pi i dx}d\mu(x).
$$
Thus different good labels are separated by at least
$$
 d_*=\frac{[1-2\sqrt{1+4/\pi^2}\sqrt{\ell(1-\ell)}]_+}{4B}.
$$
A zero budget cannot realize the hypotheses. In each of the five unit intervals take the first time in any good set different from the starting one. Then take the last time in the starting set before it. These extrema exist by compactness and continuity. The open interval between is entirely bad, of length at least $d_*$. Therefore for uniform delay on $[0,5]$ the probability of $L>\ell$ is at least $d_*$. For $\ell=0.05$, $B\le0.43$ this exceeds 0.28097. This statement uses the actual measured endpoint labels. No approximation of a near-minimal spectrum by the six lines is asserted.

The same estimate at the midpoint provides a weaker but localized check. If the outside sum at the two endpoints is at most $\epsilon$, at least one endpoint would disagree with any candidate bright pair. Splitting the overlap at a differing port gives $|c|\le\sqrt\epsilon+\sqrt L$ using that endpoint's high and the candidate's low. Within $a$ of the midpoint, $d\le1/2+a$, so
$$
 L\ge\left[\frac{1-4B(1/2+a)}{\sqrt{1+4/\pi^2}}-\sqrt\epsilon\right]_+^2 .
$$
This is a separate conservative check, useful without uniform sampling.

## Removing a premise

Allow a two-sided frequency spectrum with no lower bound. Use a pulse of duration 0.1 step with sine envelope and split each time bin centered at an integer equally into the two assigned ports, cycling with period six. Keep temporal submodes orthogonal. For offsets up to 0.45 from bin center the result is exactly binary. The cap is intact but the compact pulse has spectral tails of both signs. This is not a positive-frequency optical state. An actual optical carrier does not remove the negative tail of a strictly compact envelope.
