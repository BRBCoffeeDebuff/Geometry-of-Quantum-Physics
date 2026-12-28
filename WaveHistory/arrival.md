# 27C · Let the detector clock run

[Research record](README.md) · [Sources and frozen test](arrival-protocol.md) · [Proof and optical calculation](arrival-proof.md) · [Instrument and checks](arrival-test.md)

Place a detector at a fixed point down an optical guide. Leave its clock running. If a hidden geometry selects the cheapest trip, could the selected time explain when the light arrives?

There are at least three readings to consider. A causal front says when a change can first reach the detector. The center of a pulse tells us when its energy arrives on average. A single detection gives a timestamp. A minimum that predicts one of these needs another argument to predict either of the others.

## Two pulses that agree on the input clock

Prepare two pulses with the same bell-shaped power profile. At each instant, the direction and ellipticity of their polarization also agree. Put a spectrometer in either of the two original polarization channels and the power spectra agree there too. Even the polarization at the central frequency matches.

One difference remains. The phase common to both components curves one way through pulse A and the other way through pulse B. This sweep of frequency through time is called a *chirp*. A fixed overall phase would have no effect. A changing one matters when light from different moments meets.

![Input power profiles coincide. After the first delay different fractions take the second delay. The output centers are separated.](arrival.png)

1. Make one polarization travel **10 picoseconds** longer than the other. When they meet, a component from one moment overlaps a component from another.
2. Separate their sum and difference using a diagonal polarization splitter. In pulse A, 94.12% of the energy goes into the sum. In pulse B, 55.97% does.
3. Give the sum **20 picoseconds** more travel time. Collect both outputs with calibrated clocks and include every arrival.

The two pulse centers are now **7.63 picoseconds apart**. The arithmetic is just the difference in the two fractions times 20 picoseconds. We used 10 picoseconds for the root mean square width of the input intensity about its center. Neither pulse overtakes a causal front. This is a calculation for envelopes. Ideal Gaussian pulses have no sharp front.

The same calculation predicts ideal single-excitation detection probabilities under the ordinary quantum readout rule. In a [simulation](arrival-test.md), the clock alone separated the two preparations at the output. Removing either delay erased the difference of means. The two preparations are distinguishable by other measurements at the input, including a measurement of how polarization changes across the spectrum.

## What failed?

A rule using only the input readings listed above has to predict the **same** mean time for both. That includes any minimization with those data as its entire initial state and identical apparatus and hidden-variable law. This failure is a statement about insufficient state information. A model that retains the full complex wave can make the ordinary prediction. Assigning one clock to each instantaneous polarization still misses how one instant interferes with another.

## Does leaving the arrival time free change the earlier result?

In a one-way guide, distance along the guide can label successive cuts. At a given cut both the clock and the internal state are now quantities to predict. For a smooth regular length with an interior optimum, changing the parameter this way brings us back to the [earlier result](cuts.md). If the complete, reversible transformations agree at **every** cut, the chosen rate of the clock and the change of state are already the locally preferred rates in the cost. We can put many different clocks into such a geometry. Freeing the clock does not choose one.

An actual speed limit changes the mathematics. If a model directly imposes that advancing a millimeter takes at least a certain amount of time, the earliest arrival can sit on that limit. This is useful physics once the speed law has been specified. It gives no rule for the center of a split, interfering pulse. A prescribed final polarization, a reflecting path, or a receiver that permits only certain arrival times also needs its own boundary analysis.

**Decision.** Keep ordinary wave propagation as the benchmark. The clock experiment adds a concrete requirement on any proposed state at a cut. Quantifying the missing phase information is a better next step than assigning the pulse a shortest flight time. Neither calculation explains one irreversible event or a fixed unit of action. No new experimental observations are reported.
