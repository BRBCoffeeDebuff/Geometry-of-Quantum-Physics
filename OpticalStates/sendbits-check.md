# 44P · Checking the communication argument

[Explanation](sendbits.md) · [Proof](sendbits-proof.md) · [Protocol](sendbits-protocol.md)

## Computation

[Implementation](sendbits.py) uses seed 4416. Evaluate the product density only on proposed marks and read the answers by dot products with the selected mark. The target bit probabilities are evaluated separately after decoding. Each input can be placed along its own first axis, since the independent proposal directions are isotropic. The question angles are .42, 2.1 and 1.28 radians, using the first $n$ as needed. An independent rejection sampler accepts a proposal of density ratio $f$ with probability $f/F$. The deliberately curtailed control picks the best of four arrivals, keeping the first if all four have zero density.

* [Runs](sendbits-data.csv) use 5,000 and 50,000 independent blocks each. The [full word counts as frequencies](sendbits-words.csv) pass the prescribed check on every cell for both full samplers. The checks use six binomial standard errors plus .001 as a numerical diagnostic. Cells are dependent. No significance claim from searching across runs.
* At 50,000 trials for two ideal qubits, the mean number of evaluated proposals was $16.005\pm.070$ against 16. The code used $2.5594\pm.0060$ bits per system. For three, the corresponding results were $63.65\pm.28$ and $2.2950\pm.0044$. Uncertainties are estimated standard errors. The measured average lengths here exceed even the known fixed two-bit construction. This is a poor short-block code.
* The truncated three-system run sent only .6665 bits per system and missed the joint target by .3695 in total variation. At zero visibility even the truncated control works, since the first mark is already uniform. The example encoder spends one bit on index one there, a needless overhead. The reader can draw locally with zero communication.
* [Larger blocks](sendbits-rates.csv) are analytic bounds, with no high-dimensional simulation. For 2,048 ideal qubits the bound is 1.29072 bits per system and the predicted search cost is $2^{4096}$ proposals. Floating-point densities are used only for small examples. A code check decodes every index through 4,096 with a trailing payload and tests for prefixes by adjacent comparisons in lexicographic order.

## A possible falsification of a constrained emulator

An emulator claims to match ideal independent spherical preparations and questions with at most 1.10 expected prefix-free bits per system on independent uniform inputs. Audit the code and timing to exclude any second channel, verify the budget independently from the protocol, and choose one random coordinate privately per fresh independent block. Use the [44O bounded score](fewaxes-check.md) on its original directions with $r=.98$, now without rounding. The converse bounds the mean by $1.10\ln 2+\ln Z<1.7726$. The ideal product prediction is 1.83472. The same independent angular and readout error budget of .002 per probability costs less than .0092 either way.

One proposed decision uses 2,000,000 blocks and rejects this budget model if the mean exceeds 1.8036. The one-sided Bernstein bound in 44O with margin .021 is below .001 for each direction, conditional on the calibration and independent blocks. Count every trial, including missing responses as zero, and preclude leakage of the randomly scored position. The independent block is the sampling unit. An empirical mean word length with no tail guarantee cannot establish the expected budget. A sufficiently large score would exclude those resources under the stated assumptions. It would agree with ordinary quantum probabilities. No physical runs made.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The three tables and plot replayed byte for byte from a disposable directory.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/sendbits.py
python3 -B OpticalStates/sendbits_plot.py
~~~
