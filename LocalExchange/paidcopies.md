# 65R · The source that paid for the bits can remember them

[Index](README.md) · [Prior work and test design](paidcopies-protocol.md) · [Program](paidcopies.py) · [Data](paidcopies-data.csv) · [Mixtures](paidcopies-check.csv) · [Trials](paidcopies-trials.csv) · [Replay](README.md#replay)

Raise a physical memory bit and an energy supply drops by one level. Now send the supply away. To undo the writing we may still use the path, one bit and a second small system prepared alongside the original supply.

Measure either energy histogram before the experiment. Each has two equally probable levels. Yet the best restored interference can be **.70, .62787 or .60**, depending on how the two systems were prepared together. This is a comparison about a phase relation between systems. They need no individually visible running clock.

![The same fixed correction responds differently to three preparations. More levels in an unaccounted supply can imitate the effect.](paidcopies.png)

One control surprised us. Giving the controller the original supply back can do **better** than giving it a single uncharged memory in [65Q](hiddenphase.md). Inspecting what is left can reveal something about the bit that went missing.

## Closed energy accounting

Keep the two paths degenerate and the two record distributions of [65Q](hiddenphase.md). Write $x,y\in\{0,1\}$ for the two bits, initially zero. Each raised bit costs $\epsilon>0$. The supply $W$ occupies consecutive levels $l=2,\ldots,d+1$ with empty levels 0 and 1 available below. Reference $R$ has levels $r=0,1$. All level numbers multiply $\epsilon$ for energy. Initialize $W,R$ in a joint state $\rho$ independent of the input. The controlled isometry on the occupied subspace is
$$
 |s,l,r,00\rangle\mapsto
 \sum_{x,y} m_s(x,y)|s,l-x-y,r,xy\rangle .
$$
The marker amplitudes are the two matrices of 65Q with common phase $\phi$ on 11, read here with $x$ first. Each term has exactly the incoming energy and different input columns remain orthogonal. This specifies a possible unitary extension within each energy, not a microscopic interaction law. The mean energy paid is $\epsilon$ for uniform input signs. Individual payments are zero, one or two units. All direct path maps for measured strings are unchanged since the supply shifts for a fixed string agree on both paths.

Retain the path, $x$ and $R$. Discard $W$ and $y$ forever. Use energy-preserving recovery with no extra phase reference. Report the four-phase contrast as in 65Q. The controller may act differently within each total-energy sector. Extra stationary ancillas cannot restore cross terms between sectors when the score is read on the degenerate paths. Equivalently, average the accessible input over common time translations before scoring. This leaves the same invariant score for any allowed recovery.

## A single joint coherence

Write $q_r=\Pr(R=r)$ and define
$$
 g=\sum_{l=2}^{d}\langle l+1,0|\rho|l,1\rangle .
$$
Each matrix element joins alternatives with exactly the same **total** energy. By positivity $|g|\le\sqrt{q_0 q_1}\le1/2$. Keeping one bit and the reference gives the exact optimum
$$
 \boxed{ C_R=.30+\sqrt{.09+.28\,|g|^2\cos^2(\phi/2)} .} \tag{1}
$$

**Derivation.** Purify the preparation, keeping the purifying register inaccessible. In the overlap of the two marker amplitude matrices retain blocks of equal accessible energy $x+r$. [Partial erasure](hiddenphase.md) maximizes the score by summing their trace norms. Indeed energy averaging labels orthogonal sectors, so even an unrestricted recovery after averaging is bounded separately in each block. The maximizing polar unitaries inside each block conserve energy and can be used together.

The extreme sectors $(x,r)=(0,0),(1,1)$ give scalars $.30q_0,.30q_1$. In the middle order $(0,1),(1,0)$ the matrix is
$$
 \begin{pmatrix}
 .30q_1 & uv(1+e^{i\phi})g\\
 wv(1+e^{-i\phi})\bar g & .30q_0
 \end{pmatrix},
 \qquad (u^2,v^2,w^2)=(.625,.175,.025).
$$
For instance, matching the same remaining supply and same $y$ requires that a raised accessible bit came from a supply one level higher. This gives $g$. Its coefficient is the sum over the two possible $y$. The determinant is nonnegative since $4uwv^2=.0875<.09$ and $|g|^2\le q_0q_1$. The two by two trace norm used in 65Q gives (1).

## A conditional entanglement test

For a product state, $|g|$ is the magnitude of an adjacent supply coherence sum times that of one off-diagonal reference element. The latter is at most $1/2$. The former is at most $\cos(\pi/(d+1))$. Indeed it is bounded by $\sum_l\sqrt{p_l p_{l+1}}$ in terms of the supply populations, a Rayleigh quotient of the path matrix with half-unit off-diagonals. The positive sine eigenvector attains the bound. Convexity of $|g|$ extends it to **every separable mixture**, even with shared classical phase information. Thus at $\phi=0$,
$$
 C_{\rm sep}\le .30+\sqrt{.09+.07\cos^2(\pi/(d+1))}.
$$
This is sharp. A positive sine state and balanced reference attain it, even after averaging over a common time origin. The input product before averaging has local phase. The average removes that phase but preserves $g$.

At $d=2$ the separable ceiling is .62787193. The positive superposition of $(2,1)$ and $(3,0)$ reaches .70. Dephasing just that superposition in the product energy basis gives .60. These last two examples have identical **joint** energy histograms. The common-origin mixture has the same separate energy histograms but a different joint histogram. At the half-turn (1) is .60 for all of them. This sensitivity is conditional on an independently calibrated writer and restricted access. In particular a wider separable supply can approach .70.

## Failed prediction when the supply comes back

We first tested whether replacing the separate reference by the spent supply exactly restores the free one-bit formula of 65Q. The full simulation failed that assertion at nonzero writing phase. It predicted .70 at a half turn and two equally populated supply levels, against .60 from that guess.

Discard $R$ and keep $W$ instead. The controlled energy $L=(l-x-y)+x=l-y$ now **depends on the lost bit**. Let $p_l$ denote the original supply probabilities, zero outside their support. For each $L$ put $a=p_L,b=p_{L+1}$. The two by two cross matrix has diagonal entries $uw a+v^2 b,v^2a+uw b$, and off-diagonals $uv(a+e^{i\phi}b),wv(a+e^{-i\phi}b)$. Only the same $l$ contributes after tracing $y$ and resolving $L$. The determinant is $ab|uw e^{i\phi}-v^2|^2$. Summing block trace norms gives the corrected prediction
$$
 C_W=\sum_L\sqrt{.09(a+b)^2+.07|a+e^{i\phi}b|^2}.
$$
At zero phase this is .80 for every distribution. At a half turn a supply starting on **one known level** still gives .80 because $L$ identifies $y$ exactly. With two equally likely adjacent levels, the ambiguous middle contributes .30 and the two edges .40 together. The correction matches the actual circuit. Control of both bits **and** the supply allows literal inverse writing with unit return regardless of $\rho$.

## Reproduction and proposed test

Run **python3 -B paidcopies.py**, seed 65018. The program propagates the purified states, checks energy on every branch, reconstructs the old path maps and verifies polar recovery by applying the conserving unitaries to the amplitudes. It compares with a two-angle search through four supply levels, checks the corrected access formula there, extends (1) to 32 levels numerically and includes [150 random mixtures](paidcopies-check.csv). Checks pass to $10^{-8}$. These are one-excitation quantum predictions. A classical network on the enlarged joint modes has the same normalized intensities, without supplying a separable-state restriction or a single selected outcome.

Fix the zero-phase polar recovery designed for the positive entangled input, without fitting to the trials. The predicted contrasts for that input, the best-aligned product and the dephased pair are .70, .6125 and .525. The last two are below their individual optimized values because the same recovery is used throughout. Randomize the four phases on 100,000 independent launches. Keep every trigger and score invalid outputs zero. Verify charges, supply width, phase isolation, actual removal of the supply, input preparation, switching, timing, reset and recovery independently. Bound total adverse bias by .006. Reject the specified two-level separable model above $.62787193+.035$. The sampling bound is $e^{-42.05}$ plus calibration risk. The entangled preparation misses rejection with probability below $e^{-48.4}$ under those allowances.

The [draws](paidcopies-trials.csv) gave .70248 for the paired input, .61174 for the common-origin mixture and .52354 after dephasing. A 16-level separable source also passed the rejection threshold at .69820, breaking the width assumption. This makes the source inspection essential. The experiment prices a relative phase and an assumed bit charge. Neither the scale $\epsilon$ nor a universal action follows.
