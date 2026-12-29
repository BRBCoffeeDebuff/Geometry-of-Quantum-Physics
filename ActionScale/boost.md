# 33Y · What must two observers agree on?

Imagine moving toward a light pulse. Its crests arrive faster and its electric field gets stronger. A colleague moving away sees the reverse. Can both assign the same size to the whole wave?

For one traveling polarization, ask for a size **squared** that obeys the usual quadratic addition rules. Require that changing the time origin or changing observer speed along the beam leaves that size alone. Then the only nontrivial choice, up to one common multiplier, is to divide the energy in each band by its angular frequency and add the results.

That is the same action as the minimum total slope cost of [the time-boundary sheet](boundary.md). Each bit of energy and its frequency scale together. The [proof](boost-proof.md) shows why a quadratic rule cannot quietly favor one band. This is a one-dimensional account of an [established idea in relativistic field theory](boost-protocol.md). The numerical conversion from action to a probability remains unspecified.

![A finely periodic response can nearly pass doubling and tripling but respond strongly to a small frequency change](boost.png)

## Can we check this with just two ratios?

Exact doubling and tripling invariance on every pulse would suffice. Multiplying and dividing by two and three can approximate any positive factor. There is a catch for real experiments. A hidden gain ripple can repeat exactly 53 times per octave, and almost exactly 84 times across a tripling. A change of just 0.656% can take it from a peak to a trough.

Take a narrow pulse centered on the reference frequency. Its action per octave has a Gaussian shape of width .0015 octaves. Give the ripple amplitude .25. Under the added law that vacuum match probability is the exponential of minus cost, the model gives .295030 at the starting frequency and .295042 at triple frequency, yet .458717 after the small shift. The ordinary ruler gives .367879 in all three cases. Broad pulses average out the ripple. [Data](boost-data.csv).

## A laboratory comparison

Prepare two shapes related by $v_a(t)=a v(at)$ with $a=2^{1/106}$, using the same independently calibrated action normalization. Use the same vacuum measurement across the full output. For a coherent optical source an ideal on/off readout records vacuum with the specified probability. Correct or bound dark counts, missed energy, gate length, recovery time, source contamination, pulse bandwidth and frequency-dependent gain independently. Keep each launch, marking an unreadable result as failure to confirm vacuum. Include this convention in the bias budget.

The [primary test](boost-test.csv) uses 2,322 independent launches per scale, randomized. Reject exact equality for an absolute frequency-of-vacuum difference above .08184339. The specified .163687 change lies twice that far away. With absolute systematic uncertainty .005 per probability, the two-sided union Hoeffding bound is below .01 for the wrong decision under either fixed prediction. Broader spectra and other ratios are descriptive controls. Failing to see an effect constrains the specified ripple. It cannot exclude arbitrarily fine structure.

This is a test of the source and receiver response under rescaling in one laboratory. A frequency-dependent instrument can show the same effect within standard quantum mechanics. Changing the input is physically different from describing one pulse in two frames. The geometry has removed an arbitrary spectral weight from the exact **quadratic** theory. A curved response needs a separate test.

[Technical note](boost-proof.md) · [Prior art](boost-protocol.md) · [Research record](README.md)
