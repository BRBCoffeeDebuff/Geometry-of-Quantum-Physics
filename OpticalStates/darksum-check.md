# Testing a dark list with a weak probe

[Explanation](darksum.md) · [Proof](darksum-proof.md) · [Protocol](darksum-protocol.md) · [Replay environment](README.md#replay)

## Linear programs without a prior squared law

[darksum.py](darksum.py) uses $N=(w,w,-2w)$ and $w=1/8$ on the real axis. Add a probe $w$ and bound the interaction $q(N,w)-q(N)-q(w)$ from both sides. Variables are one value per single magnitude and one per unordered pair of magnitudes and relative sign. The only imposed inequalities on each included list are probability bounds, tightened to $[0,\epsilon]$ for exact geometric cancellation. Simultaneous sign reversal, common labels and the grade-two formula are built in.

At depth $n$, the magnitudes are $2w,w,w/2,\ldots,w/4^n$. Include the proof's dark pairs, doubled-path triples, unions, bright sign check, repeats and their sublists, capped by the specified path count. Verify separately that ordinary squared amplitudes are feasible. [Results](darksum-lp.csv) use HiGHS feasibility tolerances $10^{-9}$ and checks to $10^{-8}$. These are finite outer constraints, not exhaustive models on all complex amplitudes.

For exact darkness and six paths the largest allowed absolute interaction falls from .01042 at depth zero to .000175 at depth five. At $\epsilon=10^{-4}$ the finite bound stalls at .00602 or less. The [analytic bounds](darksum-depth.csv) from the proof are looser and eventually grow with depth at positive error. Four- and five-path subsets leave visible freedom in this scan. This is **not** a proof that fewer paths fail on the continuous domain.

[Random controls](darksum-check.csv) use NumPy seed 4505, complex cancelling lists and independent simplex draws, from 256 to 32,768 per path count. The extra single-path response in [the graph](darksum-data.csv) agrees at every dark test and has zero third differences to $10^{-8}$. The proof establishes these properties everywhere. No inference of a physical distribution is made from the sampling grid.

## One measurement and its scope

Use a single excitation with lossless input and output mixers calibrated by a phase-reference beam. In the ordinary model a fixed additional 50% transmission to the selected detector gives $q=|S|^2/2$. Controls on blank gates, paths of magnitude below 1/2 and the full single path agree for the two proposed laws. With **one** path of magnitude $3/4$, the ideal event probabilities are .28125 and .53125. This tests the limits of the inference from dark runs. The extra term is an explicit competing detector rule with no proposed microscopic mechanism.

Include independent efficiency .80 and dark probability .002, giving observed probabilities .22655 and .42615. Randomize order, separate gates beyond recovery, include silence, and independently calibrate source purity, multiphoton contamination, dark rates, beam strength, attenuation and drift. Require aggregate bias at most .005 per prediction. At 300 independent launches choose the extra response above .32635. [The one-sided Hoeffding bound](darksum-test.csv) is .00456 or less either way for this single comparison. Agreement with ordinary optics rejects this particular high-amplitude modification to the stated sensitivity. It would not establish a law of nature that the detector uses every resultant identically.

Finite background is especially serious in tests of the proof. Subtracting an estimated dark probability need not leave nonnegative rates. An independent affine dark-and-efficiency model is an additional calibration assumption. Even with perfect counting, zero observed events gives an upper bound $1-\alpha^{1/m}$ at one-sided error $\alpha$ after $m$ independent trials, never an exact zero. Budget simultaneous bounds over all dark settings before applying a finite version.
