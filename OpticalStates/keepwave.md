# 46A · The same lamp can leave different light behind

[Plan](../RESEARCH_PLAN.md) · [Previous obstruction](threewaves.md) · [Proof](keepwave-proof.md) · [Checks](keepwave-check.md) · [Literature](keepwave-protocol.md)

A lamp tells you whether a pulse was empty. You want to use the rest of the light. How much of its original phase is still available?

Compare two devices. One checks only whether the pulse is empty. The other quietly keeps an extra bit telling it whether the number present was even or odd. Both display the same answer. Repeating the test gives the same answer too. We can even exchange the input and verification settings and get the same joint probability in either order. That symmetry is called reciprocity here.

Send in a coherent wave with mean occupation one. **Both lamps light on 63.2% of launches.** Use a second device to check whether the transmitted light matches a chosen reference. Count only the joint event of a lit lamp and a match, dividing by all launches.

| Reference | Only emptiness checked | Extra even or odd record |
|---|---:|---:|
| Original wave | 39.96% | 22.68% |
| Quarter cycle away | 12.44% | 12.44% |
| Opposite wave | 5.41% | 22.68% |

![The lamp is equally likely to light in three models. A check against the original wave distinguishes them and bounds the answer for the opposite wave.](keepwave.png)

So the [geometry of the original waves](clock.md), **including their measured relative phases**, does not determine the action of a repeatable reciprocal filter. The two examples even use identical quantum states. The extra record destroys some interference. A quarter turn alone misses this failure.

There is a useful way forward. With a suitable positive description of the returned light, the largest possible joint return to the original is the square of the lamp rate, about 39.96% in this example. If the device reaches that ceiling, its answers for **all** subsequent wave comparisons are fixed for this input. The [proof](keepwave-proof.md) quantifies the remaining freedom when it falls short or some empty light leaks through.

The conventional explanation is short. Remove the vacuum amplitude, then add the remaining amplitudes before squaring. If a hidden record separates even from odd, square those two sums separately. The mathematical question now is how much of that rule we can obtain from boundary geometry alone. A real detector that absorbs the whole beam would need a different protocol.
