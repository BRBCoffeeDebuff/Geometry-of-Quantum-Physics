# 30 · What happens when the light is absorbed?

[Research plan](../RESEARCH_PLAN.md) · [Project index](../README.md) · [One pulse](../ONE_PULSE.md) · [Previous phase and energy tests](../LoopPhase/README.md)

A time shift changes the relative phase of two colors. Interference with a clock can reveal it. These studies ask which clock states, meter energies and histories can coexist when the pulse disappears. They take the quantum input, amplitudes, probabilities and frequency to energy conversion as given. All experiments below are proposals. No physical data were collected.

## Replay

Run from the repository root with Python 3.12.14. Use a disposable environment. The [verifier](verify.py) starts with code alone in a temporary directory and compares every generated CSV and PNG byte against this branch. Matplotlib rendering can vary with fonts and platform. Direct scripts replace the corresponding local outputs. [Shared code](common.py) includes the exact binomial design and a search for a sufficient sample size, with no claim of minimality.

~~~sh
python3 -m venv /tmp/absorption-env
. /tmp/absorption-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B Absorption/verify.py
~~~

[Core requirements](requirements.txt) pin NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Optional solver runs are separate because statuses and last digits depend on the solver build. Use a disposable checkout for these. Check the numerical tolerances in each entry.

~~~sh
python3 -m pip install cvxpy==1.7.5 clarabel==0.11.1 scs==3.4.0
OPENBLAS_NUM_THREADS=1 python3 -B Absorption/deposit_cone.py
~~~

## 30A · The same label statistics permit different sharp gains

28 December 2026 UTC · [Source d49dd96](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d49dd96ecdbf2094d3e9066ee9a6161ffa2162f3) · [Frozen comparison a46f5fc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a46f5fc674cd03a4ccc53a372b3d439951e8a073) · [Closest result and search log](deposit-protocol.md) · [Finding, derivation and test](deposit.md) · [Data](deposit-data.csv) · [Solver](deposit.py) · [Plot](deposit_plot.py)

**Conditional proof and counterexample.** Ahmadi, Jennings and Rudolph §III give the unpriced phase comparison. [Sharp absorption and exact restoration](deposit-proof.md) impose an output energy as well. Two receivers identify 75% without mistakes, taking either 5 or 6 gap units. Exact pure clock restoration removes all sign advantage. A stationary reader and isolated sharp meter are premises. The action scale and the one-excitation input are still assumed.

Run deposit.py then deposit_plot.py. [Energy and phase controls](deposit-control.csv) · [Random conserving operations](deposit-check.csv) · [Optional cone check](deposit_cone.py) and [results including warnings](deposit-cone.tsv) · [Power](deposit-cost.csv). Seeds 3000101–3 in order of random unitaries, power and conic checks. Matrix tolerance $10^{-9}$, conic tolerance $10^{-6}$. Count a correct exclusive report with gain 8 and empty signal. At least 107 of 142 under the stated .003 allowance challenges the closed three-gap model. Ordinary quantum mechanics gives the same bound. Next screen how many independent signs one clock can read without replenishment.

## 30B · A finite clock and a string of arrival labels

28 December 2026 UTC · [Source ec3cf17](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ec3cf17dc290ba0e11f8fbcae045ab94af796a7c) · [Frozen comparison 614e0dc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/614e0dc76b12376ea7289a3888a6e3e503f18489) · [Closest result and search log](sequence-protocol.md) · [Finding, derivation and test](sequence.md) · [Data](sequence-data.csv) · [Solver](sequence.py) · [Plot](sequence_plot.py)

**Conditional optima and failed independence hypothesis.** Bartlett et al. Eq. (47) and Eldar Theorem 4 supply the full-sector and symmetric message comparisons. Vaccaro et al. Eq. (21) uses commuting shifts. [Proof](sequence-proof.md) imposes two energy boundaries and permanent payments. One perfect report consumes one level of usable support on the uniform surviving branch. With errors allowed, the order of gains changes whole-record accuracy. The count of independent messages matters.

Run sequence.py then sequence_plot.py. [Direct records](sequence-check.csv) · [Controls](sequence-control.csv) · [Power](sequence-cost.csv). Seeds 3000201–2, tolerance $10^{-9}$. At least 13 of 47 complete correct blocks under .003 adverse bias challenges the closed immediate two-level receiver for payments 5,5,6,6. Standard quantum comparison. Next screen sustained use with one mandatory gain and arbitrary finite spectra.
