# A sharp counterexample and a much more demanding test

[Guide](onecut.md) · [Proof](onecut-proof.md) · [Frozen comparison](onecut-protocol.md) · [Code](onecut.py) · [Plot](onecut_plot.py)

From the repository root in the [optical environment](README.md#replay), run

~~~sh
python3 -B OpticalStates/onecut.py
python3 -B OpticalStates/onecut_plot.py
~~~

No physical data and no random sampling. Binomial calculations are exact up to floating point.

## Discrete checks

* [Common weights](onecut-data.csv) and [responses](onecut-masks.csv) for the full-split problem. At $M=8$ the total probability of a downward transition summed over adjacent tests is .625, and one test has .375. Different optimal assignments can move the failure.
* [Independent vertex enumeration](onecut-vertices.csv) treats every possible interior bit string as an atom. The only constraints are total probability and the marginal vector. A concave entropy has a minimizer at a vertex, and every vertex appears as a feasible basic solution, padding the support by zero entries if needed. All bases through $M=5$ were tested. The four-step problem has six distinct vertices and four minimizing laws. At five steps the minimum of 1.37095059 bits agrees to $10^{-8}$. Beyond five this script verifies the analytic construction and uses the proof for optimality.
* [Order checks](onecut-order.csv) enumerate all $2^{M-1}$ possible strings through $M=16$ at selected grids. Only $M$ remain when all adjacent checks pass. For every possible omitted edge, the altered law has a double precisely there. The holdouts 5, 7 and 16 reproduce the conclusions.

## Instrument

Use the [three-port apparatus](quietshare-check.md) with independently chosen, interleaved settings. At the seven full splits, $j=1,\dots,7$, measure the left marginal including doubles and the fraction on which the detector bits are equal, including blanks. At the six adjacent splits send **one eighth of the input** to a dump and record doubles. Use fixed recovery intervals, dark runs, pulse matching and separate calibration of the dump. No event veto or postselection. A setting-dependent delay or fluctuation that labels the other arm invalidates the local interpretation even if mean powers agree. Hold the source distribution and the local electronics fixed. Bound drift, gate error, leakage and calibration bias in each specified probability by .0001 in total.

[Complete records](onecut-record.csv) use the no-click model of [45K](quietshare-check.md) with independent dark probability .00001 per gate, per-photon efficiency .998, and a mixture fraction between 0 and .0001 of pairs in the same mode. For the digit simulation, let $c$ be the ideal double probability. The joint blank becomes $(1-d)^2[1-\eta(x+y)+\eta^2 c]$ by independent loss of each attempted mark. Each marginal remains $1-(1-d)(1-\eta x)$ or its counterpart. This is an electronic rule. It could draw on a local battery. It never explains energy transfer from a photon.

## Primary bound against any two-bit local model

Use $M=8$, $\epsilon=.008$, $e=.004$, $o=.001$ in the [noise bound](onecut-proof.md#imperfect-data-no-counterfactual-measurements). Passing yields **2.072725 bits or more**. At 200,000 independent launches per setting, require every full-split left count inside the corresponding inclusive interval in [the cut table](onecut-cuts.csv). For example the balanced interval is 99,175 through 100,825. At every full setting require at most 687 equal pairs of bits, and at each adjacent setting at most 136 doubles.

There are 27 one-sided binomial tails, 14 for the seven intervals and 13 upper limits. Set each tail at .01/27 using adverse bias on the tested boundary. Require all cuts to pass. Under the specified ordinary input a union bound on miss probability, again taking adverse bias and both source endpoints, is .00903 or less. [Sample sizes](onecut-test.csv) show why the smaller designs were rejected. This is a very demanding design. At efficiency .8 the equal-bit error is already close to .2 and the information lower bound is vacuous. No inference is warranted without the full calibration and trial model.

## A cheaper question

For a **separate**, narrower test, prepare $x=3/8,y=4/8$ alone. At .998 efficiency the pair-contaminated reference predicts at most .00004609 doubles, versus .37350 for the specified digit rule. At .8 efficiency the large separation persists. [Twenty independent launches](onecut-direct.csv) with a rejection of the reference upon any double give false alarm below .003 and miss below .005 at either specified efficiency, including the stated bias. This design was selected after the mathematical comparison. It tests just that one implementation against that specific reference. A different ordering of the same information weights could evade this setting. It is not a second opportunity for a statistical claim on the primary data.
