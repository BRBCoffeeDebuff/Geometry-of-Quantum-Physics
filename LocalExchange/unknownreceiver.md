# 73A · A ladder from the ability to accept an excitation

[Index](README.md) · [Prior work and test design](unknownreceiver-protocol.md) · [Program](unknownreceiver.py) · [Data](unknownreceiver-data.csv) · [Run law](unknownreceiver-counts.csv) · [Caps](unknownreceiver-caps.csv) · [Precision](unknownreceiver-precision.csv) · [Trials](unknownreceiver-trials.csv) · [Replay](README.md#replay)

**A receiver that always accepts one known amount of energy must have somewhere to put the next one.** Test an excited atom on a receiver in thermal equilibrium. Require the atom to finish in its ground state and the combined energy to stay unchanged. In the exact limit every thermally possible starting state must work. Repetition carries each state up a ladder of orthogonal states. The bottom can have many independent starting points.

There is a way to check this geometry. Start again in equilibrium. Send fresh ground-state atoms through the reversed interaction until one comes out still in its ground state. If the reference gap equals $\log4$ thermal units, the ideal chance of extracting at least one excitation is 1/4, at least two is 1/16, and at least three is 1/64. The same receiver is used throughout a run. No measurement of its internal level is needed during that run.

![A complete exchange and an ordinary square-root interaction conserve the same energy. The first almost always succeeds on the thermal input, while the second leaves a visible fraction of atoms excited. Reverse extraction counts differ.](unknownreceiver.png)

**The catch is the word “always.”** A 12-level receiver in our calculation fills up only about once in 5.6 million excited launches. It gave no flags in 100,000 simulated trials of the mixed test. It has a top. A finite experiment can bound a probability law and the error of a representation. It cannot certify an infinite physical ladder.

## What goes into the test

The receiver has an unknown Hamiltonian H and faithful Gibbs density $\rho=e^{-\beta H}/Z$ at positive inverse temperature $\beta$. Include all relevant environment and memory in the receiver. The reference is a separately calibrated two-level atom with gap $\Delta>0$. Let
$$
 s=\beta\Delta,\quad q=e^{-s/2},\quad r=q^2,\quad g=1/(1+r),\quad A=\sqrt\rho .
$$
An unknown but fixed unitary U acts on receiver and atom. Let $B=\langle g|U|e\rangle$ be the successful transfer block. Here the ket labels stand for atomic ground and excited states. B is a contraction. There is no assumed level numbering, oscillator, spectator, ladder degeneracy, Jaynes–Cummings law or exact conservation condition on U.

Use a fresh preparation on each calibration trial. With probability $rg$ start excited and apply U. With probability g start in the ground state and apply $U^\dagger$. Read the atom and the initial and final energies of the isolated pair with the interaction off at both ends. As in [72Z](onealarm.md) these are coarse records of the ideal projective statistics. Flag a forward failure to de-excite, or a flip in either direction with a resolvable discrepancy in the combined energy. A reverse non-flip can mean the ladder is empty. It counts as an unflagged launch. All trials stay in the denominator.

For a true dimensionless tolerance h write f for the probability of this flag using the exact endpoint difference and cutoff h. If the reported cutoff is .02 and the dimensionless error is at most .005 except with probability b, use $h=.025$ and upper-bound f by the measured flag probability plus b. This requires independent control of both atom classifications, unequal preparation weights, the adjoint, the work meter and omitted outcomes. An arbitrary noisy instrument on a subsystem would be insufficient.

## Exact converse

If forward success is certain with zero joint energy change, then $B^\dagger B=I$ by faithfulness. Every nonzero matrix element of B in a receiver energy basis connects $E_i$ to $E_i+\Delta$. Thus $A B=q B A$. This much uses only the excited arm. It permits interactions on the untested input that need not conserve energy.

Let $K=\ker B^\dagger$. The subspaces $K,BK,B^2K,\ldots$ are orthogonal. Their complement is $\bigcap_n\operatorname{ran} B^n$, by iterating the orthogonal splitting $I=(I-BB^\dagger)+BB^\dagger$. It vanishes since H is bounded below and the range of $B^n$ lies above $\inf H+n\Delta$. Also $BB^\dagger$ preserves energy. Consequently, in coordinates $|n\rangle\otimes u\mapsto B^n u$,
$$
 B=S_+\otimes I,\qquad H=\Delta N\otimes I+I\otimes H_K,\qquad
 \rho=\tau_s\otimes\eta,\quad \tau_s(n)=(1-r)r^n .
$$
$S_+$ is a unit-amplitude shift. Conversely this shift on such a receiver realizes the specified forward transfer and its selected reverse transitions. This is a Wold decomposition and a [thermal swap](unknownreceiver-protocol.md). A shared gap does not imply one nondegenerate ladder. Each new direction in K can start at its own energy.

This exact conclusion concerns the **successful block**. It does not give an oscillator force proportional to $\sqrt{n+1}$. A swap, a partial rotation at each step, and an idle apparatus can all conserve energy on every trial while having different flip probabilities. Attaching an idle thermal register exactly preserves the observed law. Energy alone cannot learn the coupling or the multiplicity.

## Finite errors with no dimension bound

There is a specific isometric embedding J of the receiver, fixed by B, and an ideal state $\tau_s\otimes\eta$ in a shift sector of the enlarged space, with
$$
 \boxed{\quad
 D=\tfrac12\|J\rho J^\dagger-\tau_s\otimes\eta\|_1
 \le \frac{\sqrt{2\{ f/g+r(e^{h/2}-1)^2\}}}{1-q}.
 \quad}
$$
The same upper bound applies to total variation for the entire reverse run described below, including possible nontermination. Values above one are vacuous. The embedding is a mathematical description of repeated transfers. It does not assert that the original apparatus contains unoccupied higher states.

**Step 1. Measure an error of square roots.** Write $p_i$ for thermal probabilities, and $x_{ji}=\beta(E_j-E_i)-s$. In forward indexing the mass of a flip is $p_i|B_{ji}|^2$ for the excited arm and $p_j|B_{ji}|^2$ for the ground arm. With $\delta=1-\operatorname{Tr}\rho B^\dagger B$ define
$$
 R=\|A B-q B A\|_2^2+r\delta
 =\sum_{ij}|B_{ji}|^2(\sqrt{p_j}-q\sqrt{p_i})^2+r\delta .
$$
Here the norm is Hilbert–Schmidt. On $|x_{ji}|\le h$ the square is at most $r p_i(e^{h/2}-1)^2$. Elsewhere it is at most $p_j+r p_i$. The two bad masses and the failure cost together give $f/g$, proving $R\le f/g+r(e^{h/2}-1)^2$. Summation over degenerate energies is valid because the input is scalar within each energy. There is no work-tail assumption.

**Step 2. Keep failures in an enlarged shift.** On a direct sum of copies of the receiver with inclusion J into the first copy, use the standard isometric dilation
$$
 S(x_0,x_1,\ldots)=(Bx_0,\sqrt{I-B^\dagger B}\,x_0,x_1,\ldots).
$$
Then $S^\dagger J=JB^\dagger$. For $C=JAJ^\dagger$ the orthogonality of the first two outputs gives $\|C S-q S C\|_2^2=R$. Let $P=I-SS^\dagger$ and $L=C S-q S C$. Use the decomposition
$$
 C-P C P-q S C S^\dagger=L S^\dagger+S L^\dagger P .
$$
Indeed the two terms are $(C S-q S C)S^\dagger$ and $SS^\dagger C P$. They have orthogonal right supports, so the squared norm is at most $2R$. Iterating the contraction $X\mapsto q S X S^\dagger$ in Hilbert–Schmidt norm yields
$$
 \left\| C-\sum_{n\ge0}q^n S^n P C P S^{\dagger n}\right\|_2
 \le\sqrt{2R}/(1-q).
$$
The copies of P here are orthogonal. Any unitary remainder of S is included in the error.

**Step 3. Normalize the comparison.** Project C in Hilbert–Schmidt norm onto operators $\sqrt{\tau_s}\otimes Y$ on that shift sector, zero elsewhere. The minimizing Y is the weighted sum of its positive diagonal blocks with weights $\sqrt{\tau_s(n)}$. If nonzero, normalize that projection and set $\eta=Y^2/\operatorname{Tr}Y^2$. Vectorizing C and the normalized projection as purifications shows that trace distance after partial trace is at most the projection error. This follows since the overlap is the norm of the projection and $\|C\|_2=1$. If the projection vanishes, the bound is at least one and any spectator state suffices. An unused shift can always be appended. This proves the claim.

## What comes out on a new run

Start the original receiver in $\rho$. Use fresh ground atoms and $U^\dagger$, read the atom only, keep the receiver between attempts and stop on the first non-flip. No free motion between attempts beyond that included in the same U. The probability of at least n extractions is
$$
 a_n=\operatorname{Tr}\rho B^n B^{\dagger n}
 =\operatorname{Tr} J\rho J^\dagger S^n S^{\dagger n}.
$$
These are nested projections. Their successive differences measure exactly n successes, with the intersection measuring an infinite run. On the ideal product the tails are $r^n$ and the masses $(1-r)r^n$. Hence total variation is at most D. This also bounds the unfinished probability at cap m by $r^m+D$. The predicted number of probes through that cap is within $mD$ of $(1-r^m)/(1-r)$. A small D gives no finite bound on the **uncapped** expectation. A rare untouched sector can return an excitation forever under a driven reverse operation. Fresh ground-state preparation costs a reset for each attempt. The first failure is a supplied stopping rule, not a derived detection event.

An ordinary classical stochastic ladder with geometric input and deterministic decrement until empty predicts exactly the same counts. The dilation also covers coherent quantum dynamics. The counts alone cannot identify coherence, a unique physical wave or a hidden time coordinate.

## Checks, failures and decision

Take $s=\log4$. A 12-level full swap misses the top with probability $(1-r)r^{11}/(1-r^{12})$ conditional on an excited input. The overall flag probability is $3.58\times10^{-8}$. With the square-root coupling the first pair rotates by $\pi/2$ and pair n by $\pi\sqrt n/2$ for $n\ge1$. Level four closes exactly. The flag rate is .0245162. Both energy-only alarms are zero. The held-out [run counts](unknownreceiver-counts.csv) give total variation from the geometric law of $5.96\times10^{-8}$ and .03155. At eight successes [the respective unfinished probabilities](unknownreceiver-caps.csv) are .00001520 and zero up to roundoff. A coherent rotation of two receiver levels by .17 radians gives signed-energy mismatches detected on .02093 of all launches. Increasing every step by .01 is invisible at this resolution.

The primary discrimination threshold is .01225813 on the flag fraction. A larger reading challenges the specified complete exchange. For independent trials with $b=.00002$, the 100,000-shot Chebyshev bounds on error are .00000134 and .001599. **The second misses the registered .001 target** and needs 159,806 trials with that bound. The [simulated controls](unknownreceiver-trials.csv) passed the separate sampling check. Secondary variants did not choose the threshold.

For a different question, the [zero-flag design](unknownreceiver-precision.csv) uses the exact one-sided upper limit $1-.001^{1/N}$ plus b. For zero flags in 100,000 independent trials D is bounded by .03475 at 99.9% confidence assuming the calibration limits. 7,281 quiet trials would suffice for .1. Confidence in calibration needs its own budget. No physical measurements are reported.

Run `python3 -B LocalExchange/unknownreceiver.py` with the [recorded versions](README.md#replay), seed 73001. Matrix exponentials are checked against separate transition amplitudes. For finite nilpotent B the explicit embedding has blocks $\sqrt{I-BB^\dagger}(B^\dagger)^n$. Telescoping shows this is an isometry and intertwines the backward shifts. The first implementation omitted the norm of the last row shifted beyond the finite array. That failed the independent residual identity. The corrected calculation includes this spill and the exact geometric tail in the trace comparison. The checks pass at $10^{-9}$ for all retained cases. Diagnostic run caps vary independently of the physical cutoff.

The main simplification is removing the assumed ladder from the forward test. The certified coordinate is the number of successive removals supported by the interaction. The stronger preparation requirement is almost certain forward transfer. The scale still comes from the atom. A next test is to withhold the inverse calibration and ask which conclusions survive.
