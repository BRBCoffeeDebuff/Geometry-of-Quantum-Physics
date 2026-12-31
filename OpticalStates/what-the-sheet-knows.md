# Can a surface tell a detector how many marks to make?

[Plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-one-source-tests.md) · [Reproduction](#reproduction)

**The surface gives a useful measure of a light pulse. Its simplest noisy version lacks enough information to explain counting.** We can make it reproduce a whole count distribution if we give the source detailed instructions about that very distribution. That tells us where an explanation is missing.

## What is being minimized?

Record a pulse over time. Use the integral of the signed field as the edge of a sheet. Fill the sheet with the surface that minimizes the total squared slope. For the [traveling waves considered here](../ActionScale/boundary.md), the cost on one side is the pulse's action, adding energy divided by angular frequency across the wave. Two histories can be compared by applying the same construction to their difference. A quarter-turn of the wave has a natural geometric meaning here.

The horizontal coordinate is time. Depth smooths the history. A sharp wiggle dies out sooner than a slow one. This is our current precise meaning of a shortest construction in the space of wave histories. It supplies neither a travel itinerary for a photon nor evidence for another physical time dimension. And doubling the field quadruples the action, with all intermediate values allowed.

[Holography](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) asks a further question. What can the interior tell us beyond the edge? If the interior always takes the minimum, the edge determines it. In the Gaussian model below, even giving the reader the complete fluctuating interior reveals **no additional information about the pulse** once the edge is known. Extra information there would require an additional physical rule.

## How far can the geometry determine noise?

1. [An average minimum is insufficient](phasebridge.md). A fixed-length arrow making sudden turns can have the same conditional average along a strip as an arrow whose length fluctuates.
2. [Continuity and two local tests](localblank.md), with strong assumptions on stationarity and memory, select Gaussian fluctuations. The size of the fluctuations for each frequency remains free.
3. [Local changes between layers and a finite sharp-gate reading](sheetstrength.md) reduce this freedom to one overall strength. The resulting spectrum of the differentiated field is proportional to frequency. This agrees with the symmetric fluctuations of a free quantum field. A classical random field passes the same tests.

These are deductions from proposed conditions on a mathematical filling. No measured depth coordinate or absolute scale has emerged.

## An experiment that separates two predictions

Use a known pulse shape and phase. Mix in blanks randomly and register **zero, one, or at least two** counts every gate. Set the coherent mean input to one, efficiency to 80% and the mean dark count to 0.04. Compare the same binary events on the same gates.

| Event | Standard probability for the pulse | Most the minimum Gaussian sheet can give at the same blank rate |
|---|---:|---:|
| One or more | 56.83% | 59.49% |
| Two or more | **20.57%** | **12.23%** |

The first question alone allows agreement. The second separates the models. The [calibration and rejection rule](counttail-check.md) use the observed blank rate and count uncertainty. If only an on/off instrument is available, a [different two-sign test](extralight.md) separates the predictions already at one threshold. All numbers here are calculated, with no laboratory data.

![Normal signal separation needed for one and two counts, and for larger displays](counttail.png)

Ordinary coherent-state counting takes the mean $0.04+0.8=0.84$ and assigns probability $e^{-0.84}0.84^n/n!$ to $n$ counts. An ordinary classical shot-noise model given the incident intensity can do the same. The sheet reader is restricted to the noisy recording itself. Rejecting that restriction would not single out a unique theory of detection.

## Try to rescue the surface

| What we allow the source to do | What happens | What must be supplied |
|---|---|---|
| [Write a deterministic pattern](writtenpower.md) | A binary answer can be programmed. [Choosing the efficiency later](lateefficiency.md) constrains the pattern. [Full counts](counttail.md) are impossible at any finite shift with unchanged Gaussian noise. | A calibrated response curve and extra information in the interior |
| [Change the variance of two components](radialnoise.md) | One fixed reader produces exact Poisson counts. The least variance grows exponentially with brightness in this model. | A nonlinear noise law and random processing inside each ring |
| [Choose among many indicators](manymarks.md) | The leading average writing cost falls to mean count times its logarithm. A budget proportional to intensity eventually fails. | A choice of indicator computed from the target count distribution and an unlimited bank for unlimited resolution |
| [React as the surface fluctuates](lastnoise.md) | Feedback reaches the information bound. With no earlier memory, noise after control stops raises the cost of a specified click rate. | Continuous observation and a controller designed for the desired probabilities |

The common resource here is a quadratic cost of writing on the surface in calibrated action units. It is not heat dissipated in a detector. Each construction imitates a distribution of symbols. None transfers a fixed amount of action to a physical receiver by the act of displaying a symbol.

## Where we stand end to end

* **Geometric explanation.** The minimum for a wave history ties phase, frequency and action together. The classical noisy surface fails a specific counting comparison. The extra recording models require more input than ordinary counting.
* **Single events.** [Routing](../PhaseRouting/README.md) can select a port in a slow limit. A count histogram alone cannot tell us what arrived, how a stable record formed, or why the action step is universal.
* **Predictive reach.** The strongest comparisons here can exclude specific engineered recording mechanisms. No disagreement with conventional quantum mechanics has been demonstrated. The [larger plan](../RESEARCH_PLAN.md#extend-the-same-rules-beyond-light) also requires composition, matter and relativistic dynamics.

**Next question.** A final uncontrolled disturbance has a known cost for a single event. How much does it cost for a complete count histogram, and which part is still visible after a realistic saturation limit?

## Reproduction

From the repository root with the [pinned environment](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_sheetcounts.py
~~~

The verifier copied the scripts into a temporary directory and reproduced ten tables and ten figures byte for byte. The studies begin at source `d46a993` and run through `d5ee73d`. Each note links its literature check, proof, numerical tests, data, failure cases and limits.
