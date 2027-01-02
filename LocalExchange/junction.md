# 62P · One junction can implement a whole measurement

[Index](README.md) · [Prior work and test design](junction-protocol.md) · [Program](junction.py) · [Data](junction-data.csv) · [State checks](junction-tests.csv) · [Time series](junction-series.csv) · [Replay](README.md#replay)

Picture a junction with three exits. Each exit has the same kind of memory switch, charged by the passing wave. We can separate two questions. **Which exit?** The geometry of the input projections gives the relative weights. **Will a switch be up when we look?** One common propagation problem gives the chance of any mark.

For an aligned three-way analyzer the relative weights are $2/3,1/6,1/6$. At the example reading time the actual probabilities per launch are 0.666541, 0.166635 and 0.166635. There is also a 0.000188 chance of no mark. The ideal model never gives two marks in a joint reading. Every raised bit costs the same energy.

This is an engineered implementation of a **specified quantum measurement**. It replaces a sweep, a hidden winning channel and a timed reset for this task. It assumes quantized memories, the input projections and the quantum readout rule. That distinction matters for the end-to-end goal.

![The trine outputs share one time dependence and the gap can leave a nonzero failure rate](junction.png)

## The construction

Let $\mathcal S$ be a finite input space. For each exit take a linear map $K_i:\mathcal S\to\mathcal R_i$ with $\sum_i K_i^\dagger K_i=I$. Write $E_i=K_i^\dagger K_i$. An extra index in $\mathcal R_i$ can be discarded to implement multiple Kraus operators per outcome. This is the [usual dilation of a measurement](junction-protocol.md).

The source has energy zero. Each independent half-line $i$ carries copies of $\mathcal R_i$ at distances $n\ge1$, with ordinary hopping $J>0$. There is a two-level memory for each exit, initially zero, with additive energy $D\ge0$ for each one. From the source to the first site of arm $i$ insert the matrix $J K_i$ and flip bit $i$. The backward term is the adjoint with the same flip. No external time dependence occurs. A source with no bits set and an arm with precisely its own bit set span an invariant sector. Returning to the junction clears that bit before any other arm can be entered.

Write $|n,\psi\rangle$ for the following embedded vectors. At $n=0$ use the source with input $\psi$ and ready bits. At $n\ge1$ use
$$
|n,\psi\rangle=\sum_i |i,n\rangle\otimes K_i\psi\otimes|{\rm bit}\ i\rangle.
$$
Vectors at different distances are orthogonal. At equal distances the inner product is the input inner product by the completeness relation. The return hop sums to $J\sum_i K_i^\dagger K_i\psi=J\psi$. The remaining terms are identical at each distance on every arm. Consequently the Hamiltonian on this subspace is **one scalar line** with onsite energies $0,D,D,\ldots$, tensored with the identity on $\mathcal S$. This proves exact factorization for every time without a slow-limit argument.

Let $A(t)$ be the source amplitude on that line, $r(t)=|A(t)|^2$, $f(t)=1-r(t)$, and $t=Jt_{\rm lab}/\hbar$. For any input density matrix $\rho$ including a possible reference, trace out distance and read the bits once. The unnormalized states are
$$
\mathcal I_{\rm none}(\rho)=r(t)\rho,\qquad
\mathcal I_i(\rho)=f(t)(K_i\otimes I)\rho(K_i^\dagger\otimes I),\qquad
\mathcal I_{\rm multiple}(\rho)=0.
$$
Their traces are unconditional probabilities. A reference stays locally unchanged when all results are ignored, by completeness including the missed fraction. This does not supply a Bell-local account of entanglement. These are one-time observations, with no first-arrival claim. A memory can be cleared by a return.

[62L](step.md) proves $r(t)\to0$ precisely for $D/J\le1$. At higher cost its limit is $(1-J^2/D^2)^2$, about 0.309 for cost 1.5 in hopping units. Mean stored energy at any time is $Df(t)$ and its second moment is $D^2f(t)$. Energy conservation includes the wave and its couplings. The wave may retain a broad energy spectrum as required by [62J](release.md). A common bit gap was chosen. No universal action or microscopic conversion from energy into a count was obtained.

## Three uses of the same geometry

* For two orthogonal projections take input $(\sqrt{0.7},\sqrt{0.3})$. Conditional on a mark the first probability is 0.7 by projection length squared.
* On a qubit take $u_j=(1,e^{2\pi i j/3})/\sqrt2$ for $j=0,1,2$. Put $K_j=\sqrt{2/3}|u_j\rangle\langle u_j|$. The phases sum to zero so the effects sum to identity. For input $u_0$ the squared overlaps are $1,1/4,1/4$. Multiplication by $2/3$ gives the trine weights. Choosing the nearest endpoint instead gives probability one to the aligned exit and fails.
* Prepare the singlet $(|01\rangle-|10\rangle)/\sqrt2$ and apply the binary analyzer at one end. Each opposite joint result has probability $f(t)/2$. The other qubit is opposite conditional on a mark in this basis because the singlet correlations were supplied at the start. With no mark, the singlet is retained on the ideal source and reference. Summing over all local results leaves the other qubit maximally mixed.

The conventional calculation applies the three given sets of Kraus maps directly. That is shorter for the ideal outcome numbers. The line adds the time dependence and the failure criterion of one explicit apparatus. It uses one input state, the output maps, two energy scales and the read time, plus an initially ready memory per outcome and matched leads. No hidden simplex variable is needed. Identical normalized mode intensities can be simulated by classical waves, which can share power continuously across several outputs. Exclusive outcomes here use quantum measurement of the product-basis bits.

## A failed generalization

Keep the trine input orthogonal to the first ray. For $D/J=0.5$ that output is dark to numerical precision. Change only the **second** cost to 1.5. At $t=20$ the first output now has probability **0.091859**, the second 0.250923 and the third 0.656678, with 0.000540 unmarked. A returning wave can change the input direction at the junction. The projection weights alone do not characterize this apparatus. The aligned input also changes, from 0.666541 to 0.740437 at the first output.

## Test and limits

Run **python3 -B junction.py** here. Independent [propagations](junction-tests.csv) use the full memory space on short and selected long graphs, a reduced star with distinct arms and a scalar spectral solution for the matched case. The maximum tested state error is below $8\times10^{-13}$. Short walls alter returns but preserve matched factorization. The [common time curves](junction-series.csv) show finite duration effects. Seed 621232 sets the additional complex instrument and entangled probe. No Monte Carlo estimates enter the probabilities.

**Replay audit, 31 December 2026.** In the [original program](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/blob/07f3b33a929cab06bc74b1e6e1c13d7987e40669/LocalExchange/junction.py), SciPy 1.17 could choose different exponential approximation parameters. The first replay through 65C differed in the data and state check files. The one-norm estimator within the sparse exponential uses the older NumPy random stream independently of the instrument generator. To reproduce the diagnostic, run the original script in a disposable copy with **python3 -B -c "import numpy as np; np.random.seed(17); import junction"**. Vary just that seed over 0 through 19 and compare the saved decimals against the original files. Seeds 7, 17 and 18 changed entries, with maximum absolute changes below $1.1\times10^{-13}$ across both files. Seeding both streams separately with 621232 reproduces both originals. The physical calculation, original tables and $10^{-9}$ tolerance are unchanged.

At time 20 use four settings with 10,000 fresh single excitations each. Register the binary first output, the aligned trine first output, the two opposite singlet coincidences with a reference measurement, and the unequal-cost orthogonal trine first output. Also count no mark and multiple marks in each setting. Include unknown outcomes in the uncertainty budget. For at most 16 rates at sampling tolerance 0.025 the simultaneous failure bound is $32e^{-12.5}$. Reject only for an error above 0.030 if independent calibrations bound total bias per rate by 0.005. Check coherent input direction, contact matrices, relative gaps, time, reflections, preparation purity and joint readout. A discrepancy addresses the finite device. A classical rail simulation alone cannot test exclusivity. This protocol assumes directly readable device bits. Photon counters and their dark events, dead times, efficiencies and coincidence windows would require a separate detector model.
