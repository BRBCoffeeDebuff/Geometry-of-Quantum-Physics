# 85B · One later probe is enough

[Index](README.md) · [Prior work and test design](aftermark-protocol.md) · [Program](aftermark.py) · [Data](aftermark-data.csv) · [Bounds](aftermark-bounds.csv) · [Trials](aftermark-trials.csv) · [Replay](README.md#replay)

Suppose the receiver really does keep the first label. It locks the clock away. Someone else gets the remaining wave and can ask just one question, “Is it in port 2?” Could that be a physical output of the same quantum measurement?

**Even this one later test rules out the proposed output.** In two different lotteries producing exactly the same input density matrix, count how often the first mark is 1 and the answer is yes. In the simulation these joint rates were 3.76% and 7.51%. No timestamps, precise power readings or selection of successful trials were needed.

![The amount a rival can hold is bounded by the angle it still has to travel. One binary probe distinguishes the preparations for the all-contact rotation, while targeting only the winner removes this difference.](aftermark.png)

This test requires a specific physical premise. The remaining wave must be available for a calibrated probe in its contact state. A private coordinate with no such physical output need not meet this prediction.

## Two procedures for making one state

Use three orthogonal modes. A row of probabilities $p$ means the pure state with entries $\pm\sqrt{p_i}$. Randomize each sign independently and do not supply it or the chosen row to the measurement device. Different trials are independent. Let $w=.997/(.997+.74)$.

| Lottery | Main row, probability $w$ | Balancing row, probability $1-w$ |
|---|---|---|
| A | (.24,.75,.01) | (.001,.001,.998) |
| B | (.24,.01,.75) | (.001,.998,.001) |

The signs remove off-diagonal terms in the mean. Since $.74w=.997(1-w)$, the two input states both equal $\operatorname{diag}(.138181,.430910,.430910)$ to the displayed precision. For any fixed quantum process the probability of the joint record is $\operatorname{tr}(E\rho)$ for some single effect $E$. The predicted difference is zero, even allowing an inaccurate first measurement, internal memory initialized independently, loss or a second experimenter with access to the first label. For a sharp label the known [measure-and-prepare theorem](aftermark-protocol.md) gives the stronger statement that the conditional physical output must be fixed by the label.

An optional remote check uses the purification $\sum_i\sqrt{\rho_{ii}}|ii\rangle$. The two ensembles of weighted rays $(\lambda_k,\psi_k)$ correspond on the remote side to complete effects $\lambda_k\rho^{-1/2}|\bar\psi_k\rangle\langle\bar\psi_k|\rho^{-1/2}$ in this real diagonal basis. Their sum is identity. Averaging all remote outcomes must leave the local joint frequency unchanged. Applying the proposed per-ray mechanism to those conditional states would violate that requirement. Discard that extension. This is a mathematical consistency test and provides no evidence of actual signaling.

## A bound for any wave meeting all the scheduled zeros

Keep the known uniform simplex race, a normalized residual wave with no other modes and the speed bound from [85A](allzeros.md). Suppose that, if undisturbed, every eligible mode would actually reach its scheduled zero. The first label is retained and at that instant one may instead interrupt to test the wave. Its power fractions then are $Q$. Suppose an independently calibrated yes/no probe of port 2 has probability $d+(1-d)\eta Q_2$. This is for example the usual one-excitation projection followed by efficiency $\eta$ and independent false-positive probability $d$. It is an added coupling, with no automatic conversion from a classical field to a photon.

Consider the main rows. Given first label 1 the high-gain rival $j$ (2 for A, 3 for B) has gain $h=.75$. Write $r=R$ for the first score. The change of variables in [84X](outward.md) gives density $2(1-r)$ and $X_j=rh+(1-r)Y_j$, where $Y_j$ is independent uniform on $[0,1]$. This rival is eligible with probability $h$ independent of $r$. Conditional on eligibility its score $u=X_j/h$ is uniform from $r$ to 1. Thus $(r,u)$ has density 2 on $0<r<u<1$.

To reach its own zero before its deadline, the rival must satisfy
$$
 Q_j\le\sin^2(\arcsin\sqrt{u}-\arcsin\sqrt r).
$$
This is the [distance to a dark mode](fastface.md). The bound is symmetric in the two scores, so its conditional mean is the integral over the whole unit square. For independent uniform $U,V$ put $\theta(U)=\arcsin\sqrt U$. Then
$$
 G=\mathbb E\sin^2(\theta(U)-\theta(V))
   =\tfrac12(1-|\mathbb E e^{2i\theta(U)}|^2)
   =\tfrac12-\pi^2/32 .
$$
The real part averages to zero and the imaginary part is $\int_0^1 2\sqrt{u(1-u)}\,du=\pi/4$. Numerically $G=.191575$.

An ineligible rival can hold at most one. Hence $\mathbb E[Q_j\mid 1]\le 1-h(1-G)$. Since the winning component is empty, $Q_2+Q_3=1$. It follows that the second-port mean is at most $1-h(1-G)$ for A and at least $h(1-G)$ for B on the main rows given 1. Multiply by the probability .24 of label 1. The ideal joint gap on those rows is at least
$$
 D=.24[2h(1-G)-1]=.05103305\ldots
$$
For the balancing launches each joint mass lies between zero and .001. The worst adverse difference is .001. The dark-event contribution cancels since the two overall label-1 probabilities agree. The unconditional lower bound is therefore
$$
 \Pr_B(1,\text{yes})-\Pr_A(1,\text{yes})
 \ge(1-d)\eta[wD-(1-w).001]=.02364631\ldots
$$
for $\eta=.82$ and $d=.001$. This proof uses only upper bounds on a later rival. No formula for the prepared rotation, access to $R$ by the experimenter or distributional assumption about losing powers was needed.

## Calibration and rejection

Keep one row per trigger. Record first mark (including missing and multiple), probe yes or no, and diagnostic flags. All but a unique 1 and yes score zero. No coincidence selection using a distant clock. Use a fixed gate, isolate launches by more than the independently measured recovery time, and bound the combined probability of multiphoton input, extra marks, incomplete state transfer, unresolved first contact, incorrect clock or speed calibration and other arbitrary corruptions by .002 per lottery on the scheduled side. Efficiency and dark probabilities above must be conservative or their uncertainty propagated. On the quantum side bound the **difference** from state mismatch, drift, memory and leaked preparation information by .004. These are proposed error budgets requiring independent evidence. If the device is sent the control row, the fixed-instrument comparison fails.

Under these assumptions the scheduled lower difference becomes .01964631 and the conventional upper is .004. With 225,738 independent launches per lottery compare B minus A against .01182315617. The difference of paired bits spans two units. The one-sided Hoeffding bound is at most .001 on each side using the unrounded midpoint in [the bounds table](aftermark-bounds.csv). A result below the cut rules against the specified scheduled, readable model. A result above it first challenges preparation equality, isolation or readout calibration. It cannot establish a fundamental effect by itself.

[The simulation](aftermark-data.csv) records all four combinations of first-1 versus other and yes versus no, across 262,144 launches per lottery. The analytic integral agrees with tensor quadrature of the two angles and separate adaptive integration of the ordered scores within $10^{-7}$. Seed 8502. Bars show rates with approximate 1.96 sampling standard errors. The [winner-only planner](fastface.md) predicts .0567 for both lotteries because the other two powers are uniform on their line given 1. It does not schedule all later contacts. [Synthetic repetitions](aftermark-trials.csv) and [replay](README.md#replay).

**Decision.** Losing the clock and precise analog data does not rescue the physical output. Even the average response to a later calibrated probe suffices. What survives is a classical controller with known inputs or a private simulation of the label/time law. The latter supplies no physical reason for an irreversible single record or its action scale. The next question is whether a simpler local field interaction can write a mark without carrying the proposed residual information into any output.
