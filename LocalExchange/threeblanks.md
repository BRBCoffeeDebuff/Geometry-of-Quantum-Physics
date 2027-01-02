# 73J · Three independent readings of a mixed blank

[Index](README.md) · [Prior work and test design](threeblanks-protocol.md) · [Program](threeblanks.py) · [Data](threeblanks-data.csv) · [Checks](threeblanks-checks.csv) · [Controls](threeblanks-controls.csv) · [Work](threeblanks-cost.csv) · [Power](threeblanks-power.csv) · [Trials](threeblanks-trials.csv) · [Replay](README.md#replay)

**A meter may display “empty” for several physical states.** Suppose an outgoing register occupies two such states with probabilities 85% and 15%. To run the interaction backwards, supply an independently prepared register with the same probabilities. The first state is accepted 90% of the time and the second every time. What can we predict about getting an entangled pair back?

Read the outgoing label on two independent launches, then read the label of an independent replacement. Count a match only if all three agree and the first passes the acceptance rule. For the stated numbers the rate is
$$
 .9(.85)^3+(.15)^3=.5560875 .
$$
In a separate reversal test, **at least 55.61% of launches**, rounded to two decimal places, must both be accepted and return the original pair under the assumptions below. The upper limit is the acceptance rate, 91.5%. Both extremes are attainable.

![The lower guarantee for a replacement with the same populations as the emitted register. Two identical writes can reverse with different success rates. A copy made outside the memory can break the bound.](threeblanks.png)

Here is the surprise. In our two examples the forward action is identical even on superpositions. Both memories store the entire signal. They differ in how the inverse responds to a fresh register that has lost its original correlations. **Performance of this inverse and information actually available in the memory are different questions.**

## The exact range

Keep the [finite separation](earlyreturn.md). Prepare a d-dimensional signal code and an independent receiver M, possibly mixed. Apply a unitary U. Write G for the average outgoing state P for the uniform code mixture. Accept using a local effect $0\le E\le I$ on P, then discard P. Return a fresh, independent P in state T to the inverse $U^\dagger$ with M. The acceptance rate is $p=\operatorname{Tr}(EG)$. The symbol T here denotes a density matrix, independent of the sweep duration used elsewhere.

For the held-out trial, feed in half of a maximally entangled pair with a retained reference. Write F for the probability per launch of **both** acceptance and return of that pair as tested by the original entangled projector. Then
$$
 \boxed{\quad \operatorname{Tr}(T G E G)\ \le F\le p .\quad}
$$
No commutation or thermal assumption is needed. Both ends are sharp for a two-state code, any finite outgoing dimension $r\ge2$, and arbitrary fixed G, E, T, with a sufficiently large receiver and unrestricted joint unitary. These examples need no assumption of energy conservation. Conversely one should not infer sharpness within a more restrictive class of Hamiltonians.

### Why the full-state overlap bounds the pair test

Purify M without ever touching its purifier. Use $T=\sum_j t_j|j\rangle\langle j|$ and $E=\sum_l |d_l\rangle\langle d_l|$. The successful replacement has operators $\sqrt{t_j}|j\rangle\langle d_l|$. Demanding return of the entire purified initial state after the inverse gives the [Schumacher overlap](threeblanks-protocol.md)
$$
 \sum_{j,l} t_j|\langle d_l|G|j\rangle|^2=\operatorname{Tr}(T G E G).
$$
The Bell test ignores M and its purifier so it can only pass more often. The derivation extends to trace-class G and T on a separable space by nonnegative summation. The upper bound is immediate because only accepted trials count. Positive operators and traces ensure real dimensionless probabilities.

### Two extensions of exactly the same write

Take $M$ of dimension $r^2$, initially $|0\rangle$. Reserve two orthogonal r-dimensional blocks indexed by $i=0,1$. For each i use the same orthonormal basis $v_0,\ldots,v_{r^2-1}$ of P tensored with an r-dimensional block, with
$$
 v_0=\sum_{j,k}(\sqrt G)_{jk}|j\rangle|k\rangle .
$$
Its reduction on P is G. Denote a copy in block i by $v_l^{(i)}$. Set $U|i,0\rangle=v_0^{(i)}$ for both devices. Thus the block index contains the signal coherently and the remaining factors are in the same fixed state for every input. After acceptance and replacement the block index still carries the untouched signal, independent of everything else.

1. For the lower endpoint, put $U|1-i,l\rangle=v_l^{(i)}$ for every $l>0$. The inverse returns the right signal for the $v_0$ component. Every other component flips the qubit. The flipped Bell pair is orthogonal to the original. Hence the full-state overlap is the only contribution.
2. For the upper endpoint, put $U|i,l\rangle=v_l^{(i)}$ for every $l>0$. Now every component returns the right signal. Thus $F=p$.

In either device complete the unused columns between orthogonal complements. No forward test with the stated initial receiver, even one observing the whole outgoing system and memory together, distinguishes these extensions. The reversal tests an additional control. A decoder that reads the block index coherently would succeed on every accepted launch in both devices.

## A calibration without joint operations on three copies

If E and T are diagonal in the same **resolved physical basis**, write their diagonal entries as $e_j,t_j$ and $g_j=G_{jj}$. Then
$$
 F\ge\sum_{j,k}t_j e_k|G_{jk}|^2\ge \sum_j t_j e_j g_j^2 .
$$
The final expression is exactly the three-independent-readings rate above. No diagonality of G is required. It is sharp given just those measured populations, since a diagonal G and the first extension attain it. Prepare the replacement by sampling its basis states, and implement acceptance by a basis readout followed by the specified randomized decision. If the true meter is a coherent effect, estimating its diagonal with test states is insufficient.

For $E=I$ and a genuinely thermal $G=T=e^{-\beta H}/Z(\beta)$, the lower endpoint is the third moment $Z(3\beta)/Z(\beta)^3$. This follows from the standard [cyclic moment identity](threeblanks-protocol.md) or direct summation. The two-state example has $\beta\Delta=\log(17/3)$. For a uniform b-fold degenerate blank and unit acceptance the endpoint is $1/b^2$, as in [73E](blankspace.md). A common energy reading cannot distinguish those b directions. If only their total weight v is known and T is uniform there, Cauchy–Schwarz yields $v^2/b^2$ for that block with unit acceptance there. An unlimited unknown degeneracy gives no positive uniform conclusion from v alone.

### Failures and the cost of preparation

* A qubit emitted in $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ and replaced by $|-\rangle$ with $E=I$ gives zero in the lower construction. The basis-only recipe would say .25. A coherent meter projecting onto $|-\rangle$ with maximally mixed T gives zero acceptance despite a putative .125. These [controls](threeblanks-controls.csv) remove one diagonality premise at a time.
* Reusing a single random label for all three readings turns the design match rate into .915. Merging the two equally likely physical blanks under unit acceptance raises the apparent rate from .25 to one. These changes test different statistics.
* Copying the block label to an unavailable register before reversal halves the lower-endpoint return in the example while leaving acceptance and outgoing statistics unchanged. This violates the intact-memory premise.
* The work spent by a device cannot be recovered from these numbers. Append a separate thermal two-level system with gap D, flip it with a drive and let it return to equilibrium after each use. Each cycle adds mean work $D\tanh(\beta D/2)$ and leaves all measured records unchanged. [Work table](threeblanks-cost.csv) compares zero through 100 extra cycles. This demonstrates the absence of an upper bound on **actual** expenditure. It says nothing about the minimal cost of preparing T, running the inverse or erasing the meter. A bath model and a work measurement are independent physical inputs.

## Experimental decision and reproducibility

For each calibration group use two fresh writes with independently sampled uniform inputs and one independent sample of T. Resolve all basis labels. Count acceptance of the first and equality of all three as the event. Use independent held-out launches for the inverse with new T and a reference pair. Keep every group and launch. Establish the preparation, resolved basis, absence of correlated randomness, isolation and inverse accuracy with separate controls. A single energy meter may fail to resolve the needed labels. Triple trials require two writes plus one fresh preparation per group, in addition to one write and replacement per held-out trial.

Use exact binomial lower and upper limits with .0005 in each tail. Subtract .003 from the match lower bound and add .003 to the joint return upper bound, clipping to $[0,1]$. Reject the intact apparatus specification if the upper limit is below the lower one. The budgets cover assumed absolute biases in the two event rates. They require independent validation. For the [simulated design](threeblanks-trials.csv), 55,602 matches in 100,000 groups give a floor .54784. The intact case gives 55,614 joint successes. The copied control gives 27,797 and upper bound .28566 rounded up. The [power calculation](threeblanks-power.csv) uses the lower .0005 match quantile under adverse bias, and multiplies the independent sufficient rejection probability in the copied arm by .9995. At 500 groups and 500 held-out launches it exceeds .987. The two sizes and damaged device are checks. Select one formal test or split the error budget across comparisons.

The nominal [classical memory ceiling](blankspace.md) here is $p/2=.4575$. An independent witness using observed F must use a lower limit for F and an upper limit for p with a new budget. A poor particular inverse does not diagnose a classical memory.

[Program](threeblanks.py), seed 73010, compares purification propagation and a reduced channel contraction. Across [153 scan cases](threeblanks-data.csv), [84 further checks](threeblanks-checks.csv) and [eight controls](threeblanks-controls.csv) discrepancies stay below $1.2\times10^{-15}$. No measurements were made.

**Decision.** The proof gives the exact range of this inverse over unknown writes and a simple population test for one endpoint. It removes the pure replacement premise. It transfers the cost to resolved basis control and independent samples. The conventional calculation already explains the effect. Next, remove the arbitrary inverse and ask what the best receiver alone can recover.
