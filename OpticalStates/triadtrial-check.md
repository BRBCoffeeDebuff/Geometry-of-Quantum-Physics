# Replay the trial budget

[Reader](triadtrial.md) · [Proof](triadtrial-proof.md) · [Protocol](triadtrial-protocol.md)

From OpticalStates under the [pinned versions](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B triadtrial.py
OPENBLAS_NUM_THREADS=1 python3 -B triadtrial_plot.py
~~~

[Design](triadtrial-design.csv) · [Draw probabilities](triadtrial-draw.csv) · [Power](triadtrial-data.csv)

The design uses exact coefficients generated in the script. Sites are indexed from 1. The three questions are the origin plus multiples of $2\pi/3$ indexed by each digit minus one. All phases are radians. The nominal single hit probability from direct complex propagation agrees with $4P/B$ to $10^{-10}$. An independent 50-digit binomial recursion checks the critical tail within $10^{-10}$. Simulations with seed 5007 use 50,000 binomial draws per scenario as a numerical control with tolerance 0.012. Three tables and the plot replayed byte for byte.

Ideal power is 0.999725. A fixed one-degree phase bias at the source gives 0.94525. The two-degree control exceeds the assumed cap. Fair random signs virtually never reject. A separate calculation for independent misses with probability $m$ replaces the ideal hit probability $p$ by $p+(1-p)m$. The 90% crossover is about 28.64 parts per million. Neither this miss model nor the phase alternatives were fit to observations. Only the registered lower-tail test is confirmatory.
