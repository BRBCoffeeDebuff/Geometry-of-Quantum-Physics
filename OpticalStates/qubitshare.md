# Seven launches out of eight

[Proof](qubitshare-proof.md) · [Search](qubitshare-protocol.md) · [Checks](qubitshare-check.md) · [Previous experiment](sixrays.md)

An unknown phase qubit arrives. Only later do we learn which of two arrangements of three phase dials to use. Suppose we can preserve the qubit on some launches and keep just a classical file on others. How often must we pay for the qubit?

For the [specified ideal readouts](sixrays.md) the answer is **seven out of eight**, on average. Here is how to reach it.

* On seven launches in eight keep the qubit. When asked, perform the chosen six-direction measurement.
* Otherwise guess the arrangement by a fair coin. Measure it immediately. If the guess was right use the saved result. If wrong, return one of the two phase-independent patterns with equal chances.

Each arrangement now gets a directional answer on $7/8+(1/8)(1/2)=15/16$ of launches, exactly as required. Why not guess more? Each directional outcome excludes one particular input perfectly. An early answer cannot exclude two different qubit states, so a classical record cannot give directional answers for both arrangements. Guessing more would give too many phase-independent records.

![Required fraction of launches retaining a qubit as visibility changes, with independent optimization points](qubitshare.png)

With visibility .99 in the target device, the fraction falls to about .600. We proved the exact curve even allowing a decision based on the input. This is the minimum for an implementation with unrestricted later processing in one laboratory. It is **not** a measurement of how many launches a real device stores, how far light travels or the action per launch. A lower bound on storage can coexist with many possible physical implementations.
