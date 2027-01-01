# 73D · Predicting the fate of a pair from one incoming label

[Index](README.md) · [Prior work and test design](pairprediction-protocol.md) · [Program](pairprediction.py) · [Data](pairprediction-data.csv) · [Sectors](pairprediction-sectors.csv) · [Filter](pairprediction-filter.csv) · [Power](pairprediction-power.csv) · [Trials](pairprediction-trials.csv) · [Replay](README.md#replay)

**How well must a receiver handle two arrivals if we have only tested one?** Consider a device that almost always takes an incoming excitation and leaves a blank. If it does so by spending a lot of extra energy, it may put itself in a state where a second input will fail. A thermal calibration can check for this trap.

Use two time slots. In one alternative the labels arrive as 1 then 2. In the other they arrive as 2 then 1. Give the alternatives equal amplitudes with opposite signs. If both histories end identically on success, the two amplitudes cancel. The device cannot then give two blanks. If it stores the histories in perpendicular states, there is no cancellation.

![Minimum probability of two blanks from a single-input flag rate. The other panel compares a phase reversal of the incoming pair for three types of storage.](pairprediction.png)

At a gap of $\log4$ thermal units our **simulated** single-input calibration predicts at least 97.90% two-blank outcomes for an eight-step ordered memory. On an independent set of 100,000 pairs, 99,372 gave two blanks. The proof needs neither the number of steps nor a model of the storage mechanism. It does require identical contacts, a thermal start, two calibrated labels, a common blank and one-sided energy accounting.

## One bit in, one prediction out

Use [73C's setting](keeporder.md) with two excited labels at gap $\Delta$ and a blank. For a fresh receiver $\rho=e^{-\beta H}/Z$, choose label 1 or 2 with equal probability. Apply U once. Flag either a nonblank or a blank accompanied by a **positive** change of combined energy exceeding $h/\beta$. Record every launch. Use the ideal two-time projective energy probabilities with the interaction off at each end. Let d be the probability of this flag. Negative work of arbitrary size need not be resolved. This removes the adjoint calibration for the following forward prediction. The [reverse counterexample](upward.md) still applies.

On a separate trial start a fresh receiver with the same thermal preparation. Apply U in each of two time slots, with no receiver reset, no energy measurement in between and no extra dynamics beyond the calibrated contact. Use
$$
 |\Psi_\pm\rangle=(|1,2\rangle\pm|2,1\rangle)/\sqrt2 .
$$
Read both outgoing blanks. Neither a failure on the first nor a failed preparation can be dropped. Timing distinguishes the two slots. The minus sign refers to label amplitudes in those slots, with no change of particle statistics or causal order.

Put $s=\beta\Delta$, $k=e^{s+h}$. For **either** sign,
$$
 \boxed{\quad P_\pm\ \ge\ \max\{0,\,1-(1+k+\sqrt{1+k^2})d\}.\quad}
$$
The coefficient grows rapidly for a cold receiver. The proof yields a sufficient bound and does not claim an optimal constant. At the same gap, a very cold preparation gives little information about levels occupied only after the first pulse.

### Ordinary calculation beside the bound

If the receiver is specified, put $B_i=\langle0|U|i\rangle$ and $A=\sqrt\rho$. The ordinary two-slot calculation is just
$$
 P_\pm=\tfrac12\|(B_2 B_1\pm B_1 B_2)A\|_2^2 ,
$$
where the norm is Hilbert–Schmidt. This commutator comparison has [established antecedents](pairprediction-protocol.md). The problem here is to bound it **without knowing the blocks**. Commutation makes $P_-=0$. The model storing full words succeeds on any initial word at least two places below its capacity. At depth eight with $r=e^{-s}=1/4$ it gives
$$
 P_-=P_+=\frac{\sum_{n=0}^{6}(2r)^n}{\sum_{n=0}^{8}(2r)^n}
 =.99412916\ldots .
$$
An incoherent mixture of the two orders gives this same number for the ordered model. High success alone cannot prove that a coherent source was prepared.

## Proof of the prediction

Let $F=[B_1\ B_2]$ be the row of successful operations, a contraction by unitarity. Write the one-shot nonblank probability as $\delta=1-\sum_i\|B_i A\|_2^2/2$. Write f for the unconditional probability of a blank with excessive positive work, so $d=\delta+f$. The first blank on either pair has probability $1-\delta$ by its reduced input state.

**A frequency filter used only in the proof.** In a receiver energy basis define $x_{ji}=\beta(E_j-E_i)-s$, using i and j here as energy indices. For each label l define
$$
 (C_l)_{ji}=e^{-|x_{ji}-h|/2}(B_l)_{ji}.
$$
This filter preserves the row contraction. Indeed $e^{-|u|/2}$ is the characteristic function of a centered Cauchy variable of scale $1/2$. Average the simultaneous rotations
$$
 e^{-it(s+h)} e^{it\beta H}B_l e^{-it\beta H}
$$
over this one variable for both labels. Each rotated row has the same norm. The weak integral is a contraction even for unbounded H. The apparatus need not synthesize these rotations. Deleting all matrix elements above threshold instead can increase the norm. For a two-level Fourier matrix the triangular truncation gives 1.14412 from an initial norm of one. See the [failed control](pairprediction-filter.csv).

The Gibbs ratio gives the useful asymmetry
$$
 (\sqrt k A C_l)_{ji}=\min(1,e^{h-x_{ji}})(B_l A)_{ji}.
$$
All entries with $x_{ji}\le h$ are reproduced exactly. Entries with larger work are attenuated by a factor between zero and one. Thus $\sum_l\|B_l A-\sqrt k A C_l\|_2^2/2\le f$. This is where the thermal assumption and signed choice enter. In particular the filter does not magnify very negative work.

**Pay for a second failure.** After the first blank write the two remaining label components as a column
$$
 W_\pm=\frac{1}{\sqrt2}\begin{pmatrix}\pm B_2 A\\ B_1 A\end{pmatrix}.
$$
For $Q=I-F^\dagger F$, the joint probability of a first blank and second failure is $\|Q^{1/2}W_\pm\|_2^2$. Replace $W_\pm$ by $\sqrt k(I_2\otimes A)V_\pm$ where $V_\pm=(\pm C_2,C_1)^{\mathsf T}/\sqrt2$. This column is a contraction because each block is, and the error in Hilbert–Schmidt norm is at most $\sqrt f$. Since $\|Q^{1/2}(I_2\otimes A)\|_2^2=2\delta$,
$$
 1-P_\pm\le\delta+(\sqrt f+\sqrt{2k\delta})^2 .
$$
The largest eigenvalue of the two-by-two quadratic form in $(\sqrt\delta,\sqrt f)$ with diagonal $(1+2k,1)$ and off-diagonal $\sqrt{2k}$ is $1+k+\sqrt{1+k^2}$. This proves the one-bit version. The argument also works at any relative phase of the two alternatives.

### What this simplifies in the previous test

For the [commuting ceiling](keeporder.md), put $r'=1/k$. With $\Phi(X)=\sum_l B_l X B_l^\dagger$, let $R=\sqrt{r'}[B_1 A\ B_2 A]$ and $T=A[C_1\ C_2]$. Then $TT^\dagger\le\rho$, $\|R-T\|_2^2\le2r'f$, and the trace of the negative part of $\rho-r'\Phi(\rho)$ is at most $2\|R\|_2\|R-T\|_2$. The same word-count proof now gives, on commuting blocks,
$$
 1-\delta\le(1-r'/2)\{1+4r'\sqrt{(1-\delta)f}\}.
$$
Thus the reverse arm can also be omitted there if the signed energy check is available. A large f can make this estimate uninformative. At h and f both zero this recovers the sharp .875 ceiling at the main gap. The direct pair prediction answers a different question about the size of a measurable event.

## Controls that could have broken the explanation

* **Too much supplied energy.** A symmetric three-step receiver with spacing 13 thermal units blanks .99999887 of single inputs at nominal probe gap $\log4$. Its minus-pair success is zero. A frequency check confined to the source misses this trap. The signed work flag catches every nominal success.
* **Relative phase.** At depth three the normalized symmetric storage of [73C](keeporder.md) gives minus and plus probabilities 0 and .76190. Multiplying storage of label 2 by $(-1)^{n_1}$ interchanges those values with identical single-input probabilities. The incoherent mixture gives .38095 for both devices. The ordered receiver gives .8 for each sign. A controlled phase scan checks the coherence premise separately.
* **Independent reset.** Replacing the receiver between contacts gives $a^2$ for these symmetric-in-label controls, where $a=1-\delta$. This is .99609 for ordered storage at depth eight. Such a reset need not violate a lower bound. The experiment cannot certify uninterrupted memory by a positive result. Changes in coupling can break it, as the sensitivity calculation below shows.
* **Other controls.** The [matrices](pairprediction-data.csv) include idle dynamics, offset energies on both sides of the threshold, lower temperature, energy basis rotations, and 30 independent unitary examples. An exact threshold tie uses the inclusive good side. A real measurement near that edge requires the tolerance allowance.

## Decision rule and reproducibility

Flag above measured .02 with .005 maximum dimensionless error except on at most .00002 probability, including hidden misses. Use $h=.025$. Take an exact one-sided upper binomial bound on d from the observed flags plus .00002. Compare the resulting lower prediction with the one-sided upper binomial limit on two blanks plus .001 for pair preparation, registration and classification. Allocate .0005 to each tail. Reject the shared apparatus model only for a strict violation. The pilot and phase controls do not choose the setting. A violation should first trigger checks of equilibrium, signed work, shared couplings, losses, the two slots and any intervening dynamics. An unaccounted environment can act as memory.

With 175 flags out of 100,000 the [simulated ordered calibration](pairprediction-trials.csv) gives $d\le.0022490$ and $P_-\ge.979033$. The held-out sample gives an upper bound .99551, consistent. On the symmetric control the prediction is zero, also consistent. The [power check](pairprediction-power.csv) uses only fixed model probabilities. For ordered storage, at most 242 calibration flags suffice to guarantee .97207 or more. Under an altered second contact that idles independently in 5% of trials, the true probability is .94442. At most 96,931 two-blank outcomes would then suffice for rejection on that calibration event. The joint probability of these sufficient events exceeds .999 at the assumed worst biases. This calculation tests an engineered defect. It provides no evidence of such an effect in light.

Run `python3 -B LocalExchange/pairprediction.py` with the [recorded versions](README.md#replay), seed 73004. Direct evolution on two slots and a purification agrees with block products, and the [independent occupation sums](pairprediction-sectors.csv) agree at small cutoffs. All checks pass the $10^{-9}$ criteria and the sampling tolerance. No grid points are experimental trials.

**Assessment.** One signed bit predicts a different experiment without calibrating the receiver's internal basis or its reverse. The bound is conditional on a physically specified energy meter and common quantum instrument. It does not supply a microscopic origin for either. The next question is whether the same successes constrain an actual geometric measurement of the order retained in the receiver, beyond the rate of two blanks.
