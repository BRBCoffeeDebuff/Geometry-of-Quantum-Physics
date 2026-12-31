# 29K · Exact normalization for restricted reversal

[Explanation](reverse.md) · [Protocol and earlier results](reverse-protocol.md) · [Code](reverse.py)

The key physical question is how much of the wave the successful output has to preserve. A device that estimates an average with no phase information can be inadequate for sending a wave back through another interferometer.

## 1. Specify the output before counting successes

Let an instrument on n visible input and n visible output levels have Kraus matrices $K_{bj}$, where b is a readable flag and j an inaccessible index. Assume $\sum_{bj}K_{bj}^\dagger K_{bj}=I$. Fix dimensionless $w_b>0$, with $W=\max_b w_b$. For the thermal application $w_b=e^{\beta\cdot r_b}$. In spinless time-reversed bases the requested **unnormalized** result for each flag is

$$
D_b(\rho)=w_b\sum_j K_{bj}^{T}\rho\,\overline{K_{bj}}.
$$

It is the transpose of the Kraus matrices that matters. It equals the adjoint with complex conjugations at both ends. For a known matrix one could implement either. The corresponding unknown-channel tasks differ [even in feasibility](reverse-protocol.md). Unitary rotations of j have no effect. This general target includes instruments with hidden flags, though a microscopic reverse may require access to each hidden state. It need not invert the forward dynamics.

Allow a separate failure output, counted on every attempt. Success b must give $D_b(\rho)/c$ including its trace. Use the same positive c for all admissible inputs, and in the unknown case for all instruments. Increasing c simply allows extra independent rejection. The total probability of success is $\operatorname{Tr}(\rho H^T)/c$ where

$$
H=\sum_{bj} w_b K_{bj}K_{bj}^\dagger .
$$

It may vanish. The ceiling c is the mean number of independent attempts only when the numerator is one. A single unknown state cannot just be copied for retries. Rescaling every weight rescales c by the same factor, leaving the physical probability unchanged.

## 2. Known instrument

For all inputs, the exact minimum c is $\|H\|_\infty$. Necessity follows by testing a maximal eigenstate of $H^T$. Sufficiency follows by using $\sqrt{w_b/c}\,K_{bj}^T$ and a failure Kraus matrix $\sqrt{I-H^T/c}$. For $w_b=1$, trace preservation of the unscaled reverse is exactly unitality of the summed forward operation, $\sum K_{bj}K_{bj}^\dagger=I$. This concerns reproduction of the transposed operations, not any one microscopic implementation.

Suppose $\rho=\sum_l P_l\rho P_l$ in known disjoint groups of basis states. It suffices to dephase across blocks before applying the operations. In the previous construction use Kraus matrices $\sqrt{w_b/c}K_{bj}^TP_l$ and complete the sum by a failure. The optimum becomes $\max_l\|P_l H^T P_l\|_\infty$, by testing a maximal eigenstate inside each block. These statements also hold on states entangled with a reference when the same dephasing leaves the joint state unchanged. For a single fully specified input and no reference the least normalization is just the desired total trace, if positive. It can be reached by direct preparation. When that trace is zero one may always fail.

For an unweighted reset to a pure state v, $H=n|v\rangle\langle v|$. Equal intensities in all bins give c equal to the largest block size, yet a reset into one named bin costs n for every grouping. A basis change of the promise matters. A consistent change of coordinates on all operators and states does not. In particular a flat pure reset and an unpolarized reset agree on the total success numerator for every diagonal input even though their unrestricted ceilings are n and 1.

## 3. Unknown apparatus, one use

Let $k=\max_l\operatorname{rank}P_l$. The minimum universal scale is

$$
\boxed{c_{\rm one}=nkW.}
$$

This allows arbitrary ordinary preparation and measurement with an ancilla and one call to the forward instrument. The input to be reversed is supplied as a quantum state. There is no description of its amplitudes and no extra copy. For a full block this is the gate teleportation scaling. For a classical record, $k=1$, it can be read as uniform forward launches followed by equality testing.

**Construction.** In the prescribed bases let $|\Omega_l\rangle=\sum_{i\in l}|i,i\rangle$. Prepare $n^{-1/2}\sum_i|i,i\rangle$ and pass the second half through the apparatus. After reading flag b measure the following success effect on the outgoing half and the supplied reverse input,

$$
F_b=\frac{w_b}{kW}\sum_l|\Omega_l\rangle\langle\Omega_l|.
$$

The summands are orthogonal with nonzero eigenvalues equal to block sizes, so $0\le F_b\le I$. Contracting with $\langle\Omega_l|$ leaves the first half with amplitude $K_{bj}^TP_l|\psi\rangle/\sqrt n$ for an input vector $\psi$. Summing the density matrices gives $D_b(\sum_l P_l\rho P_l)/(nkW)$. The contraction is linear on an untouched external reference as well. No coherent superposition of records or Kraus indices is required.

