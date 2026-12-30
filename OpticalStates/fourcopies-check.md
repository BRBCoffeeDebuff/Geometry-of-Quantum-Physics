# Five paths and one monitored detector

[Question](fourcopies.md) · [Frozen comparison](fourcopies-protocol.md) · [Proof](fourcopies-proof.md)

## Direct propagation

Run [fourcopies.py](fourcopies.py) and [fourcopies_plot.py](fourcopies_plot.py) as in [Replay](README.md#replay). One input is mapped by a Householder reflection to the square roots of $(1/3,1/6,1/6,1/6,1/6)$. A second reflection undoes it. Steering a blocked arm to a dump leaves the original amplitude of every surviving term unchanged. In the one-arm comparison align one weak contribution with the reference and block three. For the four-arm setting all paths are open. Calibrate their phase offsets independently, including dispersion and path losses. No cloning or extra source power is needed.

[Ordinary](fourcopies-masks1.csv) and [triple-angle](fourcopies-masks3.csv) tables show all masks at zero common arm phase. A one bit indicates an open path, with reference at the rightmost bit. The loss column gives ideal diverted power already included in the complementary event. One excitation and number readout give the ordinary table. Classical light gives the same selected power. Clicks of a bright coherent beam generally have a nonlinear dependence on that power.

[Checks](fourcopies-check.csv) cover all 65 unordered triples of nonempty disjoint groups among five paths, including unused paths. Scan 64, 257 and 1,031 phases and test 1, 3, 5 and 7 turns. Fourier peaks, the replacement residual and common shifts agree with the calculation within $10^{-8}$. Discarding blocked launches gives spurious third differences as large as .486 for the ordinary device in the fine scan, using zero for the undefined empty conditional rate. Even a triple of singleton arms of different weights can give that problem. [Plotted readings](fourcopies-data.csv) are deterministic. [High multiples](fourcopies-alias.csv) illustrate the analytic instability. At 882,768 turns the pair discrepancy under replacement is below .00000123 despite the wrong curve.

## Decision for a specified pair of models

At zero common phase the four weak contributions sum to $4\cos(k\alpha)/6$. Add $1/3$ and square. The ordinary prediction is $1/4$ and the triple prediction is $1/64$, since $\cos3\alpha=-11/16$. For this single binary diagnostic take one input excitation per trial, efficiency .80, independent dark probability .002 in a fixed gate, and keep every launch. The registered probability is $.002+.998(.80)p$. The complement includes all other outcomes. These are fixed design parameters. No data have been collected.

Independently measure the source purity, phase, actual transmission, blank gates, linearity, recovery and detector efficiency. Space launches farther apart than recovery, include multiphoton contamination and registration drift in a total bias bound of .01 per predicted rate. If that bound cannot be supported the test is inconclusive. With 400 independent launches choose ordinary above .1080375 and triple otherwise. The [one-sided Hoeffding risks](fourcopies-test.csv) are each below .00375. Only the all-open zero-angle reading is primary. The many blocking contrasts are deterministic checks here, not experimental null tests at that significance.

This separates two specified phase dependences. It cannot prove the exact replacement law by finite samples. A triple response could indicate an unaccounted phase multiplier. A nonzero third difference could indicate blocker back-action or a nonlinear counter. Neither would by itself establish a new law of physics.
