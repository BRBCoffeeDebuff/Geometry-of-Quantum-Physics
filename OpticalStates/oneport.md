# 43R · Can a minimum give one receiving port and the right odds?

[Proof](oneport-proof.md) · [Checks and proposed experiment](oneport-check.md) · [Prior work](oneport-protocol.md) · [How a shortest loop can fail](curvature-and-time.md)

Imagine giving each of three wave components its own phase dial. Turn the dials in all combinations, keep the branches coherent and measure which harmonics return. A reading is a list of signed integer shifts, one per dial.

**The shortest argument.** Suppose a common turn produces one overall phase turn. Then the signed shifts add up to one in every reading. The [harmonic filling](phasebill.md) measures the average sum of their absolute sizes. Its smallest possible value is one. At that minimum no negative shift can be hiding a larger positive shift. Only three lists remain, $(1,0,0)$, $(0,1,0)$ and $(0,0,1)$.

This gives one occupied port. Does it also give the odds? Try two components with squared gains .70 and .30. A device can first reshape them to favor the brighter input. It still reaches the same minimum and reports exactly one port. Squaring the weights and normalizing gives .84483 and .15517. The minimum in **one basis** is silent about that change.

![Three devices have one shift with different odds. Random changes of basis expose nonlinear maps.](oneport.png)

## A stronger test

Mix the components in a new basis **before** the same preparation device. Repeat the test. Require the same single positive shift property for every basis and every input. There is a mathematical payoff. The preparation must now preserve complex vector addition and lengths. The ports then have the original squared weights. The [proof](oneport-proof.md) also bounds the mean squared distance from linear behavior by at most twice the average probability of an unwanted reading. This bound needs genuinely random bases and inputs and a complete harmonic readout.

For a concrete failure, take a device that triples a mixing angle. With two balanced inputs in its own basis, its outputs are identical in intensity to those of the linear device. Put a balanced mixer in front. The linear device still gives a single positive step. The angle tripler now gives two forward steps and one backward step on different dials. Every reading fails the single-port requirement. An [ordinary wave interferometer](oneport-check.md) can perform this comparison.

## What the proof costs

We supplied a common phase response of **one** turn for the minimum argument. We also used a common preparation rule across bases, coherent control, a periodic register and the conventional rule converting amplitudes to intensities or probabilities. In the version that tests only the output labels, one step is built into the pass condition itself. The intensity computation is valid for ordinary classical waves.

What we have gained is a conditional explanation of why a device that always passes this test cannot secretly change the gains. This does not derive the amount of action in a detector, give the probabilistic meaning of intensity from scratch or establish that real detectors perform this Fourier experiment. The shortest conventional explanation for an already linear device is still one line of Fourier analysis.
