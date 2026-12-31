# A three-path experiment and a finite consistency check

[Reader version](thirdbeam.md) · [Theorem](thirdbeam-proof.md) · [Frozen comparison](thirdbeam-protocol.md) · [Replay](README.md#replay)

## Apparatus and ordinary predictions

Use an input port, three coherent paths of known amplitude and phase, two spare paths and a monitored detector after recombination. A unit column and row with magnitudes $\sqrt{|z_i|}$ and separate spare components realize the specified complex transfer. Calibrate by a weak field with a phase reference. Divert blocked paths without modifying open ones. Use all eight masks including the empty one. For a single excitation the probability before losses is $s=|\sum z_i|^2$. A coherent input gives the same mean energy fraction. For the binary event of at least one count, gate dark probability $d=.002$, efficiency $\eta=.80$, and a Poisson source of mean $\mu=-\log(.2)/.8$ incident excitations,
$$
 P_1(s)=d+(1-d)\eta s,\qquad
 P_{\rm coh}(s)=1-(1-d)e^{-\mu\eta s}.
$$
Both have endpoint rates .002 and .8004. At the unused single-beam setting $s=1/2$ they give .40120 and .55368. Both predictions use ordinary detectors, with different source statistics. This source comparison does not use the seven triple settings to fit a parameter.

For the one specified comparison, use 500 independent gates with a cutoff of .4774404, choosing the coherent prediction above it. With .005 maximum absolute bias per predicted rate, [one-sided Hoeffding risks](thirdbeam-test.csv) are below .00625. Calibrate source number statistics and heralding separately, verify multiphoton contamination, dark probability and throughput, use gates longer than arrival uncertainty and space them beyond recovery. Retain all input trials, including silence. A rate outside expectations questions the joint source, transfer and detector description. The setup does not test coincidences or provide a replacement for the source model.

For a separate simultaneous check of all seven triple differences to absolute statistical error $\epsilon$ with risk $\gamma$, one conservative plan uses $n\ge32\log(112/\gamma)/\epsilon^2$ independent trials per mask. This follows by bounding 56 means each to $\epsilon/8$ and taking a union bound. It could be very costly. Independent systematic errors in shutters, phase and background require additional allowances. This is a precision calculation, not a report of data.

## Numerical cross-check

[thirdbeam.py](thirdbeam.py) and [thirdbeam_plot.py](thirdbeam_plot.py) are deterministic. Direct state propagation compares the squared mode projection over the eight shutters with the algebraic third differences to $10^{-8}$. [Refinement](thirdbeam-check.csv) from 24 to 216 subdivisions retains the maximum discrepancies. The narrow continuous-edge example can be missed on a coarse grid. The [edge refinement](thirdbeam-edge.csv) resolves it separately and gives the analytic limit. [Response curves](thirdbeam-data.csv) include the ordinary counterexample using threshold detection. The [triple-phase control](thirdbeam-context.csv) exhibits distinct results for the same resultant length.

The program constructs seven equations from actual path masks, independent of the reduction in the proof. The [coefficients](thirdbeam-witness.csv) come from least squares followed by rational reconstruction, with the identity verified algebraically in the note. Intensities are labelled by their multiples of $1/162$. With endpoints fixed and otherwise arbitrary probabilities, [linear programs](thirdbeam-lp.csv) find the target discrepancy can range from $-.01125$ to $.01125$ at tolerance .001. With any one of the seven checks removed, the other six alone allow the complete range from 0 to 1 for the half-intensity rate even at zero tolerance. This only tests omissions in this chosen family. No other constraints such as monotonicity are imposed.
