# 47J · Why a square root and why π?

[Plan](../RESEARCH_PLAN.md) · [Screen](boxfringe-protocol.md) · [Proof](boxfringe-proof.md) · [Numerical checks](boxfringe-check.md)

Suppose each receiver, tested alone before the signal arrives, is an oscillator in exact thermal equilibrium. The receivers can share random instructions. They can even share quantum entanglement in groups of up to $k$. The two paths of the source push each receiver in opposite directions. How much interference can the source keep?

Here is the large-array answer. Let $G=N/k$ count the effective number of groups. Let $E_\Delta$ be the energy of the **difference** between the two signals at one receiver, four times the energy added on either symmetric branch. At fixed temperature $\Theta>0$, fixed positive displacement and fixed $k$, the best visibility satisfies

$$
 \boxed{\displaystyle \frac{-\log V_{\rm best}}{\sqrt G}\longrightarrow
 \pi\sqrt{\frac{E_\Delta}{2 k_{\rm B}\Theta}} .}
$$

The right side has no separate frequency or quantum of action. They cancel when we express the difference in energy units. The proof uses quantum states and their exact thermal weights throughout. The cancellation cannot explain why a quantum of action exists.

## The picture

Occasionally all the receivers can be prepared in very broad waves. Then a small shift is hard to see. A broader wave is rarer. If we double the energy range allowed for this rare event, the penalty for finding it roughly doubles on a logarithmic scale. The penalty for moving it drops by half. Balancing those costs gives the square root.

Why the circle constant? Within the allowed range, compare a wave with a copy shifted by one step. Along each line of steps the best shape is half a sine, zero just beyond each end. That first standing wave fixes the coefficient. The same number comes from the least possible momentum noise of the confined oscillator.

![Two routes to the constant and the effect of sharing a packet across a pair](boxfringe.png)

The green points on the right approach the dotted rate in this calculation. The blue construction leaves a safety margin near the edge and is the one justified in the proof. On the left a tempting numerical shortcut falsely reports zero cost at every size.

For example, if $E_\Delta/(k_{\rm B}\Theta)=2\log 3$, the leading coefficient is 3.29285. A hundred times as many groups multiplies the leading log penalty by ten. Ordinary independent thermal preparations lose contrast much faster. The formula optimizes **all joint preparations** compatible with the constraints. It is an asymptotic law. Use [47I](thinfringe-check.md) for a finite test. These are predictions within quantum physics.
