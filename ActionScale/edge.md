# 33A · A turn counts charge. How much action is that?

[Study index](README.md) · [Comparison chosen in advance](edge-protocol.md) · [Derivation and units](edge-proof.md)

Picture a bright stripe circling a ring. We know how many times a phase turns, how much electric charge one turn represents and how long the stripe takes to return. Could someone who has watched the whole movie tell how much energy it carries?

**No.** Two rings can play the same movie. One takes twice as much charge to raise its voltage by a given amount, and passes twice as much current at the same voltage. The changes compensate in the speed of travel. At the same charge the voltage is halved. The stored energy is halved too.

![Two voltage traces for the same current. Continuous mean energies cross discrete neutral excitation levels.](edge.png)

## One example in ordinary circuit theory

Use units in which the circumference, lap time and charge per turn all equal one. Put one turn around the ring and add a cosine of height .8 to its otherwise uniform charge density. The charge, current and their entire time histories agree in the two models. The [integrated energies](edge-data.csv) are **.66 and .33**. The first stores .50 in the uniform charge and .16 in the ripple. The second stores .25 and .08. Since the lap frequency agrees, so does the factor relating energy to action. The actions differ by two. A voltage measurement immediately distinguishes the rings.

Measuring the conductance $G$ in addition to the charge per turn $q$ supplies a natural action $q^2/(2\pi G)$. That quantity sets the energy cost of stretching the wave. On a classical line one can still choose a ripple of any height.

## How the discrete steps enter

A standard quantum Hall model relates a two-dimensional interior to a one-dimensional edge. In the simplest family a topological integer $k$ relates the electrical action to $k\hbar$. This is a useful bulk and boundary correspondence. It compares a measured scale to a quantum scale already present in the theory. Its integer does not by itself tell us how many joule seconds make up either scale.

A quantum ripple in a state with a well-defined mean wave can have exactly the classical mean energy. For the first ring the neutral mean is .16 in units of the first gap. A quantum energy measurement in this preparation would give zero about 85.2% of the time, one about 13.6% and higher integers otherwise. The classical ripple has a sharp energy .16 in these units if prepared without noise. Those are distinct physical claims about readout. A smooth power trace alone cannot decide between them.

The right-hand graph compares three quantum theories with different levels and a common quantum of action supplied at the outset. The amplitude needed to reach a particular **mean** changes while the spacing stays the same. The dots show the same .8 cosine in each case. The allowed charge sectors have also been specified. The [filled electron sea](../Receivers/ripples.md) realizes the level-one case through electron exclusion.

## A test of the missing calibration

On two engineered circulating lines measure the charge per winding, lap time and whole current waveform first. Separately establish a linear, local capacitance and conductance and independently meter energy, for example by transferring the entire stored wave to a calibrated absorbing load. Include loss during extraction, contact energy, common background, mismatch of current profiles and readout gain in the bias. The branch energy here excludes work dissipated by the source. A load that sees only the neutral ripple needs a separate accounting of the stored uniform charge. The comparison is an ideal analogue design.

For the [one prespecified pair](edge-test.csv) compare independent bounded energy records in [0,1] on a common reference scale. Allow .02 absolute bias per mean. With 1,024 preparations on each line reject an equal mean if the absolute difference exceeds .25. The classical alternative predicts a difference .5. The mathematical sampling risk under the ideal bounded model is tiny. The serious issue is demonstrating the bias and range without clipping. Withdraw the decision if that cannot be shown. This rule does not apply to the unbounded energy measurements of quantum coherent states. Equality would challenge the matched circuit implementation. A difference rejects an inference from charge and time alone. Neither result could establish a new fundamental law.

## Assessment

Winding gives a useful integer once charge per winding has been defined. The action scale still depends on an electrical response. The discrete spectrum needs a quantization rule, and the probabilities above require the ordinary measurement law. No extra direction of time or physical shortcut has been inferred. The shortest conventional calculations are $v=G/c$ and stored energy density $\rho^2/(2c)$ for the line, and a harmonic oscillator for each positive quantum mode. The boundary picture explains which physical quantities the two descriptions can share.

[Replay](README.md#replay) · [Wave code](edge.py) · [Voltage traces](edge-trace.csv) · [Propagation errors](edge-propagate.csv) · [Quantum states](edge-state.csv) · [Means](edge-scan.csv) · [Plot code](edge_plot.py)
