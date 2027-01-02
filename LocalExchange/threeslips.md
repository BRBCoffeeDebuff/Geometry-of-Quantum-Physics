# 92Q · A triple score with an exact margin

[Index](README.md) · [Prior work and test design](threeslips-protocol.md) · [Program](threeslips.py) · [Data](threeslips-data.csv) · [Lists](threeslips-lists.csv) · [Sources](threeslips-sources.csv) · [Controls](threeslips-controls.csv) · [Power](threeslips-power.csv) · [Replay](README.md#replay)

**Choose three stations out of six. Record how many of those three flash.** Give three points for exactly two flashes, subtract one for a single flash, and subtract eighteen for three. No flash scores zero. A list of prearranged answers, even coordinated across all six stations, can never earn a positive average if the active input at a given station stays identical across the ten possible partner pairs.

The source is deliberately simple. Half the launches are empty. Half contain two photons in the same incoming mode. At 75% efficiency the [two-site version](stationurn.md) can be explained by shared instructions. Three active sites expose the problem. A local instruction to fire often enough in pairs would make too many triples possible somewhere on the list. **Count every triple, including accidental ones.**

![The fixed score is optimal at six stations but loses ground as the pool grows.](threeslips.png)

## The score and the exact distance

Let $L$ be the observed count in the chosen triple. Divide the displayed points by 21 to obtain a score of range one. For an arbitrary pool of $M\ge3$ use the unnormalized table
$$
 S(0)=0,\quad S(1)=-1/3,\quad S(2)=(M-3)/3,\quad
 S(3)=M-2-\tbinom{M-1}2.
$$
At six stations the normalized rule is $S/7$. The $M$-station score equals $(M-1)L(L-1)/6-L/3-\binom{M-1}2\mathbf1_{L=3}$. Conditional on $R$ yes answers among all available stations, sampling without replacement gives
$$
 \mathbb E[S\mid R]=-\frac{R(R-2)(R-3)}{2M}\le0 .
$$
This [known integer moment constraint](threeslips-protocol.md) uses the absence of any integer strictly between two and three. It counts **stations**. It makes no claim about divisibility of the physical signal. Every clicked or missed result must be the answer the same wave would have elicited for any partner pair at that station, at the same hidden state. The group is chosen uniformly and independently after source commitment.

In the ideal case put $t=\eta/3$. The probabilities for one specified lamp and for two specified lamps are $t-t^2/2$ and $t^2$. Triples have zero probability. The expected score before normalization is therefore $(M-1/2)t^2-t$. At $M=6,\eta=.75$ the count probabilities are $(17,9,6,0)/32$, giving normalized mean $3/224=.013392857\ldots$.

A score of range one changes in expectation by at most total variation distance. Hence at least $3/224$ of this probability table would need to change to admit fixed answers. This is exact. Choose $R=0,2,3$ with probabilities $13/28,15/56,15/56$ and assign the positive answers uniformly. Sampling a triple leaves the first two probabilities unchanged and moves exactly $3/224$ from doubles to triples. Symmetry makes this the same distance for full active bit patterns as for the count table. Thus no other range-one payoff separates this ideal alternative from all fixed lists by more.

**Failure of a generalization.** The same cubic with its range rescaled ceases to be optimal at eight stations. [Independent primal and dual programs](threeslips-data.csv) give .013125 for its separation versus .01726974 for the best bounded score. At six stations the advantage is also reduced by extra triples at the source. Replacing 20% of launches by three photons gives .007568 at the specified background.

## A hypothetical implementation

One illuminated splitter input, other inputs vacuum. Send equal thirds into three paths routed to three randomly chosen stations. Match the pulse, phase, switching waveform and timing at each station for all appearances. Keep the identity, gate, every timestamp and miss for all six sites. Use the three active bits for scoring. Set a common gate and measure the recovery interval independently before specifying the repetition rate. The null allows arbitrary detector responses and shared randomness. A setup broadcasting its switch settings or leaking them in the waveform can defeat the test. [The earlier timing example](../Absorption/locality-proof.md) shows why identical marginal histograms alone are insufficient.

For the quantum forecast, with dark probability $q=.0001$ per independent active gate, silence on $j$ specified active gates has probability $(1-q)^j[1+(1-j\eta/3)^2]/2$. Inclusion and exclusion or direct routing gives the [complete distribution](threeslips-controls.csv), normalized mean .01337723. Independently routing two particles gives the same forecast. Ordinary coherent light with Poisson counting respects the ceiling. Allowing a reader to know the chosen group also removes the ceiling. Using a common random number the stations could then sample the complete target pattern within that group. This is the analytic leaked control in the table.

For a concrete robustness premise, suppose the actual active record can be coupled to a fixed-list record with probability of any discrepancy at most .002 averaged over settings. This permits up to .002 increase of the normalized mean. A mere bound on amplitude error cannot imply that premise for an unrestricted reader. A physical test needs an independently justified bound on information reaching the readers, including dependence on their prior state.

With 200,000 independent launches score a missing record at $-18/21$. The [registered rule](threeslips-protocol.md) rejects the restricted explanation only above $.002+\sqrt{\log(200)/(2N)}=.00563948$ in normalized mean. Risk at most .005 given that allowance. [10,000 simulations per loss setting](threeslips-power.csv) passed every intact trial series. At .8% missing, 99.98% passed. At .9% just 33.82% passed. At 1% none did. The physical assumptions dominate this statistical precision.

Run **python3 -B LocalExchange/threeslips.py** in the [pinned environment](README.md#replay), seed 92017. Compare [all 64 answer lists](threeslips-lists.csv), the count formula, direct enumeration of arrivals and dark patterns, and [176 source cases](threeslips-sources.csv) within $10^{-8}$. Sensitivity variants have no extra confirmatory status.

**Decision.** The small array permits a sharp and falsifiable test of one repeated-input explanation. It does not select a new theory over conventional quantum optics, distinguish waves from every particle model, or derive a physical action scale.
