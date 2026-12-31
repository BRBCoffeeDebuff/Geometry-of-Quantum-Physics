# Two questions for one pulse

[Proof](pulsebits-proof.md) · [Checks](pulsebits-check.md) · [Literature and protocol](pulsebits-protocol.md)

A source chooses one of four arrows pointing right, up, left or down. It sends a coherent light pulse whose phase encodes the arrow. Before learning whether it was horizontal or vertical, a receiver has to record a guess for **both** possible signs. Only the sign on the correct axis counts.

If the receiver learns the axis early, it can perform the best possible two-state discrimination. With the question asked late one might expect a penalty at every finite intensity. In the ideal quantum calculation the penalty disappears at about **0.754 mean photons**.

![Probability of the correct sign and the extra error when the relevant axis is revealed late](pulsebits.png)

For example, at 0.25 mean photons the best late answer is right 84.72% of the time, compared with 89.75% if told early. At the crossover both succeed about 98.76% of the time. The pulse still has a continuous phase and can fail the test. The number 0.754 is a threshold in a decision problem, with no claim of a minimum packet or an action quantum.

The optimum assumes a common phase reference and arbitrary quantum measurements. Simply reading both field quadratures by heterodyne detection is less accurate. The result is a theoretical benchmark for a receiver.
