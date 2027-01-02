# 65O · The fastest rule fails under a change of analyzer

[Index](README.md) · [Prior work and test design](whichbasis-protocol.md) · [Program](whichbasis.py) · [Data](whichbasis-data.csv) · [Complex pairs](whichbasis-random.csv) · [Trials](whichbasis-trials.csv) · [Replay](README.md#replay)

Put a balanced mixer after the sorter from [65N](otherpulse.md). Count both exits. A mixer without delay cannot change how much of a pulse has already come out. But it can erase the distinction between the two frequency ranges in the **exit counts**. For the same device the inferred upper limit goes from 80% to 100%. The actual early fraction stays at 80%.

This rules out the idea that a frequency sorter always gives the fastest response allowed by whichever analyzer we choose afterward. There is a more useful question. **Can the tightest of those limits be reached?** Two small matrices answer it. Sometimes reaching the limit would require a negative squared amplitude.

![The ceiling changes when we rotate the analyzer. A negative eigenvalue prevents attaining even the lowest ceiling.](whichbasis.png)

## A precise version of the test

Keep the causal, lossless column and growing probe of [65M](thresholdlag.md). Resolve the output into $d$ visible directions and an internal space $K$ on which the analyzer does nothing. Arrange the vector amplitudes as a matrix $F(z)$ with $d$ rows and one column per hidden direction. Thus $\operatorname{tr} F(w)F(w)^\dagger=1$ on the real axis almost everywhere. Assume finite $d$ and allow any separable $K$. The measurable quantities are
$$
 A=\mathbb E_- FF^\dagger,\quad B=\mathbb E_+ FF^\dagger,\quad
 C=\operatorname{tr}F(i)F(i)^\dagger.
$$
The two expectations use the conditional Lorentzian weights of 65M on negative and positive detunings. The first two matrices are the ordinary coherences reconstructed by repeating those calibrations with different analyzers. Use positive definite $A,B$ of trace one for the matrix test below. An immediate unitary $U$ acting on the rows changes the calibrated probabilities to the diagonals of $UAU^\dagger,UBU^\dagger$, leaving $C$ unchanged.

**All bases.** In an eigenbasis of $A-B$, change basis once more by a discrete Fourier matrix. Every resulting diagonal difference is $\operatorname{tr}(A-B)/d=0$. The overlap ceiling there is one. If the device attains it, $C=1$ and the Hardy mean-square identity for the whole column gives $\int\|F(w)-F(i)\|^2d\mu(w)=1-C=0$, with $d\mu=dw/[\pi(1+w^2)]$. Thus only a constant column can attain every ceiling. Conversely a constant column does so. This conclusion does not need invertibility.

## The best analyzer and an extra restriction from causality

Let
$$
 R=A^{-1/2}(A^{1/2}BA^{1/2})^{1/2}A^{-1/2},\qquad
 J=(AR+RA)/2 .
$$
Here $J$ denotes a symmetrized product, unrelated to phase rotation. $R$ is positive with $RAR=B$. The minimum analyzer overlap is the [known root fidelity](whichbasis-protocol.md)
$$
 b_*=\operatorname{tr}(AR)=\operatorname{tr}\sqrt{A^{1/2}BA^{1/2}} .
$$
Indeed for each basis vector $v$, Cauchy–Schwarz on $A^{1/2}v,A^{1/2}Rv$ gives $\sqrt{(v^\dagger A v)(v^\dagger B v)}\ge\Re(v^\dagger ARv)$. Sum over the basis. Equality holds in an eigenbasis of $R$.

**Attainment criterion with only the two band averages fixed.**
$$
 \boxed{C=b_*\text{ is possible exactly when }J\succeq0
 \text{ and }\operatorname{rank}J\le\dim K.} \tag{1}
$$
This assumes a fixed linear causal column, arbitrary memory in its filter and no requirement to match pointwise spectral matrices. The proof also identifies the early output coherence matrix in the equality case.

**Necessity.** Use the eigenbasis $R=\operatorname{diag}(r_j)$. The diagonal weights are $A_{jj}, B_{jj}=r_j^2 A_{jj}$. Equality in [65N, Eq. (1)](otherpulse.md) forces each entire row to have the form
$$
 F_j(z)=r_j^{\,1/2+i\log z/\pi}W_j,\qquad W_j=F_j(i).
$$
Here $0<\arg z<\pi$. This is the scalar outer function with the two prescribed moduli times a fixed direction. To recover the off-diagonal terms take $t=\log |w|$. The conditional density on either half is $\operatorname{sech}(t)/\pi$. Its Fourier integral at $u$ equals $1/\cosh(\pi u/2)$ by substituting $s=e^{2t}$ into the Euler beta integral. For $u=\log(r_j/r_k)/\pi$ the factor is $2\sqrt{r_jr_k}/(r_j+r_k)$. On the negative half the two row amplitudes also supply $1/\sqrt{r_jr_k}$. Consequently
$$
 A_{jk}=\frac{2(WW^\dagger)_{jk}}{r_j+r_k},\qquad WW^\dagger=J .
$$
A Gram matrix is positive semidefinite and its rank cannot exceed the number of internal directions.

**Sufficiency.** Choose any such factor $W$ and define $F$ by the displayed row formula. It is bounded analytic and has unit squared norm on both real half-axes since the diagonal powers are exactly the required probabilities. It is contractive inside by the maximum principle, or directly by geometric interpolation of the two sets of powers. The negative average is $A$ by the same integral. The positive one is $RAR=B$. Rotate back to the observed basis. The early fraction is $\operatorname{tr}J=b_*$. The construction does not need to guess an initial detector outcome.

### Why a negative direction cannot be hidden in a limiting sequence

Let $s_j=r_jA_{jj}$ and divide each row by its scalar outer factor of boundary squared moduli $A_{jj},B_{jj}$, giving ratios $H_j$ as in 65N. Write $a_j=H_j(i)$. Replacing $H_j$ by $a_j$ in each row gives an approximate column $F^0$ with the same center. If $\delta=b_*-C$, the negative-half mean squared column difference is at most $2\delta\max_j(1/r_j)$ by (1) of 65N. The original and approximate columns have norm at most one on the boundary. Thus the operator norm of their negative coherence difference is at most $2\sqrt{2\delta\max_j(1/r_j)}$ by Cauchy–Schwarz. Symmetrizing with $R$ costs at most another factor $\|R\|$. The symmetrized matrix for the approximate column equals $F(i)F(i)^\dagger$. Hence even approaching the ceiling requires the target matrix to be a limit of positive matrices of the allowed rank, a closed condition.

## Worked examples and an important distinction

Take
$$
 A=\begin{pmatrix}.2&c\\ c&.8\end{pmatrix},\qquad
 B=\begin{pmatrix}.8&c\\ c&.2\end{pmatrix},\qquad 0\le c<.4.
$$
Then $R=\operatorname{diag}(2,1/2)$ and $J$ has diagonal .4 and off-diagonal $1.25c$. Direct detection always gives the smallest ceiling .8, while an equal real mixer gives the same first-port probability $.5+c$ on either half, hence ceiling one. A quarter-turn before that mixer makes the probability .5 for real $c$.

* For $c=.24$ the eigenvalues of $J$ are .7 and .1. Two internal directions suffice. A single mode at each exit cannot attain the bound at those measured coherences.
* At $c=.32$ just one internal direction suffices.
* At $c=.38$ one eigenvalue is $-.075$. No number of hidden directions suffices.

There is a simple numerical separation in the last case. The two scalar outer factors have product of magnitudes .4 on **both** halves. Replacing the normalized rows $H_1,H_2$ by their constant terms changes the full weighted mean cross term by at most $.4(\sqrt{1-\|a_1\|^2}+\sqrt{1-\|a_2\|^2})\le .4\sqrt{5\delta}$ by Cauchy–Schwarz. The constant terms can contribute at most .32 by the integral above. Thus $.38\le .32+.4\sqrt{5\delta}$ forces $C\le .7955$. The exact optimum in that case is open.

Are these matrices themselves physically impossible in the model? No. Let $D=A^{-1/2}BA^{-1/2}$, and take
$$
 F(z)=A^{1/2}D^{\,1/2+i\log z/(2\pi)} .
$$
It has **pointwise** coherence $A$ and $B$ on the two halves and early fraction $\operatorname{tr}(A^{1/2}D^{1/2}A^{1/2})$. This is the established [two-weight interpolation formula](whichbasis-protocol.md). It gives .38435 at $c=.38$ and .72954 at $c=.24$. At .24 allowing the coherences to vary inside the halves raised the attainable fraction to .8 while keeping their averages. The information specified by the calibration matters.

## Reproduction and possible test

Run **python3 -B whichbasis.py** from this directory, seed 65015. The script integrates the full matrix functions independently over $-35<\log|w|<35$ on each side. The omitted conditional mass is at most $4 e^{-35}/\pi$. It checks the eigenvalue obstruction, both spectral constructions and three analyzers. Among [40 additional complex pairs](whichbasis-random.csv), 33 passed the positivity condition and seven required the alternative construction for a feasibility example. All quadrature discrepancies from target matrices were below $5\times10^{-14}$. These examples test the algebra. Their frequency among random pairs has no physical meaning.

Use the [65M calibrations and counting precautions](thresholdlag.md). Test the $c=.24$ construction with 100,000 independent triggers for each half in each of the direct and balanced bases and a fifth family measuring early output. Check the mixer separately for dispersion, losses and relative delay. Keep all events, widening bounds for unclassified exits and charging biases from missed or multiple outputs, finite pulses and drift. For each of five probabilities allow .003 systematic and .01 sampling error. For each analyzer, minimize its overlap by taking the two extreme separated endpoints of the calibration intervals, clipped to $[0,1]$. Reject simultaneous saturation if measured early fraction plus .013 lies below either floor. Use both sides of all five intervals, giving risk at most $10e^{-20}$ plus calibration risk.

Under the stated alternative even widening by .026 at both ends around .74 gives a balanced floor above .99, against an early upper estimate at most .826. The same simultaneous probability bound controls a miss. The [simulated trials](whichbasis-trials.csv) gave .79886 against the balanced floor .99954, rejecting the fastest-in-every-basis rule. A frequency-independent column with two equally weighted orthogonal internal directions passed. This test has no claimed power to resolve the .0045 separation at $c=.38$. Determining the matrix condition experimentally would require full tomography including relative phase and independent uncertainty bounds.

The conventional calculation uses the same mode amplitudes. The two matrices add visible coherence data missing from exit counts. The criterion decides when the best distinguishing analyzer allows an extremum. It selects no privileged physical detector or amount of action.
