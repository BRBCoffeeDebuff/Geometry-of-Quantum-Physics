# Can the same surface describe a light pulse and an empty channel?

[Research plan](../RESEARCH_PLAN.md) · [What a surface can remember](what-the-image-keeps.md) · [Proofs, experiments and replay](README.md#replay) · [A pulse from source to detector](../ONE_PULSE.md)

**Yes for one free traveling channel, with explicit extra physics.** The same geometric minimum can give the action of a pulse, the variance of a receiver reading with the source off and the space of states used in the usual quantum calculation. Each step answers a different question. The most informative failure is a noise model that gets the minimum and every covariance right.

## Draw a wave along the edge

Take a wave whose amplitude squared is power. Draw its running integral against time. In the proposed “time space” the drawing is the edge of a sheet. Fill in the sheet as gently as possible, minimizing the integral of the squared slope. Call this minimum $A$. A second drawing costs the squared distance $A$ of their difference.

The [usual frequency calculation](../ActionScale/boundary-proof.md) gives exactly the same answer. Divide the energy in each frequency band by the angular frequency and add. The boundary is the **whole** wave history. This result specifies no itinerary for light. Propagation along the physical channel was supplied first. The depth of the sheet is an auxiliary coordinate. A harmonic filling is one precise sense in which boundary data determine a bulk. A gravitational duality would require a separate physical argument.

## Which readings recover that drawing?

Suppose you turn over the second half of a signed signal without changing its power. Any local power meter misses the change. Even a particular sophisticated quantum comparison with vacuum on every single connected time interval misses it. The action can change by a large factor, as [the earlier example](localenergy.md) shows.

* [Compare two windows together](twowindows.md). In the stated free current model the extra relative entropy when two tiny windows are read jointly encodes the product of the two field values. For equal half-width $r$ and fixed separation $d$, its leading term is $32\pi r^4 v(t)v(t+d)/(15d^2)$ in the specified dimensionless units. With smoothness at the sampled points and ideal precision these products recover the signed field up to a common reversal. A single pair can miss a change.
* [A shorter laboratory route](twoprobes.md) uses two signed readings and subtracts the blank correlation. Even if the source randomly reverses the whole pulse, the product retains the relative sign. In one example two bits agree 58.4% or 40.3% of the time depending on the sign. This requires a calibrated response and repeatable preparation. A classical random wave can reproduce these numbers.
* [Who sets the sign?](polarity.md) If only the two windows are available, one could use the weak tendency of vacuum fluctuations to have opposite signs. For any fixed error below chance the number of independent blanks must grow as the fourth power of large separation at fixed width. Even the most general quantum measurement on those windows has that limitation. Adding receivers changes the problem.

## Can the sheet explain the blank itself?

Now put a receiver's test shape on the edge instead of the integral of a pulse. A number such as the height at one time says how much weight to give that part of the signal. We have two possible starting points.

| Starting assumption | What follows | What it costs |
|---|---|---|
| The entire law of a blank reading depends only on the minimum of its test. Widely separated readings become independent. | [Gaussian noise](reflection.md) with variance $\gamma A$ for some strength $\gamma$. | The assumption constrains every possible drawing and the full distribution for each one. |
| Separate patches of hyperbolic area contribute independently, uniformly and with isotropic directions, in linear proportion to the local slope. | The same variance and the full angle-preserving symmetries of the half-plane. [Random arrows](bulknoise.md) give a counterexample to Gaussian necessity. | The independent patches are postulated in an auxiliary space. |
| In the second model also require positive squared lengths when readings are compared with their time reflections as derivatives. | [Only Gaussian contributions survive](raretails-proof.md) when the variance is finite. | Reflection is a quantum reconstruction condition. The result uses an unrestricted family of probe widths. |

![A wide positive test and a signed one can expose a jump process that survives every variance test.](raretails.png)

The third row has a simple check. Make one test broad. Give the narrow one two positive lobes and a negative middle so that it ignores a constant or a steady slope. Compare bounded functions of the readings with their mirror images. In a space with positive lengths an overlap divided by the two lengths cannot exceed one. In a [heavy-tailed example](raretails-check.md) it exceeds fourteen at the first pair of widths. The [proof](raretails-proof.md) shows why rarer and weaker jumps cannot solve the problem in this class. A numerical trap in this example was resolved by direct comparison with 80-digit arithmetic.

## Remove the independent patches

![Two times joined by geodesics, carrying opposite signs, and the resulting noise laws](chords.png)

[A counterexample in 42P](chords.md) changes the conclusion. Draw pairs of times instead of independent arrows. Put an equal positive and negative contribution at the two ends. The geometry supplies a natural density of pairs. Every variance still agrees. The angle-preserving symmetries, long-distance independence and positive reflected lengths all survive. The law is non-Gaussian.

The most striking part is what the model **cannot** change. One pair can touch at most two distinct times. All the correlations of the linear current at mutually distinct times agree with the Gaussian ones. The extra information appears when several factors use the same time. In the mathematical space built from every auxiliary reading, this requires a second set of free modes. Separated current measurements generate only the first set. [The distinction matters](chords-proof.md) before assigning physical energy or detector outputs to those extra modes.

A fixed amount per endpoint looks promising until we try to count. Its magnitude is adjustable. Infinitely many tiny pairs cross the edge of a sharp counting gate. A smooth gate gives finite variance but can assign any fraction to a pair. This construction also fails to supply an individual action unit.

## How far does that take us toward quantum physics?

Reflect the Gaussian derivative, form positive lengths and continue damped translations to oscillating waves in real time. The [standard reconstruction](reflection-proof.md) gives a free quantum current with its phase rotation and the usual space of any number of excitations. The field also has a real classical Gaussian description for the commuting probes we measured. The physical step is to identify the continued dynamics with the actual system.

In power units the blank variance is $\gamma A$ for a test. If a source shifts this field coherently and its measured energy equals the energy of the reconstructed dynamics, the action unit has to be **four times $\gamma$**. A conventional quantized transmission line gives precisely $\gamma=\hbar/4$. There is one undetermined dimensional constant either way. The geometric derivation makes the connection clear, while ordinary quantum optics gives the shorter calculation.

**What survives.** The sheet unifies two quadratic calculations. The two-window result explains one way that local comparisons lose sign. The positivity result removes a distributional assumption within a specified surface model. The surviving predictions agree with conventional free-field theory. Nothing here derives a universal value of action, a particular detector firing, a permanent record, the interactions of matter or spacetime geometry. The next question is whether energy measurements can tell which of the reconstructed modes are physical.
