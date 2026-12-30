# When does a clock select a ladder of energies?

[Research plan](../RESEARCH_PLAN.md) · [One signal](one-signal.md) · [Previous guide](a-semicircle-of-light.md) · [Replay Notes 51L–51Z](README.md#replay)

A light signal has two different jobs in this investigation. It must carry enough phase information for a detector to decide something, and it must supply or trigger a definite amount of action. **We have a sharper geometric explanation of the first job. The second is still open.**

Imagine a clock hidden behind a screen. Someone gives you a wave from it. Read the wave once and keep a classical file. Only afterwards are you told which two opposite positions of the clock were possible. How often will that file let you choose the right one?

## The period can come from the question

If the clock is free to run under a fixed law with a lowest energy, even an infinitely precise classical file cannot distinguish every moving pair of possible times perfectly. This holds for a continuum of possible readings. If the question comes first, a two-level clock can be perfect for opposite times.

Now allow the source **any** distribution of frequencies above its floor. Hide the number of whole turns and ask only for the position on a dial of period $P$. Over many hidden turns the best possible performance is exactly the performance available using the frequencies
$$
0,\quad 2\pi/P,\quad 4\pi/P,\quad 6\pi/P,\ \ldots
$$
in angular units above the floor. A fixed source that reaches that limiting optimum has to put all its weight on these marks. There is a finite-window correction. A narrow frequency mismatch can be nearly invisible for a short run.

This is a conditional explanation for regularly spaced **useful frequencies**. The period is selected by the task. Multiplying the spacing by $\hbar$ to get a quantum energy ladder already assumes the conversion from frequency to energy. Neither the spacing of a detector's action nor the occurrence of a single event follows.

**A failed inference matters.** Two excellent clocks can have identical dial readings at every time and exactly equal mean energy. One uses sharp levels. The other has only continuous bands. They can give opposite results in a separate test of whether the entire wave has returned.

![Same clock data and a different full-wave return](nearclock.png)

## What the boundary tells us

Place a periodic signal on the edge of a disk. The direction around the edge represents time in one period. The inward distance represents increasing suppression of high frequencies. It is an auxiliary calculation. Nothing in it gives light a shorter route through physical space.

For a fringe pattern that slides as the dial turns, there is a wave of least mean energy compatible with the complete brightness pattern. A theorem of Carleson computes its cost from pairs of brightness values on the edge. For a decision between opposite times, sorting the likely positions next to one another helps twice. It reduces the cost and improves the decision. One arc then replaces an optimization over arbitrarily complicated descriptions of what a detector might store.

This is a concrete kind of reconstruction from a boundary. It determines a minimum and, at exact efficiency, the statistics of the clock and readout on the occupied states. Extra energy, invisible phase and unobserved motion can remain undetermined away from that optimum. No physical holographic surface or gravity law has been deduced.

## A practical difference between making a record and keeping the wave

A two-choice question might seem to need only a two-value memory. But somewhere on the dial it has to switch from one value to the other. A third value can cover the transition. At large energy this changes the best achievable error from inverse-energy to exponential decay. It also matters **how** three values are produced. Measuring a continuous phase and then dividing the dial into thirds is less effective than interfering the waves directly.

Here are distinct comparisons, all ideal, with mean order at most one half. The first four use a uniform continuous phase. The final two use only six prepared phases and assigned meanings for each of two measurement settings.

| Input and receiver | Average error | Status |
|---|---:|---|
| Periodic clock, arbitrary input levels and one unrestricted classical file | 10.44–10.45% | Certified optimum |
| Same budget, 256 distinct readings | 10.4455% | Explicit trial |
| One rotating angle compressed into three symbols | About 17.23% | Numerical estimate with analytic lower bound above 15.4% |
| Three occupied orders and three direct outputs | 11.02% | Exact for this support |
| Six phases, readout chosen by switch | 9.18% | Exact on the trusted three-order model |
| Six phases, one prior measurement for both switch settings | 14.64% | Exact even with unlimited classical storage |

For the last comparison draw two triangles on the same clock face, turned halfway around relative to each other. A setting selects which triangle a report refers to. If both reports had to come from one earlier record, the evidence for them is limited by a chord between two vertices. The [short proof](sixclock-proof.md) and [proposed experiment](sixclock-check.md) make no assumption about the symmetry of that earlier record.

![Six input phases and a test including losses](sixclock.png)

## Does this explain more than conventional quantum physics?

| Question | Short conventional calculation | Contribution from geometry | What remains assumed |
|---|---|---|---|
| What is the best free clock? | Optimize a state and measurement for delayed discrimination. | A positive-frequency boundary identity, sorting and one lowest eigenvalue give the whole curve. | Free evolution, spectral floor, probability rule, mean budget, phase reference |
| What does one three-mode detector do? | Apply a three-by-three Fourier matrix and square amplitudes. | A chord proves a limit over all common readouts. For the specified mixer the matrix calculation is shorter. | Three prepared amplitudes, phase orders, settings and one sampled record |
| Does it create one unit of action? | Standard photon theory supplies number states and the energy per excitation. | No derivation here. The same normalized three-wave probabilities can be sampled classically. | Source statistics, the scale of action, material coupling and irreversible record |

The two calculations use the same state coordinates. For the finite example three complex amplitudes have four independent real coordinates after normalization and common phase removal. The proposed source fixes the three relative magnitudes and uses one programmed relative phase variable. The six input labels, two settings and three raw symbols give twelve conditional distributions. The ideal receiver has no fitted probability parameters. The illustrative detector model additionally fixes the photon-number mixture, one efficiency, a dark probability and a phase-scramble probability. Geometry shortens the proof about a class of devices. It adds no different prediction for an identical apparatus.

## Reading and reproduction map

Each study links its reader note, proof, tests, tables and prior-work screen. The mathematical and simulation records start from [727f968](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/727f968198f4c400d5c573158661dff266579911) on the research branch. No new physical data are included.

| Step | Studies |
|---|---|
| A free clock and the cost of a change in measured probabilities | [51L](clocklaw.md) · [51M](latepair.md) |
| Recovering a minimum from a fringe, the limiting error rate and the exact curve | [51N](edgeclock.md) · [51O](clockrate.md) · [51P](clockarc.md) |
| Removing periodic dynamics, certifying a test and finding the continuous counterexample | [51Q](foldclock.md) · [51R](clocktest.md) · [51S](nearclock.md) |
| Exact equality, the size of a record and the cost of binning | [51T](onlyclock.md) · [51U](clockbits.md) · [51V](anglebins.md) |
| Three optical modes, discrete rotations and the exceptional half-turn | [51W](triplet.md) · [51X](polyclock.md) · [51Y](halfturn.md) |
| A joint-measurement test using two settings | [51Z](sixclock.md) |

Run **python3 -B OpticalStates/verify_freeclock.py** at the repository root in the [pinned environment](README.md#replay). The stand-alone [rational certificate](clockcertificate.py) needs only Python. The numerical studies use independent checks and preserve failed variants, including an initially missed three-edge solution in [51Y](halfturn-check.md). The experimental plans are alternatives. No significance level is claimed for trying all of them together.

**Next question.** The mixer has been allowed a phase reference. If every operation has to conserve the total phase generator, how small can a real reference be and still retain the six-phase advantage? Compare the [previous finite-reference calculation](paidref.md) before assigning an energetic meaning to any gain.
