# 82T · One qubit restores the joint reading

[Index](README.md) · [Prior work and test design](onequbit-protocol.md) · [Program](onequbit.py) · [Data](onequbit-data.csv) · [Gates](onequbit-gates.csv) · [Replay of matrices](onequbit-replay.csv) · [Checks](onequbit-checks.csv) · [Boundary](onequbit-boundary.csv) · [Sharp examples](onequbit-sharp.csv) · [Records](onequbit-records.csv) · [Trials](onequbit-trials.csv) · [Replay](README.md#replay)

A receiver gets the first part of a faint pulse. It has to give up that part before the rest arrives. What should it keep?

For [three equally spaced phases](pulsecut.md), **one qubit plus ordinary information is enough** to perform the best joint measurement. In the example below, the first operation returns a bit and a qubit. The bit chooses the last apparatus. The qubit retains the phase relation that the apparatus needs. Reading that qubit in its storage basis and forgetting the answer breaks the measurement.

This is a statement about ideal operations. The calculation gives the actual matrices for the finite-dimensional signal space. Implementing them on optical pulses is an additional engineering problem.

![Exclusion outcomes with a transferred qubit and with its phase erased. The probability of a wrong exclusion rises from zero to a positive value for every phase.](onequbit.png)

At total mean photon number 0.5 split equally, name one of the three phases to exclude on every trial. The three inputs are equally likely. A wrong exclusion means naming the phase actually sent. The [intact circuit](onequbit-gates.csv) has zero theoretical error. Dephasing the memory in this particular basis gives **13.2546%** error. The [general floor for classical communication](pulsecut.md) is much smaller, 0.223732%. Other classical strategies can do better than breaking this particular circuit.

## A general result

Suppose a known $d$-dimensional subspace of a finite tensor product contains the input. The factors arrive in order. Fix a finite measurement on the subspace before the first arrival. At each stage permit arbitrary operations on the new factor, any retained quantum memory and fresh local auxiliaries. Permit unlimited forward classical information. No entanglement is shared in advance.

For $d\ge2$, **$d-1$ coherent levels suffice between stages, and in the worst case are necessary**. Only the distribution of the prescribed measurement is required, including on arbitrary superpositions and mixtures in the subspace. The dimension counts distinguishable coherent levels in the worst case. The bound in qubits is $\lceil\log_2(d-1)\rceil$. A one-dimensional promise needs only ordinary random sampling. The two-dimensional result is [known](onequbit-protocol.md). The input subspace may contain entangled states. Each local factor is taken finite dimensional, or restricted to a known finite support.

For finitely many positive pieces of a three-phase coherent pulse, the span of the three local candidates in each piece has dimension three. Their full products also span three dimensions. For the specific [82O measurement](sharedtriple.md), a qubit suffices at every cut. If the first portion has mean below $2\log(2)/3$ and some pulse remains, [82S](pulsecut.md) proves that a classical record alone cannot achieve even the optimal affinity. Thus two levels are then minimal. If the first portion reaches the threshold, one can first exclude a state and use the remaining portions for binary comparison, projecting successively onto one surviving hypothesis. This attains optimal affinity with classical memory. This last claim concerns the score, without prescribing the exact measurement on the whole span.

## Why one level can be removed

A positive measurement is a list of positive matrices summing to the identity. Split each into rank-one terms, remembering how to put its labels back together. Write $V$ for the $d$ columns encoding an orthonormal input basis, and $Z$ for rows of desired output amplitudes. Initially $V^\dagger V=Z^\dagger Z=I_d$. A row $z_j$ contributes the effect $E_j=z_j^\dagger z_j$.

After each classical history keep **unnormalized** columns $V$ and target rows $Z$ satisfying just
$$
 V^\dagger V=Z^\dagger Z.
$$
The columns can lose independence. Let the current local space, including incoming memory, have dimension $m$. The untouched systems sit in the other factor. Seek a list of effects $A$ on the current space and nonnegative weights $c_j$ on the desired answers obeying
$$
 V^\dagger(A\otimes I)V=\sum_j c_j E_j .
 \tag{1}
$$
Start with one item $(I_m,\mathbf1)$. Split it into items that sum back to it in **both** entries. The point is that the first operation can change the relative weights of answers whose meaning is already fixed.

1. Suppose an item has rank $r=\mathrm{rank}(A)\ge d$ and $s\ge2$ positive weights. Vary $A$ by a Hermitian matrix on its support and vary those weights. This gives $r^2+s$ real variables. Preserving (1) and the trace of $A$ costs at most $d^2+1$ real equations. Since $r^2+s>d^2+1$, a nonzero direction exists.
2. Move both ways along this direction until positivity fails at the next increment. The endpoints exist. A nonzero trace-zero matrix perturbation has both signs. If only coefficients move, nonzero target effects force both signs in their increments by taking traces in (1). Drop zero target rows at the outset. The initial point is a convex combination of the two endpoints. Multiply each endpoint, including its coefficients, by its convex weight to give two items summing to the original. Each child has smaller rank or fewer positive coefficients. The split terminates in finitely many steps.
3. If only one coefficient remains, the right side has rank at most one. Spectrally split $A$ into rank-one pieces. Their positive images on the left sum to a rank-one matrix, hence each is a nonnegative multiple of that same effect. Assign the coefficients accordingly. A zero right side gives only zero images. These branches require at most one level.

Every resulting $A_h$ factors as $K_h^\dagger K_h$ with at most $d-1$ rows in $K_h$. Their sum as effects is the identity. This is a physical local instrument. Supply the index $h$ classically and retain the output vector of $K_h$ as memory. The child columns and target are
$$
 V_h=(K_h\otimes I)V,\qquad (Z_h)_j=\sqrt{c_{hj}}z_j .
$$
Equation (1) gives equal Grams again. Repeat on the next factor with the same original $d$ coordinates. No division by a branch probability occurs.

At the last stage, $V x\mapsto Z x$ is a well-defined isometry on the column span by the Gram equality, even with a kernel. Measure its output coordinate. Extend the measurement arbitrarily on the orthogonal complement. Summing over the flags recovers every desired effect because each split preserved the coefficients. This proves the upper bound simultaneously at all cuts.

There is a real cost in classical information and transient local space. In the simulated three-part case of mean 0.25 the unoptimized instrument has 36 final histories and a local operation on up to six levels. Two levels suffice only **between** operations. This construction assumes exact local control.

## A family that forces the bound

For $d\ge3$ consider the real space of Hermitian matrices
$$
 \mathcal S=\{tI+|0\rangle\langle v|+|v\rangle\langle0|:
          t\in\mathbb R,\ v\in\mathbb R^d,\ v_0=0\}.
$$
Every nonzero positive member has $t>0$ and eigenvalues $t+\|v\|,t-\|v\|$ and $d-2$ copies of $t$. Its rank is at least $d-1$. We now build $d$ orthonormal bipartite states whose perfect discrimination requires that **each** early effect belong to this space.

Choose a real Hilbert–Schmidt orthonormal basis for $\mathcal S^\perp$ in the Hermitian matrices. There are $d(d-1)$ elements. Pair them as $H_{ij},L_{ij}$ for $i<j$. Construct states
$$
 |\psi_i\rangle=\sum_{a=0}^{d-1}|a\rangle|b_{ia}\rangle
$$
by prescribing the Gram of the $d^2$ late vectors. Diagonal blocks are $I/d$. For $i<j$ set
$$
 \langle b_{ia}|b_{jb}\rangle
 =\epsilon(H_{ij}+i_{\rm im}L_{ij})_{ba},\qquad
 \epsilon=\frac{1}{2d\sqrt{2d(d-1)}} ,
$$
where $i_{\rm im}=\sqrt{-1}$ and the reverse blocks are adjoints. The off-diagonal perturbation has Frobenius norm $1/(2d)$, less than the smallest eigenvalue of the block diagonal. The Gram is positive definite, so the late vectors exist in dimension $d^2$. Tracelessness of the basis matrices makes the states orthonormal.

Any early operation transmitting $k$ levels can be refined by revealing a Kraus index. This can only assist the final observer. On that branch write $A=K^\dagger K$, of rank at most $k$. Each input has the same branch probability $t=\mathrm{tr}(A)/d$. For $i<j$ its unnormalized conditional overlap is
$$
 \langle\psi_i|(A\otimes I)|\psi_j\rangle
 =\epsilon\,\mathrm{tr}\big[A(H_{ij}+i_{\rm im}L_{ij})\big].
$$
All overlaps must vanish for perfect identification. Thus $A\in\mathcal S$, proving the lower bound on transmitted dimension. It is attained here by the two explicit effects $(I\pm |0\rangle\langle1|\pm |1\rangle\langle0|)/2$ with matching signs. The late observer then receives orthogonal alternatives.

**A quantitative check.** If $k\le d-2$, normalize each nonzero effect to trace $d$. Its orthogonal projection onto $\mathcal S$ has $t=1$. On the plane of any two independent kernel vectors of the normalized effect there is a unit vector perpendicular to $|0\rangle$. Its expectation of the projection is one, so the Frobenius distance to $\mathcal S$ is at least one. Parseval now gives at least $\epsilon^2$ for the sum of squared **normalized** conditional pair overlaps. For individual conditional identification errors $e_i$, restricting to any pair and mapping other guesses to one of those two gives
$$
 e_i+e_j\ge1-\sqrt{1-|\langle u_i|u_j\rangle|^2}
 \ge |\langle u_i|u_j\rangle|^2/2
$$
by ordinary equal-prior binary pure-state discrimination. Here $u_i$ are the conditional unit vectors. Sum over pairs and average over the label-independent branches. The uniform-prior error is at least $\epsilon^2/[2d(d-1)]$ for *all* such smaller memories. For $d=3$ this is $1/5184$. The result also covers continuous flags by using a density of the local instrument with respect to the trace of its Choi measure and refining into Kraus rows almost everywhere. The bound concerns identification for this constructed code. Its constants do not describe the optical exclusion test.

**A boundary where the task changes.** Put an arbitrary $d$-level input entirely in the first part and append a fixed late state. If every measurement can instead be requested *after* the split, require perfect recovery of both a basis measurement and its discrete Fourier basis measurement. Every refined early effect must be diagonal in both bases by orthogonality of the conditional alternatives. Such an effect is scalar because each Fourier vector has all entries nonzero. Every nonzero branch needs rank $d$. This rules out interpreting the smaller register as a faithful encoding for general later questions.

## Independent checks and a finite test

Run `python3 LocalExchange/onequbit.py` in the [recorded environment](README.md#replay), seed 82020. The algorithm solves the real perturbation constraints by singular value decomposition and computes the physical instruments. It passes full columns through them and checks all matrix elements of the resulting effects. The [six optical tests](onequbit-data.csv), [twelve random subspace tests](onequbit-checks.csv) and [three fixed-late-state controls](onequbit-boundary.csv) pass $10^{-8}$, including local completeness and 100 superposition checks per case. [Independent examples](onequbit-sharp.csv) realize the Gram construction by Cholesky factorization for $d=3,\ldots,7$, recover $d^2-d$ independent real constraints and try 45,000 random lower-rank effects. These samples check the algebra. The dimension result rests on the proof.

To replay the half-photon example use the [exported complex entries](onequbit-gates.csv). Each portion uses as basis the three orthogonal normalized photon-number residue sectors of a phase-zero coherent state of mean 0.25. In that basis a candidate column is $(\sqrt{q_k}\,\omega^{ki})_k$, $q_k$ its Poisson residue probabilities. Apply the two first matrices as one instrument with two possible flags. Apply the last matrix selected by that flag to the qubit tensored with the late basis, in that order. Final rows 0, 1, 2 exclude labels 2, 0, 1. Rows beyond 2 complete the meter off the predicted span and are assigned to report 0. This convention matters in the broken control. The [independent replay](onequbit-replay.csv) reads the rounded entries, recovers the local basis by a roots-of-unity filter and evaluates complete effects on all nine input coordinates. Maximum probability disagreement is below $5\times10^{-14}$, full-space completeness error below $9\times10^{-14}$. Other singular vector conventions can change the gates and the broken control. Tiny simulated probabilities at theoretical zeros are roundoff.

Use the [82S design](pulsecut.md) unchanged. Count wrong exclusions or missing results on all 2,992 independent uniformly randomized trials, rejecting the calibrated classical-communication restriction at at most one error. The assumed absolute bias allowance is 0.000020, with size below 1% and ideal joint power above 99.8%. The [simulation](onequbit-trials.csv) repeats each condition 30,000 times. Gate error, phase drift and leakage outside the assumed input modes must be bounded separately. A finite-level emulator must supply the same two product factors with a concealed common label and forbid uncounted paths across the cut. The trial count does not by itself verify any of those assumptions.

**Assessment.** The geometric simplification is to count directions in which a positive matrix can move without changing the required final probabilities. This replaces a search over complete feedback networks for a worst-case memory bound. It uses standard complex amplitudes, the tensor product and the usual positive measurement law throughout. It gives neither a universal amount of action nor a cause for individual events. The next physical issue is how the answer changes with a finite phase reference and number-conserving operations.
