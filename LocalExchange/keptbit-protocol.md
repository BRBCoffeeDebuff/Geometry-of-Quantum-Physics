# 65U · Do a wave, a writing cost and one delay fix how long a bit lasts?

31 December 2026 UTC · [Source 117f45c0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/117f45c05cfbb0fb5b14421f252776a4e80ecf73) · [Plan](../RESEARCH_PLAN.md)

## Prior results and scope

Take one charged record in [65R](paidcopies.md). Compare two storage mechanisms with the same writer, waves, total energy paid for writing, initial read accuracy, temperature and **entire one-step evolution on the visible bit**. Check accuracy on fresh runs at longer delays. Ask if a calibration independent of the bath dimension can reject relaxation with hidden thermal states. Time here is a measured storage delay, independent of the forward routing duration and the minimum phase adjustment.

* [Deshpande et al., Eq. (4) and §3.1](https://arxiv.org/pdf/1702.04950#page=8), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2017.0117), already separate bit reliability, friction, barrier and erasure work. A mean first passage time and the chance of a correct reading at a chosen delay are distinct.
* [Ziman et al., Eqs. (2.5)–(2.7)](https://arxiv.org/pdf/quant-ph/0110164#page=3), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.65.042105), solve repeated partial swaps with fresh qubits. [Bhoi and Shaji](https://arxiv.org/abs/2606.14163), June 2026 preprint abstract, treat reuse of the same environmental qubit with an intervening channel. The PDF was unavailable here. [October 2026 preprint, §2](https://arxiv.org/pdf/2610.02854#page=4) also combines repeated memory and fresh thermal contacts. Treat the dynamical distinction as established.
* [Aldous and Fill, online monograph, §3.5 Eqs. (3.50)–(3.52)](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html), give the exact equilibrium autocorrelation theorem for continuous-time reversible chains. Use this as prior work. Its hypothesis that the two factors are the same observable at equilibrium needs checking for a detector that has just been written.

The remaining comparison is the translation to unconditional scores after the charged writer, the extra preparation assumption it requires, and a check with the one-step response held fixed. No claim of priority. Searches include later work on homogenization and storage reliability. Index coverage is limited.

## Protocol

Use equally likely signs, 80% correct at zero delay, gap $\epsilon$ and bath excitation probability 1/4. Use the same partial swap of angle $\pi/6$ every step. Vary only reuse versus replacement of the bath. Conventional quantum mechanics predicts unitary rotation and tracing discarded bits. A classical two-state equilibrium chain can match the one-step populations and a wave rotation can keep the phase. Check equal reduced maps including coherence, heat balance and the analytic late-time prediction. Use a full joint evolution and a population generator as independent checks to $10^{-10}$. Test a zero contact and an extra unobserved copy. Try to break the hidden-state bound when the writer leaves a system out of local equilibrium.

Measure $a_k=$ twice the probability of reporting the prepared sign minus one on independent launches at waits $0,\tau,2\tau$. Never probe earlier on the same launch. Test the equilibrium autocorrelation model with $a_2-1.5a_1+.5625a_0<-.06$. Use 50,000 trials per delay, combined adverse bias .01, invalid signs scored zero, fixed random seed 65021. Subsequent delays, comparisons of both signs separately and controls are diagnostic. Identify calibration needed for a stronger interpretation.

## Search log

~~~text
time autocorrelation reversible continuous time Markov chain completely monotone spectral decomposition logconvex stationary binary processes Aldous Fill
site:arxiv.org lifetime memory bit thermodynamic write cost barrier operation time tradeoff retention two state reliability Kramers optimal
site:arxiv.org retention metastable memory energy costs reliability Landauer erasure memory record lifetime thermal rates detailed balance
site:arxiv.org reversible Markov process equilibrium correlation function oscillations detection detailed balance continuous hidden Markov states autocorrelation monotonicity
site:arxiv.org Jaynes Cummings qubit damped memory partial SWAP repeated interactions homogenization thermalization finite environment recurrence energy conserving fresh qubits
site:arxiv.org qubit measurement records memory stability thermal dynamics autocorrelation pointer state thermalization time record retention Hamiltonian interactions geometry
equilibrium time correlation function log convex detailed balance violation hidden state stationary reversible Markov chains Jia overshoot autocorrelation
site:stat.berkeley.edu Aldous Fill "completely monotone" reversible "stationary"
site:arxiv.org "partial swap" homogenization Ziman quantum reservoir energy thermalization identical qubits collision model repeated one qubit
site:arxiv.org quantum collision models memory effects indistinguishable reduced dynamics identical dynamical map fresh environment retained correlations amplitude damping
site:arxiv.org "detailed balance" "autocorrelation" time reversal breaking oscillatory overdamped Markovian spectroscopy entropy production hidden states
site:arxiv.org population relaxations non equilibrium reversibility Markov overshoot monotonicity equilibrium hidden Markov detection generalized Langevin dynamics log convex correlation
"Collision models for open quantum systems coupled to finite environments" qubits partial swap reset
"Quantum homogenization" Ziman "partial swap" qubit Physical Review A 2002 65
site:arxiv.org memory reliability time Deshpande erasing bits double well Kramers reliability thermodynamic cost storage 2025 long lived memory updates
site:arxiv.org Markov autocorrelation hidden state stationary time correlations log convexity complete monotone hidden observable detailed balance equilibrium 2025 2026
~~~
