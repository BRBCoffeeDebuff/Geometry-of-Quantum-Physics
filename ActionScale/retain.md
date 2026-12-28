# 33L · Does the best early reading spoil the best late one?

[Research record](README.md) · [Prior work and protocol](retain-protocol.md) · [Proof](retain-proof.md) · [One deadline](overlap.md)

Put the same unknown brightness amplitude into the two parts of a coherent pulse. Give the receiver one deadline in the middle and another at the end. It may keep a quantum memory. It must also let someone write down the first answer and keep that piece of paper.

**The two best readings need not fit on the same record.** For the equal parts in our example the best early measurement captures 2 units of information about the amplitude. Waiting until the end could give 4. If we keep all 2 early units, the greatest total by the end is **3.8041**, or **95.10%** of the separate late optimum. The second reading adds 1.8041. Counting all 3.8041 as new would count the first reading twice.

Here “information” means Fisher information, the squared sensitivity of a distribution to a small amplitude change. For a bell curve of fixed width it is the square of the shift per unit amplitude measured in standard deviations. It does not count photons or bits.

![The unconstrained late weight changes to a different compatible weight when the best early reading is kept. The information limit drops to 95.10 percent for perfect early sensitivity.](retain.png)

## Why two separate times can conflict

The parts lie on opposite sides of the first deadline in the running action coordinate of [33H](credit.md). A conventional pair of independent classical noisy readings could be stored and combined freely. A quantum measurement must also respect the quarter turn of the whole real waveform. That turn spreads the first part across both times.

The overlap of the turned first part with the desired final measurement is the obstruction. Keep the best first reading and the later measurement must give up precisely the offending direction within the field it can access. Projecting out that single direction gives the green curve. This is ordinary quantum measurement compatibility. One can store the two results together. The [proof](retain-proof.md) covers arbitrary regular measurement strategies for the upper limit, including processing conditioned on earlier outcomes.

Give the two parts independent physical channels and the offending overlap disappears. Use a fresh copy of the entire pulse at the second time and the problem also disappears. Neither control would show that a single wire and a single copy provide both records.

## An attempted laboratory comparison that falls short

Take a calibrated Gaussian receiver with linear mean response, parameter-independent variance and one retained scalar reading at each deadline. The second reading may process all earlier information. Use coherent amplitudes $+.5$ and $-.5$ chosen independently of the receiver. Normalize each mean difference by its own vacuum standard deviation and by the best possible mean difference in those units. For equal lobes the divisors are $\sqrt2$ and 2. Even if the readings are correlated, at least one normalized response must be at most **.99414**. This follows from the two-angle tradeoff in the [proof](retain-proof.md). It also applies to two fixed Gaussian summaries that discard some information.

With the planned simultaneous uncertainty of .007 per response, reject the model only if **both** measured responses exceed **1.00114**. An ideal classical joint record predicts 1 for each. Even its noiseless nominal means miss the proposed rejection threshold. The 4.90% information penalty quoted above assumed perfect early information. A little loss in both readings makes the symmetric test much harder.

For the primary pair, [315,178 launches of each sign](retain-test.csv) give .005 statistical allowance at 99% joint coverage with independent unit-variance Gaussian trials. Add at most .002 systematic per response for calibration of the input, transfer, phase, noise and both record times. With early norm $\alpha$ the larger standard error is $1/(\alpha\sqrt{2n})$, so the design rounds $[\Phi^{-1}(.9975)]^2/(2\alpha^2\cdot.005^2)$ upward. Every launch counts. The held-out early norm .25 clears its nominal threshold but misses a worst-case guarantee. None of the three cases reliably separates the ideal predictions at the assigned precision. The 1% error refers to the prespecified primary pair alone. Exploratory alternatives require a fresh test or a multiplicity correction.

The design assumes known Gaussian calibration and a common causal device on arbitrary coherent inputs. Source leakage, a second pulse copy, or a change in the receiver between the two deadlines defeats the inference. The result limits a classical model that makes all these noisy quadratures jointly available. It supplies no evidence of a departure from quantum theory or of a mechanism selecting a unique detector.

[Results](retain-data.csv) · [Information bounds](retain-limit.csv) · [Grid](retain-grid.csv) · [Cutoff](retain-tail.csv) · [Optimized mode](retain-mode.csv) · [Waveforms](retain-wave.csv) · [Solver](retain.py) · [Plot](retain_plot.py) · [Replay](README.md#replay)
