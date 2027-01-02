# 88J · Twelve live modes suffice

[Index](README.md) · [Prior work and test design](zzthin-protocol.md) · [Program](zzthin.py) · [Data](zzthin-data.csv) · [Settings](zzthin-settings.csv) · [Checks](zzthin-checks.csv) · [Wave trials](zzthin-trials.csv) · [Replay](README.md#replay)

**A stage only needs three possible exits.** Send light to the first counter, the second counter, or the next stage. The enormous tree of intermediate guesses in [88I](zzsilent.md) gives the probabilities we want. A filter can produce just those probabilities. Twelve live modes suffice throughout, independent of how many stages we run.

The six-stage 70/30 receiver has the same calculated lossless error of **2.26%** with a maximum of 1,655 visits instead of 1,698. The two-stage design uses **more** visits, 23 versus 14. Fewer paths do not imply fewer trips.

![Three probabilities for one stage and visits by stage under both schedules](zzthin.png)

## A signal that survives a silent exit

[The 88B effects](zerotrace.md) in the binary case each have rank two. Stack two rows per outcome from their spectral square roots to obtain a four-mode isometry, and extend it to a unitary. One programmed forward call prepares the normalized four-component signal $v$. Let $P$ select the last two components. The [88F rotation](zzpasses.md)
$$
 W=(2vv^\dagger-I)(I-2P)
$$
has on the occupied span only the phases $z=e^{\pm i\varphi}$ where $\cos\varphi=1-2q$ and $q=\|Pv\|^2$. Applying it conditional on one meter direction uses two visits. Only the known reflections need be controlled. The programmed forward and inverse sweeps act identically on all meter directions, cancelling on the idle part. This requires the same device to act on every live path label.

For each stage let $a_1(\varphi),a_2(\varphi),a_3(\varphi)$ be the probabilities of the two votes clearing the threshold and of deferral. In the first stage $q=(1-\cos\varphi)/2$. In later stages the sine-window vote is an even trigonometric polynomial of degree at most $M-1$ by the [Fourier formula](zzpasses.md). Substitution in the binomial tails for $r$ votes gives **three nonnegative even trigonometric polynomials summing to one**, of degree at most $D=r$ in the first stage or $r(M-1)$ thereafter.

By Fejér–Riesz each $a_i$ is $|f_i(z)|^2$ on the unit circle for an ordinary polynomial of degree at most $D$, using zero for an absent exit. The normalized three-component polynomial $f$ is implementable in $D$ conditional uses of $W$ by the [known polynomial-state synthesis](zzthin-protocol.md). The three-mode version follows directly. If $f=\sum_{k=0}^d f_k z^k$ with $f_d\ne0$ and $d>0$, then $f_0^\dagger f_d=0$ from the top Fourier coefficient of the norm. Project onto $f_d$ by $Q$. Multiplying by $I-Q+z^{-1}Q$ removes the top degree without introducing a negative power. The norm on the circle stays one. Recurse down to a constant unit vector, then reverse using $I-Q+zQ$. This uses three meter directions and four signal modes, **12 live modes**. It is an upper bound on width.

With the signal in an eigenmode, the conditional result on meter exit $i$ multiplies that eigenmode by $f_i(z)$. Orthogonal eigenmodes contribute incoherently to the exit power, and both phases have the **same** exit probabilities by evenness. On a silent exit the relative phase can change. The state nevertheless stays in the same two-phase span and the next stage has its original probabilities for every such state. Relabel the four continuing modes as a fresh meter input, replacing the other two directions with vacuum. The outgoing modes have already terminated in counters. No external record of the surviving amplitudes is needed. The zero-probability case requires no conditional state.

## Controls, depth and loss

Use [the saved settings](zzthin-settings.csv). Select stage count and stage. Step zero is the real three-vector of input amplitudes. Each subsequent row gives a unit vector $u$ defining $Q=uu^\dagger$ in chronological order. On the occupied modes apply
$$
 I_{12}+Q\otimes(W-I_4).
$$
Output blocks one and two each have four destructive ports that can be grouped. Only block three continues. In the exact final stage it is empty. A numerical residual there is assigned a fair guess. Time-resolved counters can be shared if their recovery and the topology permit. Twelve is the number of simultaneously live path modes in a time-controlled implementation, excluding terminated outputs. A static spatial unfolding uses additional copies of the controls. Nothing here gives a self-powered clock.

The six-stage filter has 827 rank-one settings plus six initial vectors. The stage visit counts are 83, 132, 300, 476, 540 and 124. Only the first stage adds the initial preparation. This scaling preserves the [88I orders](zzsilent.md) for cap, mean and passive loss. It does **not** preserve the exact time or loss record. At per-call loss $1/1698$ the cap-1,655 receiver has mean 493.85 occupied visits, 29.08% erasures and 11.80% error, versus 492.48, 29.00% and 11.91% in the tree. For two stages at loss $1/14$ the corresponding errors are 28.64% and 27.08%. The probability comparison changes sign between these examples.

## Independent implementation and limits

Run **python3 -B LocalExchange/zzthin.py**. An initial development run missed the quadrature import. The program uses 131,072 Fourier samples of each positive regularization $(1-3b)a_i+b$ with $b=10^{-10}$, produces a one-sided logarithmic factor and strips the highest directions. The numerical floor changes any exit probability by at most $2b$ before approximation. Check 4,096 grid phases and a separate 3,001 shifted phases, including their negatives. Maximum deviation from the unregularized targets was below $2.1\times10^{-10}$. This is a numerical check for the two chosen depths. The exact theorem does not require regularization.

A separate computation propagates [the full twelve-mode matrices](zzthin-trials.csv) from an adaptive pulse solution. Inject an additional known-form phase twist commuting with $W$ to test dependence on the surviving eigenphases. The unconditional stage probabilities differ from the original ideal tree by under $7.5\times10^{-10}$ at the tested launches, including the tie. Refining the integrated pulse comparison from 192 to 384 nodes per side changes tabulated means and errors by less than $10^{-10}$. Randomly flipping the phase of the delayed meter direction with equal probabilities destroys its interference at every step. The remaining meter operation is independent of the signal phase. The primary six-stage error is then 50.01% for the programmed labels, worse than a blind prior guess.

For an instrument check choose the two stages and 70/30 launches. At independently verified negligible loss the ideal calculation predicts .25019 error versus .50000 with the random phase control. Use 1,000 independent blocks per setting and reject no improvement above .05474 plus certified bias, one-sided at .05. Include all lost events, calibrate phase and mode leakage, verify the programmed forward and inverse maps match and audit any controller access to the launch setting. With measurable loss use the actual schedule and loss flags in the prediction. The saved settings specify ideal controls, without a fabrication-error guarantee.

The simplification follows from prior signal-processing mathematics. It preserves a probability law using a much smaller apparatus in the live path count. It still requires a complicated sequence and a reversible programmed star. A more direct physical model could let the two branch waves simply accumulate relative phase.
