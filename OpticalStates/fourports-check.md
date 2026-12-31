# Four receivers on one optical port

[Short guide](fourports.md) · [Proof](fourports-proof.md) · [Protocol](fourports-protocol.md) · [Replay](README.md#replay)

## Probability feasibility

[Code](fourports.py) and [figure](fourports_plot.py) are deterministic. For each number $m$ of ports the [linear program](fourports-lp.csv) assigns an arbitrary probability to **every** binary string of length $m$. Minimize the largest absolute difference between actual group unions and the proposed single-detector values. No exchangeability or factorization imposed. On 24 transmissions the ordinary one- and two-photon models and a coherent pulse admit zero discrepancy to $10^{-8}$. At transmission one the alternative admits zero with two ports and four checked only within the tree. It needs at least .01191 with three full group comparisons and .01435 with four. The [dyadic sequence](fourports-chain.csv) and [continuous scan](fourports-data.csv) give a direct check of the analytic inequality. The proof covers unscanned transmissions.

## Ordinary instrument model

One spatial input enters an equal four-way splitter with the other inputs empty. For total transmission $t$ and per-photon efficiency $\eta=.80$, each photon has probability $t\eta/4$ of detection in a specified output, with the remainder of the total probability $1-t\eta$ assigned to loss. For a Fock input in one mode, expanding the creation operator gives precisely the multinomial occupation weights. A binary detector saturates within its gate. The four dark bits are independent with probability $d=.002$ each. For number weights $w_n$, the chance of at least one report from a subset of $k$ detectors is
$$
 1-(1-d)^k\sum_n w_n(1-t\eta k/4)^n.
$$
Thus even identical detectors need a background model before invoking an ideal union identity. [Enumeration of all paths and dark strings](fourports-record.csv) checks this formula and the entire number of reports. The [record summary](fourports-count.csv) includes vacuum admixture. At full transmission the unconditional outcomes are

| Input | None | Exactly one | Two or more |
|---|---:|---:|---:|
| One photon | .198405 | .796800 | .004795 |
| 90% one and 10% two | .182532 | .764864 | .052603 |
| Two photons | .039681 | .477444 | .482875 |
| Equal vacuum and one | .595214 | .402376 | .002410 |

Use a common time window longer than arrival jitter and shorter than the gap to the next preparation. One bit per receiver per gate. Verify recovery by delayed calibration, and measure splitter imbalance, efficiency, cross-talk, dark and afterpulse correlations and source contamination independently. Include any missed gate in the denominator. Require aggregate bias in the multiple probability at most .005 under each specified preparation. With 7,000 independent launches choose the contaminated prediction above .0286992 in the multiple fraction. [One-sided risks](fourports-test.csv) are each below .00672. Only this comparison is primary. This tests the named sources with calibrated counters. It cannot establish the entire ideal grouping premise or determine a universal action.

For a separate four-way grouping calibration there are up to 15 nonempty subsets at each total transmission. Record the whole bit string and compare each union to a separately attenuated single output. The subsets share trials. A conservative simultaneous bound for $M$ measured binary means is $\sqrt{\log(2M/\alpha)/(2n)}$ per mean with $n$ independent launches per configuration at risk $\alpha$. Include both sides and calibration uncertainties before using the proof's error bounds. No such experiment is reported here.
