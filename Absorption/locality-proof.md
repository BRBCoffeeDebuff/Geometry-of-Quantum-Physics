# 30N · The exact efficiency range for a response to local field alone

[Reader version](locality.md) · [Literature and frozen design](locality-protocol.md) · [Number benchmark](triple-proof.md)

## A narrower hypothesis than general locality

A fixed-energy field is split into m stations with local fractions $p_i\ge0$, $\sum p_i=1$. A station i returns a bit $X_i(p_i,\lambda)$, where $\lambda$ contains any common and private random variables with a law **independent of the chosen split**. Response laws need not be identical, monotone or continuous. Local phases, pulse profiles and delays may be included provided the input at fixed fraction at each particular site is the same function of $\lambda$ in all relevant settings. There is no message carrying another station's fraction, the chosen route or a joint decision. No physical transfer of a fixed energy is asserted by a binary response.

The target for every split is

$$
\Pr(i\text{ alone})=\eta_i p_i,\quad
\Pr(\text{none})=1-\sum_i\eta_i p_i,\quad
\Pr(\text{multiple})=0,\qquad 0\le\eta_i\le1 .
$$

This is ordinary single-excitation counting with independently calibrated, in-window efficiencies and zero dark probability. It is also the result of first sampling a route with weights p and then testing the corresponding efficiency. The global minimum race can supply the route with its known input law. Both of those alternatives use information excluded from the local field hypothesis.

[Note 20](../TemporalPaths/weights.md) assumes that a local *probability* is invariant under changes elsewhere. Here a particular local *answer at fixed random inputs* is invariant. The two conditions are different even if all observed local distributions agree. The experiment changes the preparation seen by the set of stations. This is not a Bell test and it cannot exclude an arbitrary causal classical source.

## Necessary and sufficient condition

For $m\ge2$ such a response law exists exactly when

$$
\boxed{\sum_i\eta_i\le2}.
$$

**Necessity.** For every pair of stations illuminate just those two with fractions $1/2,1/2$. Put $Y_i=X_i(1/2,\lambda)$. The marginal $\mathbb E Y_i$ is $\eta_i/2$. Every pair has $\Pr(Y_i=Y_j=1)=0$. There are finitely many pairs, so at most one of all m bits is one almost surely. Summing the expectations proves the bound. Only the half-pulse input must be common for this direction. Full pulses separately give $\eta_i\le1$.

**Sufficiency.** Choose a random list of at most two distinct enabled stations with inclusion probabilities $\eta_i$, independently of p. To see that this is possible, lay adjacent half-open intervals of lengths $\eta_i$ along $[0,2)$, leaving any unused space at the end. Mark $r$ and $r+1$ with r uniform on $[0,1)$. The two marks cannot select the same interval since its length is at most one. The probability a mark lands in the interval for i is precisely its length after summing the two disjoint possibilities.

Draw an independent uniform U. The station at the first mark fires when $p_i>U$, and that at the second when $p_j>1-U$. Unmarked stations do nothing. No two can fire since $p_i+p_j\le1$. Each enabled station fires with probability its own fraction. This is one distribution of predetermined local thresholds for **all** splits. It uses only the assigned threshold and local field at response time. Equality events have zero measure for each fixed p. The construction covers a single marked site and empty lists. With two perfect detectors it reduces to one complementary pair.

So the maximum common efficiency is $2/m$. This concerns the full target law and a fixed normalized pulse energy. It does not postulate independent detectors or derive the random seed from wave geometry.

## When doubles are possible

Let the selected pair be uniform among $\binom m2$ pairs, $m\ge3$. First score just the selected bits, +1 for a disagreement, $-(m-3)$ for two ones, zero for two zeros. With $t=\sum_iY_i$, exactly $t(m-t)$ pairs disagree and $\binom t2$ have two ones. The conditional mean is

$$
\frac{t(m-t)-(m-3)t(t-1)/2}{\binom m2}
=\frac{2}{m}\left(t-\binom t2\right)\le\frac2m .
$$

The last inequality is the elementary pair-corrected union bound on binary events. Equality holds at t = 1 or 2. For three stations this is the [known triangle inequality for anticorrelation](locality-protocol.md). Without penalizing doubles the largest disagreement probability is $\lfloor m^2/4\rfloor/\binom m2$, a different criterion. For four lamps that would be $2/3$, instead of $1/2$ with the penalty. Assigning a further penalty to nonselected clicks cannot increase the bound.

Our four-station statistic Y is +1 for a sole flag in the illuminated pair, zero for complete silence, −1 for any other four-bit string. The local mean is at most .5 even with arbitrary ordinary background responses, provided their randomness and active input obey the same setting restriction. Every launch is counted. A missed response cannot be removed and a double counted only by its earlier member.

## Conventional predictions and where the hypothesis fails

