# 73E · How many states look blank?

[Index](README.md) · [Prior work and test design](blankspace-protocol.md) · [Program](blankspace.py) · [Data](blankspace-data.csv) · [Checks](blankspace-checks.csv) · [Depth](blankspace-depth.csv) · [Power](blankspace-power.csv) · [Trials](blankspace-trials.csv) · [Replay](README.md#replay)

**A dark display does not tell us how many physical states look dark.** That number changes what a successful absorption means. Consider four possible equally energetic signals. If the outgoing probe really is in one known blank state on every successful trial, a receiver that keeps only a classical answer can succeed on average at most one quarter of the time. If two different output states look blank, classical storage can succeed every time.

There is a stronger test than asking the receiver to name the input. Keep a reference entangled with the input. After the successful write, replace the outgoing probe by a fresh blank and run the apparatus backwards. Check whether the returned signal and the reference pass a joint test for their original entangled state. The information needed to pass this test includes the relative phase.

![Left, increasing the number of physical blank states from one to two changes the maximum success for a memory unable to retain entanglement. Right, a detached record can spoil reversal without changing the blank rate.](blankspace.png)

This comparison separates **three questions**. Can one guess the original label from the receiver? Can one recover a coherent superposition of labels? Has anyone made a durable copy of the label? They have different answers even for devices with exactly the same energy transfer.

## A rank bound with no temperature or oscillator assumption

Let the input be a d-dimensional code in the incident probe. The receiver M starts in any density matrix independent of that code. Apply a fixed unitary U. Success is projection of the outgoing probe onto a b-dimensional space. Discard that probe, keeping the full receiver. All degrees that leave with the discarded probe count toward b on successful trials. An extra uncontrolled output invalidates a smaller declared b.

Let p be success averaged on the uniform code mixture. Feed half of $|\Omega\rangle=d^{-1/2}\sum_i|i\rangle|i\rangle$ into the same device. Let k be an upper bound on the Schmidt number of the successful state of reference and receiver. This means it is a mixture of pure states each entangled across at most k independent directions. In particular k equal to one means the successful channel breaks entanglement. For nonzero p,
$$
 \boxed{\qquad p\le\min(1,k b^2/d).\qquad}
$$
The bound is sharp for a possibly mixed receiver. It concerns the entire receiver immediately after success. It is not a benchmark for a small subregion or a noisy later readout.

### Proof by reversal

Use a fresh maximally mixed b-dimensional blank and apply $U^\dagger$. Let F be the probability of success **and** return of the original maximally entangled state on code and reference. Count failed writes as zero. The following two inequalities have different origins,
$$
 \frac{p^2}{b^2}\ \le\ F\ \le\ \frac{k}{d}\,p .
$$

For the first, purify the initial receiver mathematically, with the purifying system left untouched. Write the initial pure joint vector as $\Psi$. Let $p_j$ be the probability of the jth orthogonal blank state and $P_j$ its projector. Tracing out the successful probe is equivalent to summing those branches without recording j. With probability $1/b$ its replacement is exactly that j. On this subcase the squared overlap with the **entire original** vector, including the purifying system, contributes
$$
 b^{-1}|\langle\Psi|U^\dagger P_j U|\Psi\rangle|^2=p_j^2/b.
$$
The actual Bell test demands less, so $F\ge\sum_j p_j^2/b\ge p^2/b^2$. The decoder never touches the purifying system. In particular b equal to one gives the simple bound $F\ge p^2$.

For the second, appending a fixed blank and acting locally on the receiver side cannot increase Schmidt number. A normalized pure state of Schmidt rank k has squared overlap with $\Omega$ at most $k/d$ by Cauchy–Schwarz on its singular values. Take mixtures, including subnormalized success of trace p. This is the [standard Schmidt-number witness](blankspace-protocol.md). Combining the inequalities proves the bound. It applies even if the inverse is expensive or impractical, provided the claimed unitary description is correct. Observing a low return with an imperfect inverse cannot by itself disprove coherent storage.

### Why the square of b can be necessary

Select $l=\min(d,kb^2)$ input labels and split them into at most $b^2$ groups of at most k labels. Prepare a uniformly mixed b-state register in M. Choose a distinct trace-orthogonal unitary $V_j$ on that register for each group, for example the b cyclic shifts times the b discrete phase rotations. A receiver memory keeps an ordered word w of past labels. On selected inputs use
$$
 |i\rangle |w,u\rangle\longmapsto
 V_{\mathrm{group}(i)}|u\rangle_{\rm blank}\ |i w,0\rangle_M .
$$
The outgoing register is now part of the blank. The retained register has been reset to a fixed internal state. Unselected inputs fail. Swap the displayed subspaces and leave the orthogonal complement alone. The images for different i are orthogonal. A probe gap $\Delta$, a receiver energy $\Delta$ per letter and zero register splitting make these swaps conserve energy. The distinct blank states lie outside the incident code. Choose $d e^{-\beta\Delta}<1$ so the word Gibbs law is normalizable. At a finite cap let all full inputs fail. This costs the thermal probability of the top.

Discarding the blank multiplies a coherence between i and j by $\operatorname{Tr}(V_{\mathrm{group}(j)}^\dagger V_{\mathrm{group}(i)})/b$. Distinct groups therefore lose coherence, while within a group at most k labels remain coherent. The successful channel has Schmidt number at most k and $p=l/d$ without the cap. This uses the known [mixed-register dephasing mechanism](blankspace-protocol.md). It also shows why an assumption that the receiver starts pure could matter. The arbitrary mixed case includes inaccessible initial correlations with a purification.

## Two devices with the same energetics

Take four labels, two blank states and a mixed two-state register. In one device all V are identical. In the other use $I,X,Z,XZ$ with the ordinary two-by-two bit flip and sign matrices. The probability of success, joint energy changes, blank marginal and quality of the stored **classical label** agree. This remains true for the successful blank marginal for arbitrary incident superpositions, because distinct labels end on orthogonal memory words. With the four distinct rotations the retained receiver loses every off-diagonal label coherence. No choice of decoder acting on that receiver alone can restore it.

At gap $\log8$ in thermal units and depth two, the [matrix calculation](blankspace-data.csv) gives success $6/7$ in both devices. The joint Bell returns are $6/7$ and $3/14$. For these controls the memory's label is perfectly distinguishable conditional on success in both. The outgoing register alone is maximally mixed in both. Changing its initial preparation to a pure state makes the same four rotations leave some entanglement in the receiver. These statements do not require spontaneous collapse. They follow from local loss of access in an ordinary unitary model.

## A test on the two time slots

Use the histories 12 and 21 in [73D](pairprediction.md) as a two-dimensional code. A single known blank on each successful time slot gives one joint blank. The average success on those two histories equals the average on their plus and minus combinations. The same one-way calibration bounds both simultaneously, so it lower-bounds p and hence $F\ge p^2$ under full reversal. Alternatively measure both histories directly and use a lower confidence bound on p. This simpler experiment does not need a thermal model or a work meter. The thermal test is useful when only single-input data are available.

Prepare $(|0\rangle|12\rangle+|1\rangle|21\rangle)/\sqrt2$ with an independent retained reference, use the same receiver for both contacts and project onto two blanks. Reverse both contacts in reverse order with fresh blanks, preserving the assigned time slots. Read the projector onto the original reference and history state. This is a local entanglement-fidelity test. It is not a Bell inequality experiment. The phase reference, entangled source, rank-one projection, inverse control, extra blanks, isolation and measurement must all be independently established. No signal or retained information is required of future boundary conditions.

In the depth-eight ordered model both labels are written with probability $p=.99412916$. Full reversal here gives $F=p$. To model a detached record let the two successful words copy their order coherently onto pure tags with real overlap $z\in[0,1]$. The controller cannot access the tags. Successful populations stay fixed. The off-diagonal terms of the reference and recovered history state are multiplied by z. Thus
$$
 F_{\rm accessible}=p(1+z)/2,\qquad
 D_{\rm tag}=\sqrt{1-z^2}.
$$
This is the familiar two-state tradeoff in this pure-tag example. It is not a general inference of the record's location. A phase error or an unmodeled output can give the same bad return. Retaining one irreversible copy while pretending the inverse still controls all degrees is inconsistent.

### Finite decision and checks

Use the [registered one-way flag](pairprediction.md) with h equal to .025 and .00002 exceptional allowance. Of 100,000 calibration trials, 202 simulated flags gave a lower prediction $F\ge.952998$ after the square. The independent closed run returned 99,455 Bell successes per 100,000 launches. With a perfectly distinguishable lost copy it returned 49,669. The latter upper bound .50390 rejects the full coherent reversal assumption in that deliberately broken control.

The [trial table](blankspace-trials.csv) uses one-sided binomial limits with .0005 per arm and a further .002 absolute allowance on the return. Reject only when even the upper return bound is below the prediction. At 100,000 per arm, at most 242 calibration flags and at most 94,050 joint returns are sufficient. With independent worst-case biases the [sensitivity calculation](blankspace-power.csv) gives probability above .999 of this sufficient event for $z=.8$ but no useful guarantee for $z=.9$. The intermediate overlaps and pilot are diagnostics. They do not select additional primary claims. A classical receiver reproducing the labels alone is compatible with success. A measured joint return above $p/2$ for this two-label code instead tests whether the actual accepted channel and decoder preserve entanglement, assuming a trusted reference with no side channel.

Run `python3 -B LocalExchange/blankspace.py` in the [recorded environment](README.md#replay), seed 73005. The program compares unnormalized entangled states with a separate propagation of the receiver mixture and fresh blank, tests [24 random unitaries](blankspace-checks.csv) with varying rank, and [varies the thermal cutoff](blankspace-depth.csv) independently. Matrix checks pass at $10^{-9}$. Independent simulated frequencies meet the five-standard-error plus .0001 criterion.

**Decision.** Reading one projection and reversing it is simpler than reconstructing a whole channel. It moves the difficult calibration to the number of unresolved outputs and access to the receiver. A phase experiment can falsify full recovery or witness coherence in the accessible part. It cannot by itself show how long a record lasts or explain why exactly one outcome occurs.
