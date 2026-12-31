# 66Q · Why 70% of the light need not give 70% of the single marks

[Index](README.md) · [Prior work and test design](splitodds-protocol.md) · [Program](splitodds.py) · [Data](splitodds-data.csv) · [Scan](splitodds-scan.csv) · [Trials](splitodds-trials.csv) · [Replay](README.md#replay)

A splitter sends 70% of the power toward A. If just one lamp lights, should that lamp be A on exactly 70% of those occasions?

For a single photon with matched losses and no dark events, yes. For a coherent pulse the answer can change with brightness. In fact **no identical pair of independent, fixed, phase-insensitive quantum receivers with useful single marks can keep an exact 70/30 ratio throughout any open brightness interval**. This holds even if we allow arbitrary reactions to many photons.

![The fraction among single marks drifts as brightness changes even though the splitter is fixed. Coincidences also change.](splitodds.png)

The picture omits false lights to isolate the effect. The green curve uses a free classical intensity rule. It gets the desired fraction while still giving double marks. The curves for [66P's bit](blankcurve.md) use the specified completion below.

## A comparison using all launches

Write $p=\cos^2\theta$ for the power in the first arm, $q=1-p$, and $L$ for the total mean photon number. The other splitter input is vacuum. A coherent state factors after the splitter into two coherent states with means $x=pL,y=qL$. A shared random overall phase has no effect on phase-insensitive receivers. For local blank probabilities $a=B(x),b=B(y)$, the probability vector for neither, A alone, B alone and both is

$$
 (ab,(1-a)b,a(1-b),(1-a)(1-b)).
$$

Score those events $0,q,-p,0$. The mean $D=q(1-a)b-pa(1-b)$ vanishes exactly when the single-mark proportion is $p$ if single marks occur. This is a benchmark identity. Quantum mechanics predicts the four probabilities given the particular receivers. It imposes no such proportion on all coherent probes.

## Why an interval is impossible

Independence and identical response matter. Let $b_n\in[0,1]$ be the blank probability on number state $n$. Then

$$
 B(z)=e^{-z}\sum_{n\ge0} b_n z^n/n!
$$

is entire with $|B(z)|\le e^{2|z|}$. Except for identically constant extreme responses it lies strictly between zero and one on the positive axis. Suppose $0<p<1$, $p\ne q$, and $D=0$ on an open interval. This entire identity extends to every complex $L$. Thus $D(0)=(q-p)(1-b_0)b_0=0$.

If $b_0=0$, write $B(z)=c z^m+\cdots$ with $c>0$ and $m\ge1$ unless it is identically zero. The first term of $D$ has coefficient $c(q^{m+1}-p^{m+1})\ne0$. If $b_0=1$, the click odds $F=1/B-1$ are analytic at zero and satisfy $qF(pL)=pF(qL)$. Every Taylor coefficient except the linear one vanishes because $qp^m-pq^m\ne0$ for $m\ne1$. Consequently $(1+kz)B(z)=1$ everywhere for some $k$. Substitution of $-1/k$ rules out any nonzero $k$. The remaining extreme responses give no single marks.

The proof needs just one fixed unbalanced ratio. It does not require a sweep over angles. At balance symmetry forces zero. For a single photon the output state is a superposition of one excitation on either side. The product law above does not apply. With equal one-photon efficiency $\eta$ and no dark events the vector becomes $(1-\eta,p\eta,q\eta,0)$.

Drop the Poisson representation with bounded effects and the classical local rule $B(x)=1/(1+kx)$ with $k>0$ passes exactly. It is realizable for a known continuous intensity, for example by comparing it to a random threshold with this survival probability. Thus the proof does not rule out arbitrary classical receivers. Shared receiver noise can also invalidate factorization. In no case does a conditional match guarantee one event per launch.

## What the apparatus could see

Read two independent copies of the early bit on every pulse. At 70/30 and total one, the example completion takes $b_n=0$ for $n>6$ and uses the stored central values below that. Independent 1% false lights change the result appreciably.

| False light per side | Neither | A alone | B alone | Both | A among singles | Certified range of $D$ |
|---|---:|---:|---:|---:|---:|---:|
| 0 | .66810 | .21906 | .08498 | .02786 | .72050 | .006217 to .006243 |
| .01 | .65481 | .22348 | .09074 | .03097 | .71121 | .003509 to .003535 |

The ranges use all possible tails, with .0000333 absolute allowance per positive sector through six from [66P](blankcurve.md), including table rounding, and alternating bounds on the exponential. $D$ increases with $b$ and decreases with $a$. An independent check expands the total Poisson count and splits each number binomially. It agrees within $10^{-10}$ for the example completion. At total .5 with false lights the contrast is **negative**, near −.00151. Dark counts can conceal the deviation, even creating an accidental match.

The primary seeded score was **.00336595**, below the registered .0035 cutoff. Retain the null. With two million independent scores and at most .001 adverse bias, the false rejection bound under zero contrast is $2e^{-25}$. The predicted positive shift barely clears the cutoff before systematics, so power is not assured. Verify the splitter independently, bound dark probabilities and unequal loss, time both latches and count failures. The dark-free diagnostic cannot replace the primary test.

The squared projection tells where power goes. The receiver law tells how that power appears in records. The next question is whether just one fixed total can make those two rules look identical for every angle.
