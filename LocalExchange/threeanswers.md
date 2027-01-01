# 81M · Three affordable answers

[Index](README.md) · [Prior work and test design](threeanswers-protocol.md) · [Program](threeanswers.py) · [Data](threeanswers-data.csv) · [Mixer](threeanswers-gate.csv) · [Exact witnesses](threeanswers-certificate.csv) · [Search](threeanswers-checks.csv) · [Trials](threeanswers-trials.csv) · [Replay](README.md#replay)

**One spare pulse suffices on all five preparations if the wave is allowed to reveal enough about its source.** The largest possible mean overlap of the four extra waveforms with the target mode is **73.5191392963%**, rounded. A three-component auxiliary wave and a two-level signal attain the maximum. The previous four-port design could go higher by spending extra reserves on some checks.

There is a catch in what we asked the device to get right. When the input says “the first question has a certain plus answer”, we checked that answer. We also paid for the other question, but never required its frequency to match the ordinary qubit. The new mixer gives **zero** plus answers on that cross-check. An ordinary qubit gives **one half**. That difference is far larger than the last decimal places of the optimization.

![Early outcomes with one reserve unit and the waveform overlaps. The two plus probes never share the ready pad.](threeanswers.png)

## What the apparatus does

Use the inputs, private coin, credits and sign conventions of [81L](onebudget.md). For either question, a plus answer needs $h=(1+c)/2$ at its own pad and a minus needs $l=(1-c)/2$ at the other pad, where $c=1/\sqrt2$. One measured record is enough. It has three possible values.

| Record | Left reserve $A$ | Sign for question 1 | Sign for question 2 |
|---|---|---|---|
| First ready | Uniform between $h$ and 1 | plus | minus |
| Second ready | Uniform between 0 and $l$ | minus | plus |
| Neither high | Uniform between $l$ and $h$ | minus | minus |

Use $1-A$ at the right. The correct local unit can be paid in every cell, including the cross-checks. The target probabilities of the records are $l,l,c$, so the overall target balance is uniform. A continuous random draw within each interval is only needed to match that extra histogram. No fresh draw is needed to determine the sign.

We require all matched signs to be correct, both target plus rates to equal $l$ and perfect earlier prediction on the target. The output probabilities and normalized tag components are in the [table](threeanswers-data.csv). Feed their tensor product with the specified qubit into the [real orthogonal matrix](threeanswers-gate.csv), tag index first. Combine output rows 1–2, 3–4 and 5–6 into the three records. The sixth row is unused by the five inputs. Sample the ports by ordinary squared amplitudes. This is a proposed mixer, not a derivation of single-port sampling. The numerical entries are rounded.

## Why it is an optimization over seven numbers

Here is a constructive reduction that also accounts for arbitrary mixed auxiliary states, complex phases, measurement back action and late decisions. It uses [known Gram matrix methods](threeanswers-protocol.md). A Gram matrix lists the inner products of vectors. A real symmetric matrix is such a list exactly when it is positive semidefinite.

1. Use [81L's truncation](onebudget.md#four-probes-and-the-target) to obtain three effects summing to identity. Every actual input has its original probabilities. This works even at a reserve tie. Write the measurement as an isometry into three orthogonal spaces by stacking the square roots of the effects.
2. Purify the target tag $\tau$ to a vector $T$ of norm one. For each probe project $T$ onto the support of its tag on the device side. Leave the purification reference alone. Denote the two plus projections by $A_i$ and the two minus projections by $B_i$. Each satisfies $\langle T,A_i\rangle=\|A_i\|^2$ or its minus counterpart. Each squared norm is at least the measured overlap $\operatorname{tr}(\tau\omega_i)$. All forbidden outputs still have zero weight by positivity. The two plus projections are orthogonal by [the two-probe result](onebudget.md).
3. Average the input and output Gram matrices with their complex conjugates and the simultaneous interchange of the two questions and plus or minus probe indices within each sign. This preserves their linear constraints and the objective. Each qubit inner product is unchanged by that interchange. The target remains fixed. Thus real symmetric matrices suffice.
4. Let the common squared norms be $x,y$ for plus and minus. Write $a=\langle A_i,B_i\rangle,\ b=\langle A_i,B_{3-i}\rangle,\ u=\langle B_1,B_2\rangle$. Splitting the tag matrix into averages and half-differences gives the first two required positive blocks

$$
 K=\begin{pmatrix}1&x&y\\ x&x/2&(a+b)/2\\y&(a+b)/2&(y+u)/2\end{pmatrix},
 \qquad L=\tfrac12\begin{pmatrix}x&a-b\\a-b&y-u\end{pmatrix}.
$$

Tensor with the five qubits $(1,0)$, $(s,\pm z)$, $(z,\mp s)$ in that order, where $s=\sqrt l,\ z=\sqrt h$. The first ready branch supports only target, plus 1 and minus 2. The second exchanges 1 and 2. Divide the target component in each output branch by $s$. Write $v$ for the squared norm of the minus component in its permitted ready branch, and $d$ for its inner product with that rescaled target component. Here $d$ is a matrix entry, distinct from the earlier error statistic. The ready block, the even part of the last branch and its odd part must be positive:

$$
 D=\begin{pmatrix}1&x&d\\x&x&cb\\d&cb&v\end{pmatrix},\quad
 N=\begin{pmatrix}2+2\sqrt2&(1+\sqrt2)y-d\\
 (1+\sqrt2)y-d&(y-v+cu)/2\end{pmatrix},\quad F=y-v-cu .
$$

Indeed plus 1 and minus 2 have spin overlap $c$. The two minus probes can overlap only in the last branch and have spin overlap $c$ as well. The last branch must provide the remaining target–minus entry $(z/s)y-d$. Its target norm squared after rescaling is $c/l$. These observations account for all entries.

Conversely factor the five positive blocks into vectors. Undo the half-sums and half-differences and the target rescaling. Adding the output Gram matrices gives exactly the entrywise product of the tag Gram matrix with that of the qubits. Thus there is an isometry sending the products to those outputs. Upon normalizing each nonzero projected tag, the squared overlaps become $x$ or $y$. Any zero component could instead be assigned an orthogonal new flag and a permitted record. The mixer at the maximum has no zero input. This proves that the original optimum is exactly the largest $(x+y)/2$ subject to positivity of the five blocks. The projected vectors need not retain the original mixed states. They construct a new pure-state realization at least as good.

## Certificates independent of search precision

The [certificate](threeanswers-certificate.csv) lists exact fractions and a convenience decimal column. Reproduce with `python3 LocalExchange/threeanswers.py` and the [recorded environment](README.md#replay). Only the search and numerical mixer need floating point. The sign checks for the following proof use rational arithmetic.

* **Feasible lower bound.** The nearest 32-place values fail a leading minor at about $-5.95\times10^{-33}$. Mix those seven numbers with $(.1,.1,.01,.01,.01,.05,.05)$ using weight $10^{-22}$ on the latter. All leading minors become strictly positive at both ends of a rational interval enclosing $\sqrt2$. Each block is affine in this root for fixed variables, so positivity holds throughout. The lower witness uses more output dimensions than the optimal limiting design.
* **Upper bound.** For each block $M_i$ take the listed vector $q_i$ with a final 1 appended, and its positive multiplier $\lambda_i$. The vector of the scalar block is simply 1. The affine function $H=(x+y)/2+\sum_i\lambda_i q_i^\top M_i q_i$ bounds the objective from above. Each variable has absolute value at most one by the Gram interpretation. Add the absolute values of the seven linear coefficients to the constant term. Take the worse endpoint of the same root interval. The resulting rigorous gap is below $10^{-21}$. This excludes [the earlier separate-effect optimum](onebudget-failed.csv).
* **Existence of an exact small mixer.** Set $M_i q_i=0$ for every block and set the seven linear coefficients of $H$ to zero. These are 18 equations $f=0$ for the seven variables, six free vector entries and five multipliers. Take a box of radius $10^{-18}$ about the listed centers $t$. In the program $B$ is a rational approximation of the inverse derivative there. The interval checks give $\|Bf(t)\|_\infty<5.1\times10^{-33}$ and $\sup\|I-Bf'\|_\infty<2.4\times10^{-11}$ using the induced row-sum norm. Unit central differences are exact for the derivative because the degree in any one variable is at most two. Thus $v\mapsto v-Bf(v)$ is a contraction of the closed box into itself. The derivative estimate also makes $B$ invertible. Its fixed point is a root. All multipliers stay positive. Each block's leading submatrix excluding the last row and column stays positive definite. At the root the displayed null vectors then imply positive semidefiniteness and exactly one zero eigenvalue per block. Equality in the constant affine upper bound proves global optimality. This does not assert uniqueness of all possible apparatus designs.

The ranks are two and one for $K,L$, two for each copy of $D$, and one and zero for $N,F$. Three real tag coordinates and five active output coordinates therefore suffice.

## Attempts to break the result

An independent search in amplitudes, with the tag vectors split into parts even and odd under exchanging the questions, gives .73519139296266. It supplies a numerical comparison only. The reconstructed six-by-six orthogonal mixer agrees with the requested Gram matrices and output map to better than $10^{-7}$. In 800,000 simulated starts with uniform preparation labels and seed 81013, the target splits were .14711, .14550 and .70739. All branch frequencies were within .004 of the exact values, all matched answers passed and all chosen stores could pay. The sample sizes are separate numerical checks. No laboratory observations enter this calculation.

The target balance and paid amount remain stipulated. With nonzero errors use [the two-probe comparison](onebudget.md) instead of treating the sharp optimum as a statistical rejection threshold. The next question is simpler and more stringent. Require the *unmatched* outcomes to follow the same projector rule.
