# 63I · Four error rates test a short deadline

[Index](README.md) · [Prior work and test design](budgettime-protocol.md) · [Program](budgettime.py) · [Data](budgettime-data.csv) · [Limits](budgettime-rates.csv) · [Steps](budgettime-steps.csv) · [Checks](budgettime-tests.csv) · [Replay](README.md#replay)

A proof requiring two exact zeros is hard to test. Here is a version using **four measured error rates**. At a deadline of six time units, test two calibrated devices. For each, count how often the mark is missing at the deadline and how often a common readout guesses the wrong device. Use independent launches for each rate.

If there are at most **two errors in each group of 10,000**, the calibrated single-resonance explanation below fails a conservative test. That's an illustrative rejection region for future data. We have no such experimental data. A hidden label telling the analyzer which device was used would also pass the apparent performance target and invalidate the comparison.

![A residual mark loss reduces the required overlap. With no observed errors the statistical upper limit eventually drops below the exclusion threshold](budgettime.png)

## Precisely what is rejected

Assume [63G's](scatter.md) lossless single pole, one normalized pure input envelope supported in $[0,T]$, no bypass or independent label, initially empty resonance and two symmetric detunings $\pm a$. The same input and binary readout are used for both signs. Count all trials. The readout may even have access to the stored excitation at the deadline as well as the entire emitted wave. No further gap-dependent evolution can be used. Any later mode processing must be common to both. The independent calibration intervals are
$$
5.98\le T\le6.02,\qquad 0.495\le a\le0.505,\qquad
0.275\le\kappa\le0.285.
$$
Times and angular frequencies are in reciprocal units. Centering and loss must also be checked. The calculation does not optimize a two-port device, a preparation correlated with the answer or a device with extra resonances.

## First allow imperfect distinction with exact reset

Let $f_0$ be any normalized pulse emptying both devices. The [63H representation](beam.md) gives a clamped helper $u$ in physical time. Define
$$
A=\|u'\|^2/\|u\|^2,\quad B=\|u''\|^2/\|u\|^2,\quad
b=a^2-\kappa^2,\quad l=2\kappa a,\quad \rho=a^2+\kappa^2 .
$$
These $A,B$ use the actual duration. Write $N=B-2bA+\rho^2=\|f_0\|^2/\|u\|^2$ and $c=\langle y_+,y_-\rangle$. Expanding the two outputs without setting their inner product to zero gives
$$
1-\operatorname{Re}c=\frac{2l^2}{N},\qquad
\operatorname{Im}c=\frac{2l(A-b)}{N}.
$$
From the clamped beam quotient we have $B+2\rho A+\rho^2\ge64\rho/T^2$. This uses a deliberately rounded-down **proved** constant. Indeed $AT^2\ge\pi^2$ by the ordinary Dirichlet inequality, $\sqrt B T^2>(3\pi/2)^2$ by the first zero-tension clamped root $\cos p\cosh p=1$ in $(3\pi/2,2\pi)$, and $B+\rho^2\ge2\rho\sqrt B$. Thus $2(A+\sqrt B)T^2>13\pi^2/2>64$.

Put $M=\rho(64/T^2-4a^2)$ and suppose $M>0$. Since
$$
B+2\rho A+\rho^2=N+4a^2 A,
$$
the quotient inequality implies
$$
(M+2l^2)\operatorname{Re}c+4a^2 l\operatorname{Im}c\ge M.
$$
Thus $|c|\ge m=M/\sqrt{(M+2l^2)^2+(4a^2l)^2}$. Use zero for $m$ when $M\le0$. For the stated box, $M\ge0.23916$, $l\le0.28785$ and $a\le0.505$. The ratio increases with $M$ and decreases with the other two arguments when varied independently. These bounds give **$m\ge0.478$**. A shorter deadline forces a nonzero overlap even when both resonators finish empty.

## Next allow a measured residual

The two linear functionals $Zf=(z_+(T),z_-(T))$ have kernels in the sense of inner products
$$
k_\pm(t)=\sqrt{2\kappa}\,\exp[-(\kappa\mp ia)(T-t)] .
$$
The two diagonal entries of the Gram matrix $ZZ^\dagger$ equal $1-e^{-2\kappa T}$. Its off-diagonal modulus is at most $\kappa(1+e^{-2\kappa T})/\sqrt{\kappa^2+a^2}$ by direct integration. Hence the smaller eigenvalue is bounded below by
$$
g=1-e^{-2\kappa T}-\frac{\kappa(1+e^{-2\kappa T})}{\sqrt{\kappa^2+a^2}} .
$$
Take $\kappa=0.275,T=5.98$ in the exponential and $0.285,0.495$ in the numerator and corresponding denominator of the ratio. This yields **$g\ge0.445$**. A nonpositive lower bound would make this correction uninformative.

Let $r_\pm=|z_\pm(T)|^2$ denote the two measured absence probabilities. Project the input off the span of the kernels. The squared norm removed is $(Zf)^\dagger(ZZ^\dagger)^{-1}Zf\le(r_++r_-)/g$. Normalize the surviving pulse to obtain an exactly resetting $f_0$. If the right side is at least one, give up the test. Otherwise the angle between $f_0$ and $f$ is at most $\beta=\arcsin\sqrt{(r_++r_-)/g}$.

For each hypothesis the map $f\mapsto(y,z(T))$ preserves inner products by flux conservation and polarization. The angle change for each final state is therefore at most $\beta$. Let $e_+,e_-$ be the two wrong-answer probabilities. The output angle is at most $\arccos m+2\beta$. On the other hand any binary measurement bounds the output overlap above by $\sqrt{(1-e_+)e_-}+\sqrt{e_+(1-e_-)}$, by applying Cauchy–Schwarz separately to its two effects. This is the [standard measured fidelity inequality](budgettime-protocol.md). For small errors combining the angles gives
$$
\boxed{\arcsin\sqrt{e_+}+\arcsin\sqrt{e_-}
+2\arcsin\sqrt{\min(1,(r_++r_-)/g)}\ \ge\ \arcsin m.}
$$
When the first two terms alone reach $\pi/2$ the inequality is automatic. The projection is a proof device. No measurement of the complex overlap or phase of the residual is required.

## Fixed decision rule

Take one-sided Clopper–Pearson upper limits for each of four independent binomial counts at tail probability 0.00025. For $k<N$ use the $1-0.00025$ quantile of $\mathrm{Beta}(k+1,N-k)$, or 1 for $k=N$. Add 0.005 per rate as an independently justified upper bound on absolute systematic error and clip to 1. Assign failed reads in advance and include their effect. No postselection, fitting of the analyzer on these trials, or scanning the deadline. Reject if the boxed left side using these four upper limits is **strictly smaller** than the right side with $m=0.478,g=0.445$. The union-bound sampling risk is at most 0.001 conditional on the calibration bounds. A separately estimated calibration confidence would need its own risk allocation.

With equal upper limits the critical rate is about 0.00633317. Two failures in 10,000 yield 0.006286 after the allowance. Three in each yield 0.006478 and the test is inconclusive. With zero failures, 6,218 trials per rate suffice under these same assumptions. The [common one-sided Hoeffding comparison](budgettime-rates.csv) gives 0.02536 even for zero failures in 10,000 and cannot make this exclusion. Exact binomial limits need stable independent trials with the same probability within each group.

## Attempts to break it

Run **python3 -B budgettime.py** here. [The controls](budgettime-data.csv) use exact Fourier propagation and Gauss integration. The original 8.47966 design has essentially zero overlap and lies outside the short deadline. Compressing its input to six units and changing the linewidth to 0.28 gives small overlap 0.13846 but leaves 4.693% of the norm stored on each alternative. A pulse redesigned for exact return at this time instead has overlap 0.65531, above the nominal 0.51256 lower bound. Appending an orthogonal label supplied by the device makes the two complete outputs perfectly distinguishable while the two down probabilities stay zero. This intentional violation shows why the single-channel hypothesis matters.

[96 random complex pulses](budgettime-tests.csv) use seed 630901. The simulation forms the endpoint functionals, explicitly projects off their span, then compares both output vectors with the inequalities. A separate DOP853 calculation checks the final amplitudes for the controls and eight random inputs. [A causal step recursion](budgettime-steps.csv) refines the shortened pulse independently. Tolerance $10^{-8}$. No physical trials were performed.

A violation tests the single stationary pole, preparation, duration and measurement assumptions together. A second mode, a bypass, uncontrolled loss or information leaked about the gap could all require a new comparison. It would not demonstrate a departure from quantum mechanics. The geometry converts a statement about exact waveforms into a restriction on four directly testable rates.
