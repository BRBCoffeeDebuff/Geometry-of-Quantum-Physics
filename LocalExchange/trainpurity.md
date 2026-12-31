# 68W · Two pulses can hide a reused memory

[Index](README.md) · [Prior work and test design](trainpurity-protocol.md) · [Program](trainpurity.py) · [Data](trainpurity-data.csv) · [Controls](trainpurity-controls.csv) · [Trials](trainpurity-trials.csv) · [Replay](README.md#replay)

**One two-level memory can make two successive pulses look exactly as if each had a fresh path marker. It cannot do that for three.** This holds even when each pulse considered by itself looks perfectly mixed for as long as we keep going. The evidence for reuse sits in the correlations among the outgoing pulses.

Launch a train of balanced two-route waves. Make a second train independently in the same way. In a quantum implementation measure whether exchanging the complete trains gives the plus or minus sign. With an independent perfect route marker on every pulse, the minus rate for trains of four is **46.875%**. With a closed two-level memory the rate is **at most 37.5%**. We never need to look inside that memory.

![The joint purity stops falling once the memory runs out of room. A memory that starts less mixed has a higher floor](trainpurity.png)

Here purity means the mean exchange sign, one minus twice the minus rate. A completely mixed train of n two-route pulses has purity $2^{-n}$. A pure state gives one. The existence of a memory limit, the optical circuit and the way to measure purity all have [prior results](trainpurity-protocol.md). The useful point is that **one fixed interaction** can meet the limit at every length, and that meeting it need not create even a single legible mark.

## The bound and what is missing

Fix a pure input train and an initially independent memory M of dimension d in state $\sigma$. The evolution into the collected train T and the final memory is isometric. Include any unobserved routing, timing or control registers in d. No other sink, fresh random choice, uncontrolled phase or discarded emission is allowed. A reference R can purify the initial memory but cannot interact afterwards. Write $\rho_{MR}$ for the final joint state of memory and reference. With squared Frobenius norm,
$$
 \operatorname{tr}\rho_T^2
 =\operatorname{tr}\rho_{MR}^2
 =\frac{\operatorname{tr}\sigma^2}{d}
 +\left\|\rho_{MR}-\frac{I_M}{d}\otimes\rho_R\right\|_F^2.
$$
The first equality follows from the Schmidt decomposition of the final pure state. For the second, the cross term vanishes by tracing out M. The unchanged reference has the initial memory spectrum. This is the squared-error form of the [known partial trace inequality](trainpurity-protocol.md). Equality at the memory floor requires both uniform final memory and its independence from R. In particular the purity is at least $1/d^2$, and also at least $2^{-n}$ on the stated signal space. Extra accessible modes preserve the memory floor but change the signal dimension.

## A stationary construction that meets it

Use $d=2^k$ with k two-level cells in a ring. On each pulse take the first cell, apply the sign reversal $Z=\operatorname{diag}(1,-1)$ if the pulse is on route 1, apply the Hadamard H to that cell, and send it to the back. The pulse leaves without changing routes. All labels stay coherent. The same device acts at each step.

For a fully mixed memory the conditional transformations associated with words of up to $2k$ route bits are orthogonal in the matrix inner product. Indeed the cell order is a common permutation. Each cell sees zero, one or two bits. For one bit the two matrices are H and HZ. For two successive local bits $a,b$ the product is $HZ^bHZ^a=X^bZ^a$, with X the bit flip. The four products are orthogonal by their traces. Different words differ on at least one cell. The outgoing density matrix entries for route words $s,t$ are $2^{-n}\operatorname{tr}(U_s\sigma U_t^\dagger)$. They are diagonal with equal entries. This also dephases arbitrary input amplitudes over the words up to this length.

After $2k$ pulses averaging all the cell products makes the memory completely mixed and independent of the reference **for any initial memory state**. To see this, expand a memory matrix in tensor products of Pauli matrices. Averaging conjugation by the four local products kills each nonidentity factor. Each subsequent memory channel is an average of unitaries and preserves this result. Thus for a fully mixed start,
$$
 P_T=\max(2^{-n},4^{-k})
$$
for all n, and for a general start $P_T=\operatorname{tr}\sigma^2/d$ once $n\ge2k$. The sharp claim concerns powers of two. It does not classify shorter runs for arbitrary spectra.

With a fully mixed start, every conditional memory state $U_s I U_s^\dagger/d$ is the same. A reader with that memory alone learns **nothing** about a chosen classical route word. Each individual emerging pulse is completely mixed since the memory just before the pulse is uniform and $\operatorname{tr}Z=0$. Previous outputs can remain correlated with it. Looking at those correlations is essential. The calculation uses no fixed energy gap. With degenerate modes the internal unitary can commute with the free energy while still changing interference. The power to run and reset an actual controller is unspecified.

## One comparison with losses

For two independent copies of $\rho_T$, exchange has expectation $\operatorname{tr}\rho_T^2$ by expanding the swap in an orthonormal basis. Exchange of the complete trains is the product of exchanges of matching pairs. Measure the four commuting signs and count their product once. In a two-route qubit implementation each local antisymmetric outcome corresponds to the singlet subspace. Test the pair measurements on known symmetric and antisymmetric states. Check input purity, phase stability, identical preparation of the two devices, losses and any carrier modes that might carry information away. In a classical wave simulation one can infer the same trace from a normalized coherence matrix or squared overlap of independent unit wave vectors. A binary count of exchanged quantum systems needs an instrument rule beyond that wave calculation.

Use 3,600 independent pairs of four-pulse trains. Score one only for a certified minus product. Score all unresolved trials zero. Reject the closed $d\le2$ model if the mean exceeds .416875. Allow at most .01 absolute upward score bias. On the fresh alternative allow .01 downward measurement bias plus at most .01 of all trials erased, even adversarially. Erasure cannot raise the null score. Each one-sided Hoeffding risk is bounded by $\exp[-2(3600)(.031875)^2]<.000666$. The high detection efficiency required for that power is a real limitation. Missing energy or uncounted launches invalidate the calibration.

A source can fake the signal by delivering two orthogonal trains in random order instead of independent draws. Each marginal can be an equal mixture of just two states with purity .5. The minus rate is then .5 rather than .25. This is why the pairing assumption matters. A memory reset or an unobserved loss channel also defeats the closed-device inference. Rejection would constrain what left the chosen boundary. It would not identify a written bit, a thermodynamic cost or a failure of quantum mechanics.

The program evolves the wave plus purification, computes the complementary residual, swaps the individual pairs explicitly through length four and checks the single-pulse states. It includes the zero coupling and fresh-tag controls, three memory ring sizes, arbitrary mixed initial states, 240 general isometries and basis changes. The largest swap discrepancy on those random cases is below $4\times10^{-16}$. Seed 68023, algebra tolerance $10^{-9}$ and 30,000 simulated batches per case checked to five standard errors. Exact matrix multiplications have no time step.
