# How much light does a reliable answer cost?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-one-photon-answers.md) · [Study ledger and reproduction](README.md#replay)

A sender points an arrow anywhere around a clock face and sends a light signal. The receiver must make a measurement and save a classical record immediately. Later the sender draws the line containing the arrow. Which end was it pointing toward?

**We can solve the light budget in an idealized model. The answer changes depending on who pays for the clock.** That distinction is useful for the wider question of whether geometry explains quantum physics. It exposes an assumption that a picture of the signal by itself hides.

## A minimum that actually predicts something

A saved record must rule out at least one end of each possible line to be perfectly trustworthy. That leaves at most half of the circle available to any wave amplitude leading to the record. Fill the wave smoothly across a disk. The time shift of a periodic carrier labels the edge. Charge the integrated squared slope of the fill, normalized by the amount of wave on the edge.

A result from the geometry of boundary conditions lets us gather the allowed pieces of the edge into one semicircle without raising the cost. We can therefore ask for the least costly fill of **one disk with half the edge dark**. Any complicated receiver has to pay at least that price. One phase measurement attains it with a suitable signal.

![Cheaper boundary shape than a clipped cosine and the width of the calculated interval](halfprice.png)

The [derivation](halfprice-proof.md) and [rational certificate](halfprice-check.md) give
$$0.657942328098\le B_*\le0.657942328262.$$
Here $B$ is the mean absolute angular order. A mode making three phase turns costs three, whichever way it turns. In two optical paths with opposite phase shifts, this can equal the mean number of signal photons. An external phase standard, a continuous dial and an unbounded range of possible orders are assumed. The conventional expression is the expectation of the absolute phase generator. Its Fourier form gives the same disk energy. The derivation imports quantum measurement probabilities and one optical conversion factor $\hbar\omega$.

A [clipped cosine](halfwave.md) already works at cost 0.70264. Its infinitely many harmonics have finite mean cost. This breaks the tempting inference that a finite average implies the [fixed-count limit](howmany.md). Conversely, restricting all orders to one side rules out perfection by an analytic uniqueness theorem. Requiring a bounded count also rules it out. Changing these premises can matter more than refining a measurement.

## What changes if the clock comes with the light?

When the whole message, including the clock, is averaged over a common unknown phase, different total photon counts cannot interfere. A fixed count $k$ gives only angular orders between $-k$ and $k$ under a single pass. A finite wave cannot vanish along an entire half-circle. No distribution of ordinary finite counts achieves a perfect continuum answer in this version.

![The error curve for a supplied phase standard, ordinary heterodyne and a charged reference](softprice.png)

| Experiment | Quantity charged | Best or benchmark error |
|---|---|---|
| Ideal signal and supplied clock | 0.283916 mean signal photons | About 7.48% |
| Coherent light and ordinary heterodyne | Same signal budget, supplied clock | About 22.56% |
| Reference inside the message | Same total mean number | About 37.22% |
| Reference inside, one photon total | One definite photon | 4.984% |
| Reference inside, two photons total | Two definite photons | 0.2331% |

[The error frontier](softprice.md) follows by replacing the dark boundary with a penalty for probability leaking through. The last two rows are independent proofs in the [counted-clock study](paidcurve.md). An extension to higher counts uses a preliminary 2026 circle concentration theorem. Through two mean photons the optimum over count distributions is rigorously obtained by mixing the nearest integers. These results assume access to the required quantum preparations and measurements.

For a finite menu of questions the answer can change abruptly. [Three equally spaced axes](tilted.md) can be covered perfectly by two photons up to an exact limit on phase imbalance. For [four distinct axes](edgezero.md), even a small imbalance precludes perfection with two photons. The classical time-history distances do not change when the imbalance changes. Geometry needs at least orientation as well as length.

## Can we check where the light went?

A first attempt used a [monitor that could count up to three](countback.md). In a clean apparatus that monitor alone already provides a good test of the source. We kept this failed simplification.

The [second design](oneblink.md) uses a single fixed on/off monitor on separate trials. A definite one-photon source and a mixture of vacuum and pairs can make the same monitor blink at the same rate. They cannot both reach the same high score in the delayed question. A [predeclared 250,000-launch design](oneblink-check.md) gives a rejection rule for at most 80% single-photon weight. The forecast loses almost all its power if sign receiver efficiency falls from 96% to 93%. All of this is simulated or derived. A photon sector at the input is different from a permanent action deposit in a detector.

## What we gained and what is still missing

* **Proof.** The single disk predicts the optimal error across all classical records in the supplied-clock model. Counting the reference changes the admissible spectrum. Neither calculation assumes a hidden winning channel.
* **Simplicity.** One boundary eigenfunction replaces a search over probes, instruments and partitions. Both approaches still require a phase orbit, a quantum norm and a rule converting amplitudes to probabilities. A degree-$k$ boundary has $2k+1$ complex coefficients, or $4k$ real coordinates after normalization and common phase. The conventional calculation has the same count. The ideal primary output is one accuracy per budget. A monitored experiment adds a click rate, calibrated phase error, detector efficiency and loss controls.
* **Physical difference.** There is no discrepancy with standard quantum mechanics. The scale of a count, the mechanism producing one and the irreversible detector record are still missing. The interior is a mathematical harmonic extension of a boundary history. No result here requires extra spacetime, faster propagation or knowledge of a future choice.

## What is left when we remove photons from the assumptions?

Allow the source to program each angle directly. With [four lamps](raydial.md), the amplitudes can simply be the positive parts of cosine, sine and their negatives. The two endpoints of any line use different lamps. A single lamp label then answers the later question. This finite construction evades the finite harmonic obstruction by changing how the encoder works. Its angular variation includes infinitely many harmonics.

The minimum mean squared change of the ray per radian is one. It would be one quarter with advance knowledge of the line. If there are only [three possible records](hexloop.md), disjoint supports force opposite probability vectors around a hexagon, raising the cost to $9/8$.

![The hexagon of three visible records and a smaller loop with the same winding](hexloop.png)

The smaller loop has the same winding and a lower cost. It also has errors. [An estimate for imperfect records](softloop.md) survives small overlaps but needs extremely low mean error to resolve the difference. Classical probabilities give exactly the same limits in square-root coordinates. These dimensionless costs constrain changes in distinguishability. They do not explain a universal action increment.

## Resume

The next comparison separates a physical time delay from a phase label set by a controller. Test whether a Hamiltonian bounded below can generate these dark intervals autonomously. Compare a two-sided generator and a switched source and charge any external controls. Keep the input action, the comparison clock and the detector record separate.

Run `python3 -B OpticalStates/verify_semicircle.py` from the repository root in the [pinned environment](README.md#replay). It regenerated 35 tables and eleven figures byte for byte in a disposable directory. Notes 51A–51K each link the original comparison, literature screen, source revision, proof, code, data and limitations.