Give the same apparatus a pulse through a balanced two-output splitter routed to a randomly selected pair. The number probabilities are $P_0=.03,P_1=.96,P_2=.01$. All excitations enter the same input, the other input is vacuum. Let $G(z)=\sum P_nz^n$, $\eta=.75$ and $d=.0001$ at each recovered station per gate. In the ideal linear model the chance of no flags is $(1-d)^4G(1-\eta)$. The probability of exactly one flag in the selected pair with the others silent is

$$
P_+=2\{(1-d)^3G(1-\eta/2)-(1-d)^4G(1-\eta)\}.
$$

The term in braces is the probability of three specified silent sites less complete silence. Thus $P_+=.72639866$, $P_0^{\rm flag}=.27051677$, $P_- = .00308457$ and the mean is .72331409. Multinomial particle routing followed by local detection gives precisely the same numbers on these probes. A global sampler with the same distribution is another comparator. In contrast, independent continuous-wave half thresholds can give .5 sole active, .25 neither and .25 both, scoring .25. Keeping only sole active reports makes this failed model look perfect.

**A timing counterexample.** Allow a station's local field to include a tiny setting-dependent delay. Label the six pairs $j=0,\ldots,5$, supply a common uniform integer $K=0,\ldots,5$ before the choice, and delay both illuminated pulses by $\epsilon[(j+K)\bmod 6]$. For every illuminated site the marginal delay histogram is the same for every partner. A receiver that resolves the shift and knows K can recover j. With a second common uniform it can sample the ideal joint detection record of that pair without dark counts, then use only its own bit. Independent dark bits added at all four sites complete the distribution. The code exhibits both unit and $10^{-7}$ delay steps in arbitrary units, with exact decoding and all arrivals in the gate. This changes the *conditional* waveform, however small the step. The model now violates the input assumption and never needs communication between stations.

The counterexample shows why matching marginal histograms or bounding only a mean delay cannot justify the model. For a quantitative relaxation, if one can couple the true active pair's answers to fixed half-pulse responses with probability of any discrepancy at most $\delta$ averaged over the random pairs, their mean scores can differ by at most $2\delta$. This bound on the joint coupling is an extra premise. A bound on conditional input differences in total variation given the seed suffices. A small Euclidean waveform error without a response regularity bound does not.

## Tests and held-out cases

[Solver](locality.py) enumerates the $2^m$ possible answers to each site's fixed half pulse, with unrestricted correlations. A linear program maximizes a common scale for flat and unequal efficiency profiles, enforcing every pair's zero double rate. An initial check using just half pulses gave scales 1.6 and 1.06667 on the unequal two- and three-site cases. It would permit a full-pulse response above one. [The table](locality-data.csv) retains this failed relaxation alongside the result with the missing full-pulse constraints. With those constraints all 14 optima agree with the proof within $10^{-6}$, including m = 5 and 9. Scoring all half-pulse assignments separately attains the universal bound.

[Exact areas and trials](locality-splits.csv) test the construction on every active pair profile type, uniform and unequal efficiencies, equal and asymmetric splits and seeded interior points. Partition the two uniform seeds at enable and firing boundaries, then sum rectangle areas. Across 56 configurations and 408 port, miss and multiple frequencies the analytic discrepancy is below $10^{-9}$. A separate simulation with 100,000 draws per configuration and seed 3001401 has largest deviation .004054 or less. The simultaneous 99% Hoeffding allowance is .007520. Shared samples across ports are permitted by the union bound. These data are simulated.

The [six pair records](locality-records.csv) enumerate every bit string by binomial optical splitting, detection and independent dark flags. Masked delays reproduce the conventional numbers. Losing 45% of the nominal live acceptance through mistimed gates reduces the mean to about .40061. This would make the proposed test uninformative. The test needs a common herald gate, recovered counters, measured split balance and fixed clock synchronization. For example, use a 10 ns gate with a 1 microsecond period only if recovery completes in the intervening 990 ns. The .75 includes propagation loss and gate acceptance. Characterize number contamination separately, use vacuum launches and delayed probes for dark and live responses, and audit each site's conditional timestamp and miss distribution across its three partners. Any dependence calls for diagnosis, without conditioning it away.

With an independently supported adverse score allowance .02 use $p=.52$ and $q=.723314089857-.02$ for the two means. For $N=2048$ independent launches reject at $k=1240$ or more signed points. Hoeffding gives size at most $\exp(-(k-Np)^2/(2N))<.000565$ and miss probability at most $\exp(-(Nq-k+1)^2/(2N))<.000051$. [Design table](locality-cost.csv) includes illustrative endpoint samples, seed 3001402. The bounds are conditional. Without control over the information reaching each active site, this comparison cannot support the stated rejection of a field model with imperfect isolation.
