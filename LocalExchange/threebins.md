# 71F · Two meters with three labels each

[Index](README.md) · [Prior work and test design](threebins-protocol.md) · [Program](threebins.py) · [Data](threebins-data.csv) · [Joint table](threebins-joint.csv) · [Trials](threebins-trials.csv) · [Replay](README.md#replay)

**Give each of two meters just three labels.** On every run record both labels and add one entry to a three-by-three table. If two hidden alternatives completely explain their shared behavior, each row is built from the same two patterns. There cannot be three independent patterns.

A field result makes that familiar statistical test relevant. With our locality assumptions, if *any* of the scale moment problems is ambiguous, at most two patterns can survive at large spatial separation. This version needs no access to the hidden gain and no switching between two special vacuum preparations. An experiment still has to establish how far apart is far enough.

![Three common gains can produce a full-rank pair table without reading the gains](threebins.png)

## Field implication

Take the polynomial theory of [70W](onecenter.md) and the bounded product locality of [71A](onemeter.md) on that same space. Work in its invariant state $\Omega$. Let $E_i,F_j$ be finite local positive operator valued partitions of unity. Translate the second apparatus spatially by y, using the same calibration. For spacelike separation write
$$
 J_{ij}(y)=\langle E_i\Omega,U(y)F_j\Omega\rangle .
$$
These are joint probabilities for commuting effects with the product joint rule. Assume at least one weighted moment problem in [70Z](sharpcriterion.md) is indeterminate. Then
$$
 J_\infty=\lim_{|y|\to\infty}J(y)
$$
exists and is a mixture of at most **two** product probability tables. In particular $\operatorname{rank}J_\infty\le2$ and the matrix of connected correlations has rank at most one.

1. The weak limit of spatial translations is the invariant projection P. On polynomial vectors this follows pointwise from decay of all cross pairings by [70Y](sharpfields.md). Density and the uniform operator norm one extend the weak limit to arbitrary vectors. Consequently $J_{\infty,ij}=\langle PE_i\Omega,PF_j\Omega\rangle$.
2. Take a common subnet of spatial averages for all the effects. The limits are positive, sum to identity within each meter, and generate an abelian algebra N with the weak polynomial commutation proved in 71A. Their vacuum vectors are exactly the projected vectors in step 1.
3. For **every** projection Q of N the proof of [71B](onebit.md) shows that at least one of its two representing moment measures has no positive support. Thus either Q or its complement annihilates $V^n\Omega$ for all $n\ge1$, by their squared norms. On $L=\overline{\operatorname{span}}\{V^n\Omega:n\ge1\}$ every projection, hence every operator of N, acts by a scalar. This uses the impossibility of splitting into two positive parts in step 3 of 71B, even if the two particular rates there happen to agree.
4. Within $P\mathcal H$ the orthogonal complement of L has dimension at most one since adding $\Omega$ completes the polynomial span. It is invariant under N because N commutes with P and L reduces it. The averaged effects take scalar values on each of these at most two spaces. Positivity and normalization give probability vectors on each. Their mixture weights are the squared norms of the respective projections of $\Omega$. This proves the claim.

Rank testing itself is [established statistics](threebins-protocol.md). The field work here is the reduction to two alternatives. A rank-three limit forces the weighted criterion under these hypotheses. A lower rank is inconclusive. This tests neither the number of particles nor the full dimension of the field.

## A worked analogue and its errors

Independently resample a common squared gain from .0001, .02 and 2.9799 equally. Conditional on it, generate two independent unit Gaussian quadratures times the gain amplitude. Each labels absolute readings using cuts .035 and .4. The conditional label probabilities are the differences of $\operatorname{erf}(x/\sqrt{2v})$ at bin endpoints. The joint table is the average of their outer products. [Independent integration](threebins-joint.csv) gives third singular value .16845. Removing the middle source gives zero to numerical precision. Ordinary quantum Gaussian readouts and classical noise give the same table.

For the registered 30,000 independent **pairs**, reject rank at most two for an estimated third singular value above .06. Require an independent bound .01 on the operator-norm difference between the true sampled law and the target limiting table. This includes separation error, common electronics, gain and bin bias, and loss. Preassign missing results to a bin and include their effect in that budget. For a table estimate $\widehat J$ and sampled population J, nine Hoeffding bounds and the Frobenius norm give
$$
 \Pr(\|\widehat J-J\|_{\rm op}>t)\le18e^{-2Nt^2/9}.
$$
No independence of cells is needed. Singular values move by at most the operator norm. Taking $t=.05$ under the null and $.16844585-.07$ for the registered alternative gives risks below $1.04\times10^{-6}$ and $1.57\times10^{-27}$. [Direct pairs](threebins-trials.csv), seed 71006, pass the two-size checks. A spatial grid within one global vacuum sector does not supply independent realizations of its scale law.

## Failed shortcut

One scale with Gaussian correlation .97 already gives [exact numerical rank three](threebins-data.csv) at the chosen tolerance. Its third singular value is only .000628, below the registered threshold, while the discrepancy from independent meters is .255 in operator norm. The calibration premise fails. In the limiting case of identical ordinary readings the table is diagonal, and using equal-probability thirds would give a third singular value of 1/3. This is a separate illustration, not a retuned success on the registered bins.

**Decision.** A single unconditioned preparation can suffice in the infinite-separation model. A programmed independent-channel analogue can implement the comparison today. Without a finite separation certificate the field conclusion still requires an extrapolation. The next task is to derive or break such a certificate.
