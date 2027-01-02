# Independent checks and an illustrative decision rule

[Reader](blindtriple.md) · [Proof](blindtriple-proof.md) · [Literature and protocol](blindtriple-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B blindtriple.py
OPENBLAS_NUM_THREADS=1 python3 -B blindtriple_plot.py
~~~

[310 rows](blindtriple-data.csv) use repeated creation on three vacuum modes, followed by direct all-record probabilities. The independent controls include threshold loss, parity, strict majority, random binary tables, an enabled site, a pure shared memory of four, six or nine qubits measured in number-dependent complex bases, and classical preset outputs. Seed 55001. The code also checks polynomial cross moments through 15 and the binomial absolute-deviation formula through 2,000. Tolerance $10^{-9}$. The proof rather than the finite calculation covers arbitrarily high numbers. For a fixed triple the misleading single-report probability at 60 photons exceeds 0.9999999999. A random pair cannot exclude the odd majority control. A vacuum test alone excludes neither of these devices.

For ordinary independent threshold counters with per-photon efficiency $\eta$ and per-site background $d$, the chance that a specified set of $j$ active sites is silent is $(1-d)^j G(1-j\eta/3)$ for input generating function $G$. Inclusion and exclusion give the four totals. The simulation instead applies the sensors to the actual occupancy amplitudes. With incident weights $(.001,.998,.001)$ on zero, one and two, $\eta=.997$ and $d=10^{-5}$ the predicted mean score for nine sites is 0.0055043. The ideal bound would give $p_1\ge0.9009$. At 82% efficiency even a single photon gives score 0.225 without background, so the inference is vacuous. The high-efficiency example is a design target.

For a single prospective test of $p_1\le.8$ use two million independent launches. Reject if the sample mean plus a separately established score bias bound of 0.0004 plus $3.5\sqrt{\log(100)/(2\cdot 2000000)}$ is below $0.2/18$. The last allowance is 0.00376 by Hoeffding at size 1%. Other settings are diagnostic. Use the full three-bit record and retain inactive-site outputs for leakage checks. Characterize routing balance and isolation, phase averaging, launch independence, mode filtering and possible hidden timing labels with separate probes. Count a click within the same fixed gate at each site, test recovery, jitter, afterpulses, dark events and multiple emission, and keep unresolved launches at the largest admissible score for certification. Treat slow memory drift separately from independent sampling. Uniform phase averaging on an unbounded spectrum is a real premise. A finite scan does not guarantee it. This design compares sources within standard optics and provides no laboratory evidence.
