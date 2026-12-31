# 29Z · The same returning wave can hide different answers

Imagine that a recording surface sends a pulse back to the laboratory. In one setting, its memory tells a reader nothing about whether the pulse was early or late. In another, the reader guesses correctly **81.06%** of the time. Yet any experiment on the returned pulse alone gives exactly the same statistics in both settings, even if it started entangled with a reference in the laboratory.

The reader has access to the surface alone. It can compare two internal states of the same energy, but it cannot borrow a clock to compare phases between energies. We test this in a small quantum clock where a change of relative sign between two frequencies represents half a beat of delay. The surface and its prepared energy reference belong to the apparatus.

![Two reference energy patterns and the time information available without an outside clock](reader.png)

## What the extra level does

To return a time signal well, amplitudes starting **two** energy gaps apart can help each other. One gains a gap and the other loses a gap, so they can end together. The [previous calculation](ladder.md) used this to find the best possible return.

To read the sign of the input, amplitudes starting **one** gap apart are needed. One can leave the frequency alone and the other can change it, arriving at the same final wave frequency and apparatus energy. A detector within that energy level can compare them.

A reference on levels 0 and 2 has the first kind of coherence. Adding a shifted copy on levels 1 and 3 can supply the second. Adjusting the phase relation between the copies changes what can be read without changing the returned wave.

| Reference at optimal return score | Correct time return | Frequency changes | Best time guess without another clock |
|---|---:|---:|---:|
| Equal amplitudes on 0 and 2 | 97.22% | 27.78% | 50% |
| Equal amplitudes on all four levels | 97.22% | 27.78% | 81.06% |
| Same four levels, phase between copies randomized and forgotten | 97.22% | 27.78% | 50% |

Giving the reader unrestricted coherent access across energy levels changes the prediction. For the two pure preparations it could then reach 93.92%. The restriction on the reader has an observable effect.

## Guessing well still allows mistakes

A pointer might offer only its most reliable answers and remain silent otherwise. Here even the best such answer on a three-gap surface at the optimal wave score has confidence at most **99.03%**. A guaranteed correct answer has zero rate. This is a limit at the exact optimum. A two-gap apparatus can sacrifice a small amount of wave performance and make rare, truly error-free answers possible. The [proof](reader-proof.md) gives that counterexample and a bound on ordinary guessing near the optimum.

## How to test for a hidden reference

The laboratory can test the returned wave and the reader on different launches. Randomly select the wave test 90% of the time. For this test choose a sign input 80% of the time and score a correct time return. Otherwise choose a frequency input and score a frequency change. On the remaining 10% of all launches choose a sign input and score a correct guess by the memory reader. Use equal probabilities within each input pair. The device must receive no information about which test will be scored. The reader cannot see the returned wave.

Any closed two-gap device with the specified reader scores at most .823406 on average. The coherent three-gap example scores .8310565. With absolute score biases bounded by .001 each way, **at least 58,658 points in 70,866 independent launches** challenges the two-gap description at size below 1%, with design power above 95%. Keep every launch, including misses and invalid outcomes, which score zero. The small gap makes external phase access and hidden timing information especially serious. Independently check isolation, spectrum, setting leakage, losses, initial phase stability and detector errors. An anomalous score would first motivate an audit of these controls.

## What this changes for holography

Even an exact reconstruction of the outgoing field transformation can leave the timing information available **inside** a surface undetermined. The missing input in this example is the phase relationship within the prepared reference and the reader's access to it. This is a statement about an engineered recording surface. It supplies neither a law selecting one detector outcome nor a theory of gravitational holography.

[Proof, controls and replication](reader-proof.md) · [Prior work and design](reader-protocol.md) · [Research record](README.md#29z--the-same-returning-wave-can-hide-different-answers) · [One pulse](../ONE_PULSE.md)
