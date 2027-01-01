# Two paths, one step

[One pulse](../ONE_PULSE.md) · [Previous guide](a-circle-for-the-payments.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**We can get a common step and the familiar probabilities from the same set of assumptions. We cannot yet explain why nature should satisfy all of them.** The most revealing assumption concerns what happens to fluctuations when the incoming amount is made smaller.

### Draw two paths

Let a splitter transmit about 61.8% of a wave's intensity and divert the rest. Diverting once gives 38.2%. Transmitting twice gives 38.2% too. Now use two identical devices on sharp inputs, record the action in each output and compare two complete histograms.

![A direct diversion and two transmissions. On the right, a model that gets the first two moments right gives different histograms.](oneturntwice.png)

Why this setting? It is the unique positive solution of $q^2=1-q$. The first power of an intensity and its second power can be compared in the same small circuit. The number carries no proposed fundamental significance.

### What the proof really needs

1. **Keep the whole amount.** Each sharp input splits into nonnegative parts adding to that amount. Both parts are allowed inputs for the same device. Resolve storage and loss before making this assumption.
2. **Forget the path.** A second splitter receiving a particular amount has the same response as a fresh splitter getting that amount. A hidden label saying where the input came from can break the proof.
3. **Match the two histograms** at every accessible sharp input. Matching just the means and variances fails.
4. **Limit the noise.** As the amount grows, the variance of one output divided by the incoming amount cannot grow.

[The proof in 82C](oneturntwice.md) gives exactly two possibilities. In the smooth case every input divides in the classical intensity fractions. In the fluctuating case every input belongs to a ladder of equal action steps. With three steps the probability that all three take the small arm is $0.382^3$, about 5.57%. In general the number taking that arm has the same law as independent coin tosses, one per step. This description of the probabilities does not tell us how any individual choice is made.

The crucial move can be seen without formalism. A variable between zero and a tiny amount $x$ has variance at most $x^2/4$. Its variance per amount is at most $x/4$. If arbitrarily small **sharp** preparations exist, the fourth assumption drives this noise measure to zero at *every* larger size. Once we see noise, a lower gap is already implicit in the premises. Weak light with a small *mean* could instead be a mixture of empty and full launches.

### Does one setting suffice?

[82D](threefractions.md) compares a direct setting with a path through the reference splitter. For a balanced target the comparisons visit fractions 0.500, 0.809 and 0.309 and return to 0.500. With a calibrated reference, each pass reduces the influence of unresolved behavior. The loop uniquely fixes the balanced law. The same construction works at 70/30 with 30 comparisons, and at arbitrary settings by a limit or a finite error estimate. This extension assumes equal distributions for the paths compared, or bounds their disagreement.

### The most important failure

Imagine a device obeying the usual counting law for one to six units. Give it a second family of possible sharp inputs between zero and a tenth of a unit. These split smoothly. At **every** input, paths of equal intensity have identical histograms. Every check confined to the familiar six levels succeeds. The device nevertheless has no smallest positive action. Only measurements or a principle linking the noise of the weak preparations to that of the strong ones would exclude it.

[82E](widthofastep.md) gives finite error bounds if that restriction really is uniform. At 0.1% relative path error and 0.5% noise-order slack the smallest pieces occupy a band less than 0.83% wide. At six units the bound on assignment probabilities is still loose. These numbers are mathematical tolerances, with no laboratory data behind them.

### What this explains, and what still has to come from physics

| Question | Short conventional answer | What the inverse argument adds |
|---|---|---|
| Why the intensity fractions? | Square the two wave amplitudes. | The equality of direct and repeated distributions already determines the reference mean. It does not derive the source or path gains. |
| Why a step? | Take a sharp number state with action per excitation $\hbar$. | A common spacing follows conditionally. Its numerical value remains free and could depend on the device or frequency. |
| Which port? | Expand the transformed creation operator to the input number power. | Both the allowed amounts and the allocation probabilities follow for one occupied input under explicit reuse and comparison assumptions. |
| What distinguishes the models? | Measure both outputs, including zero. | The proof identifies failures of some alternative meters. It gives no discrepancy from standard optics or from classical independent equal pieces. |

The inverse model uses one scalar state coordinate, an initially unknown family of response probabilities, four physical requirements above and added comparisons at target fractions. Ordinary optics uses the known number, the splitter amplitudes and the action scale. For calculation the conventional binomial law wins. For diagnosis the inverse question is useful because it identifies precisely which weak-input assumption makes a step possible.

The [wave-history program](../ONE_PULSE.md) still concerns a continuous action and a geometric representation on a boundary. The two paths here are optical circuits. This result supplies no physical shortcut in time, no fundamental boundary that fixes the scale, no account of general entangled inputs, and no irreversible detector mechanism.

**Next investigation.** Start with the weakest sharp inputs. Test whether independent preparations in distinguishable time slots can be interchanged with a single preparation of the same total. List the information that the receiver can retain about those slots. If that interchange merely assumes the missing noise order or erases observable pulse structure, keep the counterexample and seek an independently calibrated physical premise.