**Sharpness.** Among all possible forward devices include those that discard the input, emit an arbitrary unknown state $\sigma$ and announce a flag with weight W. The target success probability is $nW\operatorname{Tr}(\rho\sigma^T)/c$. A single use gives only one specimen of $\sigma$ independent of the reverse input. Any circuit, even with prior processing of the reverse input and ancillary systems, therefore induces one effect $0\le F\le I$ on $\rho\otimes\sigma$. For both states supported in a largest block,

$$
\operatorname{Tr}[F(\rho\otimes\sigma)]
=\frac{nW}{c}\operatorname{Tr}(\rho\sigma^T).
$$

Product density matrices span the Hermitian operators on that block pair. Thus the compression of F there must equal $(nW/c)|\Omega_l\rangle\langle\Omega_l|$, whose largest eigenvalue is $nkW/c$. This proves necessity even for reproducing only the success probability for every allowed input. It uses arbitrary replacement devices. A smaller family may admit a cheaper method.

**One described input.** With known $\rho_*$ and no external reference, use the effect $w_b\rho_*^T/(W\|\rho_*\|_\infty)$ on just the forward output. The retained half has exactly the desired subnormalized state for $c=nW\|\rho_*\|_\infty$. This is optimal by a replacement device outputting a maximal eigenvector of $\rho_*^T$. Knowing a classical distribution in full is a stronger resource than receiving one unknown basis label. At $\rho_*=I/n$, $c=W$.

**Failure outside the promise.** For a transparent wire and $\psi=(|1\rangle+i|6\rangle)/\sqrt 2$, each nontrivial partition in the table drops a matrix element of modulus 1/2. The success probability is still exactly the one expected for that partition. A measurement projecting back onto $\psi$ after success returns it only half the time. Success rates alone miss this error.

## 4. Checking the thermal contribution without a reverse

Let $L(y,b|x)$ be the forward probabilities at the fixed input and output energy bases. For a uniform forward input, the observed joint law is $J(y,b)=\sum_x L(y,b|x)/n$. Put $p_y=e^{-\beta\cdot E_y}/Z_\beta$. A direct change of weights gives

$$
\Gamma=\sum_{yb}J(y,b)n p_y w_b
=\sum_{xyb}p_x L(y,b|x)e^{-\beta\cdot(E_y-E_x-r_b)}
=\operatorname{Tr}(\rho_\beta H).
$$

With $G=\Gamma-1+\beta\cdot\langle Q-r\rangle_\beta$ this is exactly [29J](memory-proof.md). Use the thermal mean from a separate preparation. The simplest classical calculation is the same sum. No reverse is performed and no detailed balance of the apparatus is needed. The forward transition law must be stable across preparations, including any hidden memory. The result also follows from [Song et al., Eq. (14)](reverse-protocol.md) by weighting the record. The weight needs only the final energy and report. Full support, known multiplicities, the partition function and simultaneous access to those two outputs matter.

The single-shot range $[n p_{\min}w_{\min},n p_{\max} W]$ is tight for a bounded unbiased estimator applicable to every instrument. Consider deterministic preparations of the minimizing or maximizing output and flag. No smaller interval contains both expectations. The upper endpoint can be large even though the target is near one. The [tables](reverse-thermal.csv) give 47.936 at row A for the 48-state example. A fit using known matrices is a calculation of the answer, with no independent calibration value.

**Cheaper support test.** If the inferred input energy $E_y-r_b$ is absent, the label is certainly wrong under the assumed endpoints. For a positive label with final named receiver below one unit, that receiver would have started negative. The two forward quarter swaps trigger this event, each with probability $1/48$ under uniform inputs. Both reverse moves imply physically allowed initial energies and so escape. With a meter that always reports zero, $E_y-r_b=E_y$ is always allowed. [The numerical null](reverse-cost.csv) covers only the specified support violation.

## 5. Independent checks and resources

The [solver](reverse.py) tensors the density matrix after an entangled input with the supplied wave. It implements the joint effect, traces both measured systems and compares every output entry with direct Kraus transposition. Separate runs [retain a two-state reference](reverse-reference.csv), rotate the [unread index](reverse-hidden.csv) and [break the group promise](reverse-broken.csv). Sizes 2–6 and random complex instruments use seeds 2912111 and 2912112. Exact sums, no time integration, tolerance $10^{-9}$. See [record](README.md) for replay. The binomial design concerns possible experiments. It is independent of numerical precision.

The one-call construction adds an entangled pair of dimension n per half and a calibrated joint projection. Failures consume the state. It eliminates the need to prepare the old apparatus in reverse. It does not erase the old memory for free, provide an inverse for an arbitrary noisy process, produce a causal arrow, or derive outcome probabilities from a distance.
