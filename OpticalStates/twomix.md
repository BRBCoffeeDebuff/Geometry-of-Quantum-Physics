# 43S · Two ways of mixing the inputs suffice

[Proof](twomix-proof.md) · [Tests and experiment](twomix-check.md) · [Literature](twomix-protocol.md)

How many ways must we turn the input apparatus to catch a device that secretly changes the odds? For **two components**, we can replace the [random choice of basis](oneport.md) with two fixed choices. First leave the inputs alone. Then insert a balanced splitter that forms their sum and difference. Change the input vector in both experiments.

The device receives two waves whose phases can be varied independently. A coherent meter sorts the harmonics of those variations. Count any reading other than one positive shift on just one dial as an exterior event. On uniformly distributed inputs with equal use of the two settings, the exterior probability is at least a quarter of the mean squared error of the best linear description. This factor is sharp. **Zero exterior probability forces a linear map that preserves lengths**, provided every harmonic is resolved and the preparation is continuous.

![Nonlinear harmonics have at least a quarter of their weight exposed. A coarse dial can miss a nonlinear map.](twomix.png)

Here is the intuition. In the original basis a device can change a component's size according to its brightness without introducing new phase harmonics. A balanced splitter turns brightness into an interference pattern. The same reshaping can now produce higher harmonics. The proof checks even very rapid oscillations of the response.

One device triples a mixing angle. Without the splitter it always passes. With the splitter, on average two thirds of the readings are exterior. This gives a concrete test using five equally spaced settings of each phase. It does **not** make five settings adequate for an arbitrary unknown device. In another example four settings per phase miss the entire effect in both bases. Even sampling every input cannot fix that particular loss of resolution.

Two fixed mixers simplify one part of the experiment. Coherence, calibrated phases, the complex-vector description, uniform input sampling and a rule for converting squared lengths into probabilities are still inputs. A classical wave analyzer predicts the same power fractions. There is no new derivation of a fixed deposit of action here.
