# 88P · Exact rates and the hidden winner

[Index](README.md) · [Prior work and test design](honestcounts-protocol.md) · [Program](honestcounts.py) · [Data](honestcounts-data.csv) · [Linear checks](honestcounts-trials.csv) · [Broken controls](honestcounts-broken.csv) · [Replay](README.md#replay)

**Give the detector a single source qubit. Even telling it the exact random share cannot help it follow the proposed winner if its count rate must be right for every preparation.** At 70/30 the first answer occurs 70% of the time. The hidden rule also chooses the first side 70% of the time. Yet the two disagree on **42%** of trials. This uses ordinary quantum measurements conditional on the independent share. It does not exclude a theory that changes that premise.

Now supply more independent preparations of the same source. Their measured fraction fluctuates around the true gain. Comparing that fraction with the random share keeps exactly the right average and tracks the winner increasingly well. If the share is also supplied as waves, the best comparison has a particular tie rule.

| Copies of the source | Disagreement with the exact share available | Disagreement with the same number of share copies |
|---:|---:|---:|
| 1 | 42.00% | 42.00% |
| 2 | 29.40% | 33.18% |
| 8 | 13.34% | 17.88% |
| 64 | 4.58% | 6.45% |
| 1,024 | 1.14% | 1.62% |

![The exact count rate leaves a range of conditional behaviors as more source copies become available](honestcounts.png)

## Inputs and claim

Prepare $n$ copies of $\sqrt{1-p}|0\rangle+e^{i\phi}\sqrt p|1\rangle$ with $p$ unknown. Draw $x$ independently uniformly on $[0,1]$ each block. The receiver gets either $x$ or $n$ independent copies conditional on $x$ of the analogous state with parameters $x,\chi$. No additional encoding of the gain is available. Both phases are arbitrary and common within their respective blocks. Require one binary output and $\Pr(Y=1)=p$ after averaging over the share, for every $p,\phi,\chi$. Minimize disagreement with $W=1\{x<p\}$ at each fixed gain in the worst case over phases. A single measurement below attains each respective minimum at every gain simultaneously.

### Why one copy is special

Even with exact $x$, any quantum receiver induces a first-answer effect $0\le E_x\le I$ on the source. Endpoints $p=0,1$ require the average diagonal entries to be 0 and 1 respectively. Both entries then have those values almost everywhere separately. Positivity forces zero off-diagonal entry. Hence $E_x=|1\rangle\langle1|$ almost everywhere. Endpoint values follow by continuity even if the calibration is imposed only on the open interval. This is the familiar [extremality of a sharp measurement](honestcounts-protocol.md).

So $\Pr(Y=1\mid x)=p$ almost everywhere. Averaging the two kinds of mismatch gives $2p(1-p)$. Giving the receiver a quantum encoding of $x$ can be included in the same conditional effect. An observer who supplies a classical label for **both** numbers can trivially implement $W$ instead. The distinction is physical access to the source.

### Exact share, more copies

For the lower bound average the receiver over independent rotations of the two phases. This preserves calibration and cannot increase worst-case disagreement. The [sector reduction](phasecopies.md) allows the use of just the marked count $K\sim\mathrm{Bin}(n,p)$. Let $r_k(x)$ be the first probability given count $k$. With $B_{nk}(p)=\Pr(K=k)$, calibration requires
$$
 \sum_{k=0}^n B_{nk}(p)\int_0^1 r_k(x)\,dx=p=\sum_{k=0}^n B_{nk}(p)k/n.
$$
The basis functions are independent by dividing by $(1-p)^n$ and using powers of $p/(1-p)$. Consequently each integral must be $k/n$. Matching the winner amounts to maximizing the integral over $[0,p]$ for every $p$. Its upper bound $\min(p,k/n)$ is attained by $r_k(x)=1\{x<k/n\}$. The minimum risk is
$$
 R_{\rm known}(p)=\mathbb E|K/n-p|.
$$
The phase-independent measurement attains this bound before phase averaging as well. At fixed interior $p$ the leading term is $\sqrt{2p(1-p)/(\pi n)}$ by the binomial central limit theorem and uniform integrability from bounded standardized second moments.

### Both inputs as waves

The share count $J$ given $x$ has law $\mathrm{Bin}(n,x)$. Its marginal is uniform on $0,\ldots,n$ by the beta integral. The posterior distribution of $x$ given $J=j$ is $\mathrm{Beta}(j+1,n-j+1)$. Its probability of falling below $p$ decreases with $j$ since it is the law of the $(j+1)$-st smallest of $n+1$ uniform numbers. For each source count $k$ the decision probabilities must sum over $j$ to $(n+1)k/n$. Allocate this mass in order of decreasing posterior probability. Moving any available mass from a larger to a smaller count cannot hurt at any gain. This gives
$$
 \Pr(Y=1\mid K=k,J=j)=
 \begin{cases}1&j<k,\\ k/n&j=k,\\0&j>k.\end{cases}
$$
Always breaking ties fairly would give $(np+1/2)/(n+1)$, equal to $p$ only at balance. A three-copy majority ignoring the share gives .784 at .7.

**A shorter implementation.** Drop one share copy uniformly at random. The remaining count is below $k$ exactly with the probabilities just displayed. Equivalently, use only $n-1$ share copies from the outset. At fixed $k$ this decision has the same conditional probability as comparing $x$ with a random threshold $T_k$, the $k$-th smallest of $n-1$ independent uniform numbers, with $T_0=0,T_n=1$. The risk is $\mathbb E|T_K-p|$. The two risk formulas are the [ordinary and genuine Bernstein–Durrmeyer operators](honestcounts-protocol.md) applied to the absolute deviation function at $p$.

For a convenient exact evaluation let $B,B'$ be independent $\mathrm{Bin}(n-1,p)$ and $v=p(1-p)$. Then
$$
 R_{\rm copies}(p)=2v\,[\Pr(B'=B)+\Pr(B'=B+1)].
$$
Indeed $\mathbb E T_K=p$, so double the mean positive excess. For $1\le k\le n$, integrating the order statistic density gives
$$
 \mathbb E(T_k-p)_+=\frac{k}{n}\Pr(\mathrm{Bin}(n,p)\le k)-p\Pr(B'< k)
$$
with the first binomial independent of $K$. It also holds at $k=0$. On averaging, the factor $k/n$ replaces $K$ by $1+B$ with overall factor $p$. Write the independent binomial as $B'$ plus one Bernoulli trial and in the second probability use $K=B$ plus one Bernoulli trial. The $p$-weighted terms cancel, leaving the two displayed masses multiplied by $v$.

Fourier inversion expresses the sum of masses as the integral over $[-\pi,\pi]$ of $(1+\cos t)(1-4v\sin^2(t/2))^{n-1}/(2\pi)$. For fixed $v>0$, rescaling by $\sqrt{n-1}$ gives a Gaussian integral by dominated convergence using $\sin(|t|/2)\ge |t|/\pi$. The leading risk is $2\sqrt{v/(\pi n)}$. Both risks vanish at the pure endpoints. The interior asymptotics are not uniform down to an empty port.

## Independent checks

Run **python3 -B LocalExchange/honestcounts.py**. A separate [linear optimization](honestcounts-trials.csv) used $n+1$ interior calibration settings, exact interval cells for the numerical share or separate Gauss integrations on either side of the true winner for the encoded share. Neither .7 nor .01 was used in those calibration grids. Unscaled equality rows gave an indeterminate solver status for six copies at .01. Scaling them by 4,096 and setting the scaled absolute primal tolerance to $10^{-8}$ resolved it. Against independent formulas the worst risk and rate discrepancies were below $3\times10^{-12}$ through eight copies. The [beta integral](honestcounts-data.csv) checks the mass identity through 4,096. [Broken ties and majority](honestcounts-broken.csv) remain controls. No simulated grid point counts as a laboratory trial.

## What a referee can measure

In a locally programmed comparison the referee privately records $p=.7$ and each independent uniform share. Give one receiver one source copy and the other two source copies and one share copy. Score disagreement with the recorded comparison. Ideal rates are .42 and .3318. Both first-answer fractions are .7. For 3,000 independent blocks per arm, reject equality for a one-copy excess above .03161 plus a certified differential allowance, one-sided .05. This tests two specified implementations. A calibration scan and injected phase rotations should be independent of these blocks. Check for leakage of preparation labels, correlations across copies and selective losses. Require an answer on every block, log all missing or multiple detections, and preassign a fallback on failures. An independent fraction $r$ of random replacements changes the predicted risk to $(1-r)R+r/2$. State-dependent failures need separate bounds.

A laboratory can record a programmed share. The original hypothetical hidden share in a natural detector remains unobserved. The theorem assumes standard quantum measurements and does not derive their occurrence or a fixed amount of action. The one-copy obstruction also relies on **exact** calibration. How strong is it under finite errors?
