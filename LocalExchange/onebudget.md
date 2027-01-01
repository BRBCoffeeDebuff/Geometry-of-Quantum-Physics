# 81L · Which pad must be ready?

[Index](README.md) · [Prior work and test design](onebudget-protocol.md) · [Program](onebudget.py) · [Data](onebudget-data.csv) · [Receiver checks](onebudget-checks.csv) · [Grid](onebudget-grid.csv) · [Failed construction](onebudget-failed.csv) · [Trials](onebudget-trials.csv) · [Design](onebudget-risk.csv) · [Replay](README.md#replay)

**With only one spare pulse, the stores themselves have to tell two signals apart.** Probe 1 needs the left pad to be ready. Probe 2 needs the right pad. Each needs more than half the spare pulse before anyone knows which question will be asked. Look at the larger store. If the apparatus can always honor the matched checks, you have a perfect way of identifying the incoming probe.

The two qubit directions used in [the last experiment](raterestriction.md) cannot be told apart perfectly. Some other part of the incoming wave would have to identify those two checks without error. This is a much stronger condition than the small difference in shape that helped the four-port receiver.

![Left, minimum error in identifying the two plus probes. Right, adding an independent overlap reading provides a common floor.](onebudget.png)

## Two signals suffice for a test

Put $c=1/\sqrt2,\ l=(1-c)/2,\ h=1-l,\ s=\sqrt l,\ z=\sqrt h$. Draw the source label $i=1,2$ uniformly and privately. It sends qubit $p_i=(s,(-1)^{i+1}z)$ and auxiliary mode $\omega_i$ in a product state. These account for every input carrying the label. A general quantum receiver records nonnegative reserves $A,B$ with $A+B\le1$. It may retain any other memory. Independently choose $j=1,2$ with equal chances **after** that reading.

Under [the payment rule](priceofchoice.md), a plus answer at setting $j$ demands a unit paid from pad $j$ which receives credit $l$. The other receives $h$. At a fixed frequency the action unit would be the prescribed pulse energy divided by angular frequency. No universal value is assumed. On a matched trial $i=j$ the answer should be plus. Set $Y=1$ on a match if the sign is wrong or missing, the payment fails, **or** the requested pad had reserve at most $1/2$. The latter would require at least $h-1/2=c/2$ extra to pay. Otherwise $Y=0$. Keep every trigger, including the unmatched half. Audit gross supply separately from recording a sign.

A guess of the input by the larger store, with any tie choice, is wrong only when the required reserve is at most $1/2$. Half of those wrong guesses encounter a matched setting in expectation. Put $O=\operatorname{tr}(\omega_1\omega_2)$ and $L(O)=(1-\sqrt{1-O/2})/2$. Then

$$
 E Y\ge L(O)/2 .
$$

Indeed the trace distance of the two complete inputs is bounded above by the square root of one minus their squared fidelity. Their squared fidelity is $|\langle p_1,p_2\rangle|^2\|\sqrt{\omega_1}\sqrt{\omega_2}\|_1^2\ge O/2$. Apply the [standard binary discrimination formula](onebudget-protocol.md). No assumption about the qubit **after** the early reading is needed. For pure tags the Helstrom measurement reaches the discrimination bound. Put .93 at the guessed pad, the remainder at the other, and on each question report the sign that can pay. A matched check fails precisely when the guess was wrong. This example is optimal for **just the two plus probes**.

With identical pure auxiliary modes the lower limit is .0732233 per launch. An ordinary qubit measured after the choice would give every matched sign correctly but supplies no local energy budget. A controller given the input label uses the .93 split and always succeeds. A controller given $h$ at each contact may also succeed. Neither control satisfies all the tested conditions. At zero failures $O$ must vanish. Positive density matrices have zero trace product only for orthogonal supports. This remains necessary if one only requires perfect actual matched payment, since a reserve at most half cannot pay a plus with credit $l$.

## A prospective finite test

Pair each launch with an independent [two-photon comparison](targettime.md) of the two auxiliary modes after removing the intended qubit distinction. For an ideal balanced coupler the coincidence bit $J$ has mean $(1-O)/2$. The convex function $L$ lies above its tangent $l+(O-1)/(8c)$ at one. Consequently

$$
 E\left[Y+\frac{J}{8c}\right]\ge l/2.
$$

Use this single score on 6,000 independent pairs. A leaked preparation label with identical monitored modes and reliable payment gives zero. Use threshold $l/4=.036612\ldots$, adverse systematic allowance .008 and score range $[0,1+1/(8c)]$. One-sided Hoeffding error is below .00084 under either stated benchmark. Use adverse high assignments on ambiguous relevant events for the lower bound, low ones for the zero control. Below the cut rejects the conjunction of input, timing and reserve assumptions. Above the cut rejects the specified ideal control. Ambiguities can make the comparison inconclusive.

Independently meter the stores, credit fractions, choice timing, work during switching, loss and extra flow before payment. Count reserve intervals straddling half as ambiguous. Identify vacuum, multiple inputs, dark signals, unresolved signs, window and recovery errors. Budget for example .004 of score for the main trial and .004 for the weighted coincidence term, the latter requiring absolute bias below .0226 in the coincidence probability. This assumes all label information is covered by the mode comparison. A clock trace alone is insufficient. A separately powered analogue can test the ledger. No photon measurement has been performed here.

## Four probes and the target

The [previous 83.1554% result](raterestriction.md) allowed additional stores on some checks. We can already exclude it. The two plus modes have orthogonal supports, so their mean overlap $O_+$ with any target tag $\tau$ is at most $1/2$. Even allowing unit overlap for both minus probes gives $\bar O\le.75$.

A second bound follows from three possible outputs. Let the early effects record every store pair. For each question integrate its joint plus effects only over branches where the required pad has at least $h$. The two integration regions are disjoint because $2h>1$. Thus these two effects sum to at most identity. This truncation preserves the actual plus probabilities whenever every reported answer is paid, even at equality where the apparatus can decide late. The remaining effect supplies two minus signs. The device therefore has an equivalent three-answer description for the specified single-question probabilities, without needing those answers to have been simultaneously measured.

Repeat [81K's averaging](raterestriction.md#the-best-remaining-minus-probes) on virtual qubits carrying the target mode. The plus effects are $B_\epsilon=\left(\begin{smallmatrix}l&\epsilon t\\\epsilon t&r\end{smallmatrix}\right)$ with $r\le1/2,\ t^2\le lr$. The two projector multipliers have upper bounds

$$
 A=\frac{lr-t^2}{lh+lr-ct},\qquad D=\frac{h(1-r)-t^2}{hl+h(1-r)-ct}.
$$

Use the infimum form of 81K at zero denominators. At $(r,t)=(1/2,1/4)$ these concave functions give $A=1/2$ and $D=1/2+\sqrt2/3$. For $\beta=(4\sqrt2-5)/9$ the gradient of $\beta A+D$ there is $(4(\sqrt2-1)/9,0)$. Its tangent upper bound and $O_+\le1/2$ give
$$
 2\bar O\le(1-\beta)/2+\beta A+D\le1+\sqrt2/3.
$$

**A failed construction.** This .7357023 upper limit is an optimization of compressed qubit effects. Trying to lift its symmetric maximizer to pure waveforms exposes a problem. Take orthonormal plus tags with target their equal superposition. In a dilation into the three disjoint outcomes let $W$ embed the virtual qubit and let $P_i$ be the two plus projections. A plus input with unit success and ideal overlap $1/2$ lies in $P_i$. A minus input saturating $D$ must equal $\sqrt D (I-P_i)W v_i$, where $v_i=(I-B_i)^{-1}m_i$ and $m_i=(z,(-1)^i s)$. Indeed this is the minimum norm vector in that subspace with the required projection $\sqrt D\,m_i$, and its norm is already one.

Taking inner products first with the other plus input and then with the virtual target fixes the minus tag components on the other and own plus tags at .618381 and .775466. The two minus tags therefore have real overlap at most $1-(.775466-.618381)^2=.975325\ldots$. But the projected vectors require $D v_1^\dagger(I-B_1-B_2)v_2/\langle m_1,m_2\rangle=.982059\ldots$. See the [calculation](onebudget-failed.csv). The independent bounds miss a joint constraint on the waveforms.

## Checks and decision

Run `python3 LocalExchange/onebudget.py` in the [recorded environment](README.md#replay), seed 81012. Spectral discrimination on 1,536 complex pure and mixed pairs passes the bound to $10^{-9}$. Two-particle exchange amplitudes and the analytic overlaps agree. The 300,000-shot controls at each overlap pass .004 frequency tolerance. At overlap one the empirical failure frequency is .073303, unchanged by moving .93 down to exact affordability $h$. Equal half stores fail on every match. Both the label and surplus controls remove the failures. The grid and numerical optimization confirm only the reduced upper bound.

The simpler two-input test already has a measurable consequence under explicit assumptions. To find the exact five-input optimum keep the inner products of the actual input vectors and the three possible outputs together.
