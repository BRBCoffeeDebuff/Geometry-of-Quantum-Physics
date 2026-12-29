# 36C · Checks, failures and one laboratory comparison

[Physical question](probe.md) · [Proof](probe-proof.md) · [Protocol](probe-protocol.md) · [Replay](README.md#replay)

## Test at a specified level

Choose a sent-arm mean budget of .5. For a one-mode source of exponent .4 use [the optimized probabilities](probe-limits.csv). Compare to a geometric distribution $(2/3)3^{-n}$ of the same mean. Move all probability at levels above 32 to zero occupation for both sources. These truncated examples obey the same upper budget, with **actual** means .36541 and approximately .5. The infinite designs both have mean .5. The move does not alter either level-eight probability. It does destroy the unrestricted guarantee.

Use a number-resolving receiver producing a flag for exactly eight units, and compare with a receiver that never raises it. Keep the raw counts as well as the flag. For this particular comparison a random source of number preparations suffices. The predictions are .00161904 for the power law and .00010161 for the geometric law. At level one the ordering is reversed, .06955 against .22222. Neither source dominates on every question. No quantum advantage is claimed for distinguishing a known pair of threshold rules.

For the primary power-law experiment keep every launch. Use the midpoint between zero and the predicted flag probability $p$. Reject the blank device above the midpoint, otherwise reject the specified active law as a binary decision. At adverse absolute error $\epsilon=.00001$ under either model use
$$
 L=\left\lceil\frac{\log(100)}
 {\min\{D(p/2\Vert\epsilon),D(p/2\Vert p-\epsilon)\}}\right\rceil,\quad
 D(x\Vert y)=x\log(x/y)+(1-x)\log((1-x)/(1-y)).
$$
These are one-sided binomial Chernoff bounds on independent identically distributed shots. [Exact binomial checks](probe-test.csv) give **18,894 launches** with 16 or more flags rejecting the blank comparison. The illustrative thermal design needs 424,282 by the same sufficient rule. Both error probabilities are below .01 per comparison. Only the power-law case is primary. If $p\le2\epsilon$ the nuisance intervals overlap and this design is inconclusive even with unlimited data.

The bias budget requires unusually precise independent calibration of incident occupations, leakage from neighboring levels, efficiency, background, saturation, coincidence windows and recovery. Include missing launches, failed heralds and accidental flags in the declared population. Replace rates by intervals from a separate detector response and source calibration before claiming experimental power. For example at 90% efficiency even eight isolated photons give exactly eight counts only about 43% of the time before dark responses. Any rejection addresses those calibrated device models. A flag experiment lower-bounds the distinguishability of two known devices. It does not upper-bound the full trace distance on arbitrary outputs.

## Numerical challenge

[Code](probe.py) uses the following independent checks.

* For each finite occupation cutoff optimize individual energy-shell masses under unit sum and mean budget. The program maximizes the least value of $(1+n)^{1/\theta}$ times the per-direction probability. Symmetry within shells is sufficient for this adversarial linear program. It uses the flag inequalities only. It cannot by itself prove the upper bound over all devices. [80 blocks](probe-data.csv), including held-out exponent .31, agree with the truncated formula within $10^{-8}$. [Endpoint growth](probe-endpoint.csv) illustrates the diverging mean needed to retain a positive common floor at exponent .5. The slope at large cutoff is logarithmic in one mode.
* [Direct matrices](probe-random.csv) use seed 36291 and partial traces of random isometries against entangled signal inputs. **The initial 144 generic pairs all gave a vacuous upper bound above one.** We kept them and added 48 exploratory comparisons of nearby isometries in dimension six, identified by trial numbers 24–47. All 48 yield upper bounds below one and pass the moment inequality. None establishes optimality. The saturating examples are the flag devices.
* [Phase reversal and erasure](probe-flags.csv) use a sign on just one level. The pure probe's distance is $2\sqrt{p_n(1-p_n)}$ by direct trace norm. A dephased mixture with the identical occupation distribution gives zero at every level. Level eight has pure distance .0804093. An alternative with a hard cutoff has exactly zero sensitivity to a higher level. These controls explain why coherence and unlimited possible brightness enter the mathematical guarantee.

No sampling error applies to the exact channel matrices. The finite linear programs test cutoff dependence. Simulated isometries are numerical counterexample searches, not experimental launches.
