# 60S · Testing a source that sometimes disagrees

[Index](README.md) · [Prior work and test design](mismatch-protocol.md) · [Program](mismatch.py) · [Data](mismatch-data.csv) · [Checks](mismatch-tests.csv) · [Replay](README.md#replay)

One instrument can make a local wave interfere with itself even when the other laboratory receives a fixed state. The cure here is to turn two independent phase dials. Keep only the part of the average that follows both dials together. Count every trial. A second, randomly interleaved measurement checks how often the input labels disagree.

![One dial wrongly infers entanglement on a product. Two dials give a conservative bound with mismatched labels.](mismatch.png)

For example, mix a matched one-photon-per-side Bell state with probability 0.1 of equally likely crossed labels. The actual negativity is 0.40. The basic two-dial estimate guarantees at least 0.30. A refined version using which labels disagreed gives 0.40.

## Claim

Allow any quantum state of two modes per laboratory. Let $\epsilon$ be the probability that the two number vectors measured before the mixers are unequal. Use the same state for this comparison and for balanced local mixers with scalar counter losses as in [60R](weights.md). Any setting-independent shared preparation loss may be absorbed into the state. No matching assumption. With $g$ the product of the probabilities of no dark event, define

$$
F_k=\mathbb E_{\alpha,\beta}\left[
  p_{00}(\alpha,\beta)e^{-ik(\alpha+\beta)}\right]
$$

for **independent uniform** angles and joint silence $p_{00}$. With the [weights](weights.md) of 60R and any single fixed $k>0$,

$$
\boxed{\mathcal N\ge \max\left(0,\frac{|F_k|}{g w_k}-\frac{3\epsilon}{2}\right).}
$$

For a conservative estimate take $g=1$. The lower bound also holds using joint clicks since the local marginals drop out. Local phase averaging over each total cannot raise negativity by convexity and local unitary invariance. We can therefore work sector by sector with potentially unequal totals. No conclusion about the reverse direction follows from a zero lower bound.

## Why the correction is linear

Index a basis state by $v=(n,i;l,j)$ for local counts $(i,n-i)$ and $(j,l-j)$. Denote by $v^+$ the shift adding $k$ to both $i$ and $j$, with the totals fixed. A Fourier coefficient selects exactly entries between $v$ and $v^+$ or their conjugates. Each optical weight has modulus at most $g w_k$ by 60R. **Both endpoints agree or both disagree.** There is no cross term between these two sets.

Write $p_v=\rho_{vv}$. For mismatches the sum of selected moduli is bounded by

$$
D_k=\sum_{\text{mismatched }v,\ v^+\text{ valid}}\sqrt{p_v p_{v^+}}\le\epsilon .
$$

Use positivity and Cauchy–Schwarz with an injective shift. For a matched entry $h=\langle a,a|\rho|b,b\rangle$, the partial transpose has this off-diagonal in the subspace spanned by $|a,b\rangle,|b,a\rangle$. Its expectation on an equal superposition with a suitable phase is $(p_{ab}+p_{ba})/2-|h|$. For distinct ordered shifts these test vectors are orthonormal. The sum of their negated expectations is bounded by the full negative trace. Thus the matched sum is at most $\mathcal N+E_k/2$ where $E_k$ is the total probability of those crossed labels, at most $\epsilon$.

Combine the bounds. The refined penalty is $D_k+E_k/2$. For the plotted noisy pair there is no valid shift of a mismatched label and $E_1=\epsilon$. The coarser bound uses only the single mismatch probability. The argument extends by finite partial sums, and the bound is vacuous at infinite negativity. We have not optimized the universal penalty.

## Three failed shortcuts

- A local superposition with amplitudes $\sqrt{1-t},\sqrt t$ on A times the first label on B gives mismatch $t$. A **one-dial** first harmonic divided by $w_1$ equals $\sqrt{t(1-t)}$. Subtracting $1.5t$ still gives a false positive for small $t$. The double harmonic vanishes.
- Projecting the product $|+\rangle|+\rangle$ onto matching labels and renormalizing creates a Bell state. Discarding mismatches would have manufactured the effect.
- A grid of $2k$ points per dial folds the opposite sign onto the measured harmonic. For the real extremizers in 60R it doubles the inferred value. In the unrestricted model a grid can also mix distinct shifts. Use continuous random settings or a separately justified bound on alias error.

[Checks](mismatch-tests.csv) compute joint probabilities on a 19-by-19 grid, sufficient for the simulated totals at most 6, and diagonalize the entire partial transpose. Product, mixed, nearly matched and asymmetric sectors pass at $10^{-9}$ including order two and efficiencies 0.67 and 0.93. Seed 1983. The rows labelled aliased intentionally fail the naive continuous rule.

## Possible laboratory comparison

Use one photon per side and the above 10% crossed contamination as the target. Interleave 100,000 independent random double-angle trials and 100,000 original-basis comparisons by random allocation. Estimate $4\operatorname{Re}F_1$ by averaging four times joint clicks times $\cos(\alpha+\beta)$. Subtract 1.5 times the mismatch rate. With perfect efficiency the expectation is 0.30. With independent 0.8 efficiencies on both analyzed ports and no dark counts it is $0.45(0.8)^2-0.15=0.138$, if the separate comparison measures the pre-analyzer state accurately.

Budget total upward bias below 0.02. Verify phase and mode response with probes, number-classification errors by independent calibration and tail checks, and bound missed gates in the adverse direction. A mismatch comparison needs trusted number resolution or a justified upper bound including missed mismatches. Reject a separable source above 0.075. The two independent score ranges have lengths 8 and 1.5, so the one-sided Hoeffding bound conditional on calibration is $\exp[-2(0.055)^2\,100000/(64+2.25)]<0.00011$. A failed calibration invalidates the inference.

This removes exact matching by adding a measurement. It buys robustness at an appreciable cost. All predictions follow from ordinary optical probabilities.
