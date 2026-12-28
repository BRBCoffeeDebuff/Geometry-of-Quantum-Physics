# 27X · A boundary can remember the time and lose the phase

[Research log](README.md) · [Prior work and protocol](edges-protocol.md) · [Derivation](edges-proof.md) · [Device check](edges-test.md)

Imagine a source that can send a signal in any of four time slots. It can also prepare a wave spanning two slots, with a controllable phase between them. The receiver is a small quantum circuit. It spreads the state over three outputs, A, B and C. Disconnect one and keep the other two.

Try two questions.

1. If the source used just one slot, which one was it?
2. If it used two slots, can we recombine them and get a perfectly dark exit when the phases oppose?

For the devices below, **every pair of outputs answers the first question perfectly**. For the second, even a complete list of the entanglement spectra in a standard reference experiment leaves an ambiguity.

![With C erased, the first encoding preserves the phase between times 0 and 1 while the other preserves times 0 and 2. A dark fringe becomes a 10% probability.](edges.png)

## What the diagram means

R is a reference that stays in the lab. To characterize a device, give its input and R four equally weighted, perfectly correlated alternatives in a coherent sum. V spreads the input into A, B and C. Divide R, A, B and C into any two groups. The list of probabilities in the natural independent components of that split is its entanglement spectrum. The two reference experiments give exactly the same lists, including multiplicities, for **every** split. This includes far more information than counting how many lines a cut crosses.

Now remove the reference and prepare an equal wave at times 0 and 1. Discard C. After decoding A and B, set the waves half a turn apart. In the first device the plus exit is dark. In the second it still receives 10% of the probability. Change the times to 0 and 2 and the results switch. These are ideal quantum predictions, checked by matrix multiplication.

## A quick way to see it

On calibration runs, look at C **alone**. Prepare one time at a time. Here are its four possible readouts.

| Device | Time sent | C reads 0 | C reads 1 | C reads 2 | C reads 3 |
|---|---:|---:|---:|---:|---:|
| First | 0 | 40% | 40% | 10% | 10% |
| First | 1 | 40% | 40% | 10% | 10% |
| Second | 0 | 40% | 10% | 40% | 10% |
| Second | 1 | 10% | 40% | 10% | 40% |

The first gives C no information distinguishing the two times. The second does. Even if nobody reads C, the two possible records there reduce the interference available to A and B. In this family the exact contrast is especially simple. Take the square roots of each row, then take their dot product. The first gives 1. The second gives $4\sqrt{0.4\times0.1}=0.8$. The dark setting gives $(1-0.8)/2=0.1$.

The surprise depends on *which physical times we meant*. Renaming the four symbols can relate these encodings. An entropy or spectrum ignores names. A calibrated delay line selects a particular pair. A different, [predeclared comparison](edges-test.md) checks the amount of coherence on a fixed pair, with readout errors included.

## Why this belongs in a geometry project

Holographic models often ask which part of an interior description can be recovered from a region of its boundary. This single building block makes the difference between recovering a classical answer and recovering a quantum state visible. The distinction is [established physics](edges-protocol.md). The calculation adds a small example where three levels and four levels behave differently under tightly specified checks.

The graph is a map of an encoding. Time labels are orthogonal input modes. No light ray has been shown to traverse that graph, and a minimal cut has no units of seconds. The model uses quantum amplitudes, a calibrated phase reference, the rule for ignoring a missing subsystem and the usual probability law. Geometry makes the failure of inference easy to see. It has yet to derive the law, the clock or the amount of action in a click.
