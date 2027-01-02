# 75V · One returning state can replace a complete inverse

[Index](README.md) · [Prior work and test design](forwardecho-protocol.md) · [Program](forwardecho.py) · [Data](forwardecho-data.csv) · [Overlap checks](forwardecho-overlap.csv) · [Delays](forwardecho-times.csv) · [Trials](forwardecho-trials.csv) · [Replay](README.md#replay)

A device can send a wave around a loop. After one step the wave leaves a fixed mark. After the next step it occupies a different part of the apparatus where the stored amount fluctuates. After the third it comes home. To undo one step on this loop, go **forward two steps**.

This matters for [the thermal comparison](warmreturn.md). With one step in both directions of the experiment, the device above appears to give variable deposits even though the original mark always takes half. Counting one additional kind of event can prevent the mistake. Check that the **complete input** comes back after the combined duration, including every part of the original blank.

![A false variation signal from a one-way loop and the sharp effect of an imperfect return](forwardecho.png)

The test needs a stationary device, independent thermal preparations, and a way of recognizing the entire initial state. It saves a complete inverse operation. A recorder designed never to return is a poor candidate for this method.

## The relevant row of the evolution

Write $U(t)=\exp(-iHt)$ for a constant closed evolution. Fix a pure input $|I\rangle$, the marked output projection $P$ and the [two bare stores of 75U](warmreturn.md). Use the same input, generator and marked sector across tests. All allowed marked transitions have nonnegative local amounts $Q$ and $E-Q$ with the same incident energy $E$. For a write of length $t$ and thermal run of positive length $s$, define

$$
 x=U(t)|I\rangle,\quad y=U(s)^\dagger|I\rangle,\quad
 p=\|Px\|^2,\quad F=|\langle I|U(s+t)|I\rangle|^2=|\langle y|x\rangle|^2.
$$

Measure $p$ and $F$ on separate fresh inputs. There must be **no interruption** in the run of length $s+t$. Let $p>0$. The four thermal probabilities measured by running forward for $s$ are expectations of the four thermal densities in $y$. They therefore test the energy distribution in the normalized $Py$, whenever it is nonzero. They need to tell us about $Px$.

If $F=1$, the vectors $x,y$ differ only by a phase. This is enough even if the rest of the unitary has not returned. Known reciprocity in the resolved transition basis would be a different way to justify the comparison. Unitarity alone does not imply that reciprocity. The usual [recurrence theorem](forwardecho-protocol.md) supplies no practical short deadline for an arbitrary device.

## Sharp allowance for imperfect closure

Suppose the forward deposit among the marked events is the single unknown value $Q_0$. Let $u$ be the conditional probability of that same value in $Py$. Write $r=\|Py\|^2>0$. By projecting into the marked and unmarked parts and using Cauchy–Schwarz twice,

$$
 \sqrt F\le\sqrt{pru}+\sqrt{(1-p)(1-r)}
 \le\sqrt{pu+1-p}.
$$

Hence $1-u\le(1-F)/p$. If $r=0$ there is no thermal signal. Use the same inverse-temperature difference $b_1-b_0$ on both stores and write $d=(b_1-b_0)E$. Define $e=\min(1/2,(1-F)/p)$. The thermal ratio $C$ measured in the forward direction then satisfies

$$
 C\le 1+2e(1-e)(\cosh d-1).
$$

**Proof.** For $X=Q/E$ in the thermal comparison law, $C=\mathbb E\cosh(d(X-X'))$ for two independent copies. The distribution has an atom of weight at least $1-e$ if $e<1/2$. Split off mass $1-e$ there. By convexity the remaining mass may be pushed to 0 and 1 without decreasing the expectation, first for one copy and then the other. Moving the common atom to either endpoint can also only increase the maximum, since terms with both copies at that atom are constant and the others are convex. The smaller endpoint mass is now at most $e$. For $e=1/2$ push the entire distribution to the endpoints without using an atom. Evaluation of the two-point law gives the stated inequality.

The bound is attained for $p=1$ at every $0\le1-F\le1/2$. Use orthogonal marked unit vectors $a,b$ carrying amounts zero and $E$, and a blank $I$. Set $x=a$, $y=\sqrt F a+\sqrt{1-F}b$. Choose one step that takes $I$ to $a$ and $y$ to $I$. Both pairs are orthonormal so a unitary extension exists, with a Hermitian logarithm. For $s=t=1$ this gives the desired example. All active vectors have the same total bare energy. A zero local amount with a mark requires a degenerate label. The numerical controls also test interior amounts.

## How much of the input must be seen?

For a direction-dependent example cycle $I\to f\to g\to I$, with $f$ the fixed half and $g$ an equal coherent combination of the other two fractions. A forward thermal run of duration one tests $g$ because that is what reaches $I$ in a step. Its ratio is 2.3811 at $d=4$, even though the write produced $f$. Swapping $f,g$ hides real variation. At $s=2$ both conclusions are corrected.

Now add $I'$ with an identical visible wave and a hidden flag. Use $I\to f\to I'\to g\to I$. The two-step visible return is perfect while the true $F$ is zero. A thermal detector that counts both $I,I'$ gives a ratio $[(1+\cosh 1)/2]^2$ and incorrectly rejects the fixed deposit. A measured wave alone cannot certify the needed state.

Even **every** forward thermal rate on a prescheduled finite list of delays $s_j>0$ need not tell us about $t>0$ without a return or other premise. Use the [finite clock of 75R](finiteclock.md) to make the joint vectors at distinct times $0,t,-s_j$ mutually orthogonal. Map them to $I$, one marked vector, and mutually orthogonal marked vectors with separate memory labels respectively. Take all these when occupied to have the same bare total and supply enough degeneracy to extend the isometry. Conjugate the constant generator by a hidden unitary changing fractions only at the label assigned to $t$. It fixes all $U(-s_j)I$ and preserves the blank, the label and the total energy. Thus every stipulated thermal measurement agrees with the original apparatus, at any temperatures. All visible histories from the ordinary input also agree by [75T](sameflag.md). The deposit at $t$ changes. This construction allows arbitrary hidden resources within a finite design. It cannot survive a schedule with a guaranteed high return. For a fixed finite-dimensional apparatus exact thermal data on an open interval are real analytic and determine their continuation to negative times. We make no claim of stable continuation from noisy samples.

## A prospective test

Use the two temperatures of [75U](warmreturn.md). Independently guarantee the common total energy, product preparations and a fixed group law. Calibration must include dark events, hidden levels, phase drift, time matching and any losses. The sum of the two physical durations must match the uninterrupted test. Include every launch and loss flag.

* Take 131,072 launches per thermal setting. As before use lower binomial limits for the off-diagonal entries and upper limits for the two diagonal ones. Their product ratio gives a lower limit $L$. Allow .01 absolute residual log error per rate after separable factors.
* Use 16,384 more launches for each of $p,F$. Subtract .0002 from each lower limit and truncate at zero. Use these conservative values in $e$, taking $e=1/2$ when the lower limit for $p$ is zero.
* Use exact one-sided Clopper–Pearson limits with tail .001/6 for all six rates. Reject a fixed amount only when $L$ exceeds $\exp(.04)$ times the displayed ceiling. Family risk is at most .001, conditional on calibration. Durations must be chosen before the test or on independent data.

In 20,000 simulated repetitions at seed 75022 the uncorrected comparison rejected every time in the one-way false-positive example and the imperfect endpoint example with $F=.975$. The corrected rule rejected neither. With full closure it rejected the fluctuating law every time, including adverse errors. The visible-only fake still rejected every time when the hidden tag was ignored. These examples check thermal probabilities, spectral phases, explicit matrix exponentials and a separate geometric bound within $10^{-8}$. Ordinary wave and quantum propagations give the same matrix calculation for the specified ensembles. Thermal control of the joint modes is an additional physical assumption.

**Decision.** A return of one full state is sufficient. An ordinary signal return is insufficient. The next obstacle is to locate the common amount and remove the sharp total-energy premise.
