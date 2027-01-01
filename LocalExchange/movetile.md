# 72S · How to test a rectangle with small loops

[Index](README.md) · [Prior work and test design](movetile-protocol.md) · [Program](movetile.py) · [Data](movetile-data.csv) · [Tiles](movetile-tiles.csv) · [Order](movetile-order.csv) · [Sharpness](movetile-sharp.csv) · [Trials](movetile-trials.csv) · [Cost](movetile-cost.csv) · [Replay](README.md#replay)

**Move the starting point of the test.** Divide a large rectangle into sixteen little ones. On each launch pick one at random. Prepare the wave as specified below for that location, run the little loop, and compare its phase with the bypass. The fraction reaching the dark port puts an upper limit on the error of the whole rectangle. Every little loop gets a chance to find a boundary.

In the [circle example](smallloops.md) the first tile sends just .00287% to the dark port. Randomizing the location gives 1.83%. Treating the first tile as representative would predict a ceiling below 1% on a rectangle that actually sends **50%** there. With the right input ensemble the ceiling becomes 100%. That is an honest warning that the measurement is inconclusive about the large return, even though it easily distinguishes the specified circle from a line.

![Different offsets probe different amounts of light. The cross uses the first tile in place of the average. The blue dot uses the actual average and must be read against the blue curve.](movetile.png)

The geometric price is steep. Small phase errors can all turn the same way, so the worst probability grows as the **square of the number of tiles** at small error. If a reliable large loop is available it is much cheaper to test that directly.

## Exact order and observable

Let U and W be two repeatable unitaries including any hidden apparatus memory needed for coherent control. Take positive integers m,n, $K=mn$ and a unit complex bypass phase z. Define

$$
 Q=UWU^{-1}W^{-1},\quad R=U^m W^n U^{-m}W^{-n},
 \qquad V_{ij}=U^i W^j.
$$

Let $\rho$ be the preparation. For an operator A and bypass b the balanced difference-port probability is
$$
 p(A,b;\rho)=\tfrac14\operatorname{Tr}[(A-bI)^\dagger(A-bI)\rho].
$$
For classical normalized waves the same expression gives the relative intensity, averaged over the input ensemble. For a normalized vector $\Omega$ one can read this as $\|(A-bI)\Omega\|^2/4$. The reference fixes a phase between paths. Rephasing the output alone changes the answer.

Define $P=p(R,z^K;\rho)$, $p_0=p(Q,z;\rho)$ and
$$
 \bar\rho=\frac1K\sum_{i=0}^{m-1}\sum_{j=0}^{n-1} V_{ij}^\dagger\rho V_{ij},\qquad
 q=p(Q,z;\bar\rho).
$$
For each test apply $U^{-i}$ **first**, then $W^{-j}$, to both paths before comparing Q to z. Choose i,j independently and uniformly in the displayed ranges on each fresh trial. No estimate of the separate tile probabilities is needed. A single large pulse must be calibrated against its repetitions if it is to stand for a power.

## Sharp guarantee for an upper limit on q

For $0\le q\le1$,
$$
 P\le B_K(q):=\sin^2\!\left(\min\left\{\frac\pi2,K\arcsin\sqrt q\right\}\right)\le\min(1,K^2q).
$$

**Proof.** Write $[a,b]=aba^{-1}b^{-1}$ and $\operatorname{Ad}_a b=aba^{-1}$. The identities $[ab,c]=(\operatorname{Ad}_a[b,c])[a,c]$ and $[a,bc]=[a,b]\,(\operatorname{Ad}_b[a,c])$ give
$$
 R=\prod_{i=m-1,\ldots,0}\ \prod_{j=0,\ldots,n-1} V_{ij} Q V_{ij}^\dagger ,
$$
where the written order runs left to right. Factor out $z^K$. Call the remaining unitary factors $Z_1,\ldots,Z_K$.

Purify $\rho$ to $\Omega$ if necessary, extending all pulses by the identity. Join the vectors $\Omega,Z_1\Omega,Z_1Z_2\Omega,\ldots,\bar z^K R\Omega$ on the **real** unit sphere with inner product $\operatorname{Re}\langle x,y\rangle$. Each chord has the length of $(Z_l-I)\Omega$, because the preceding factors preserve length. Write the half angles as $a_l\in[0,\pi/2]$. Then $\sum_l\sin^2 a_l=Kq$ and the endpoint half angle $a=\arcsin\sqrt P\le\sum_l a_l$ by the triangle inequality. The real angle keeps the bypass phase visible even at opposite vectors.

Decrease the nonnegative half angles if needed until their sum is a. Averaging any two now cannot increase the sum of squared sines because
$$
 \sin^2 u+\sin^2 v-2\sin^2((u+v)/2)
 =\cos(u+v)(1-\cos(u-v))\ge0
$$
when $u+v\le\pi/2$. Repeatedly averaging the largest and smallest converges to equal entries, since the sum of squared deviations decreases by half their squared difference. Thus $q\ge\sin^2(a/K)$. Invert on the increasing branch. The weaker bound also follows directly by summing chord lengths and using Cauchy–Schwarz. The [equal arc argument](movetile-protocol.md) has prior uses in quantum algorithm bounds.

**Sharpness.** For a specified upper limit $q\le q_*$ choose a scalar commutator $Q=\lambda I$ and bypass $z=\lambda e^{i\theta/K}$ with $\theta=\min(\pi,2K\arcsin\sqrt{q_*})$. The small probability is at most $q_*$ and $P=B_K(q_*)$. Commuting pulses suffice for this example. The code also uses a cyclic shift and its phase clock in dimension seven. For four tiles and $\theta=1$ it gives $P=.22985$ whereas linear accumulation $Kq$ gives .06218. Independent counting trials do not make coherent pulse errors independent inside a loop.

## Can we stay at the first tile?

There are two different sufficient comparisons. Use natural logarithms.

1. **Bounded preparation cost.** If $\bar\rho\le C\rho$ in positive operator order, $q\le Cp_0$ by positivity. This requires domination only of the average input. In a spatial model there is an operational certificate. Suppose a heralded remote preparation commuting with the test effects succeeds with probability r and leaves the desired local ensemble on success. All failures still have nonnegative dark probability. With the remote outcome ignored the original local probability is unchanged, so $C=1/r$ works for local effects. Keep failures in the preparation ledger. An approximate preparation within trace distance d adds d to the upper bound on q.
2. **Finite average energy.** Suppose $\rho=e^{-\beta H}/Z$ with finite energy and entropy. If the average energy increase in preparing the offsets is at most E, and the relevant quantities are finite, then
$$
 d_{\rm bin}(q\Vert p_0)\le D(\bar\rho\Vert\rho)
 \le \tfrac1K\sum_{ij} D(V_{ij}^\dagger\rho V_{ij}\Vert\rho)
 \le\beta E .
$$
The first inequality is data processing for the binary effect, the second convexity. The last uses unitary invariance of entropy and the exact Gibbs logarithm. Here $d_{\rm bin}(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p))$ with the usual endpoint limits. Use the largest admissible q in the angle bound. A quick estimate for $0<p_0<1$ is $q\le(\beta E+\log2)/\log(1/p_0)$ by bounding binary entropy. The estimate is logarithmic and can become useless when K grows. No assumption equates an arbitrary laboratory energy with the logarithm of a vacuum density.

At fixed K both bounds approach zero with $p_0$ for fixed costs. For shrinking squares one needs a rate, for example $K^2 C p_0\to0$. A weak inequality failing to certify a rate does not disprove the rate. That requires a separate example.

## Numerical checks and decision

* On the circle the crossing mass at index i is the integral of the symmetric input density from $i/(2m)$ to $(i+1)/(2m)$, using reflection. The ramp affects only the phase of the input. Each conditional dark probability is that mass times $\sin^2(\pi/(2m))$ for the square grids. The exact average is $\sin^2(\pi/(2m))/(2m)$. The direct wave code uses shifts and ramps with no crossing formula. The largest final probability discrepancy is below $1.3\times10^{-8}$ at 4,096 points. Spatial refinement and trial counts are separate in the tables.
* The random matrix checks include mixed Gibbs states, rectangular grids three by five and five by two, and independently exponentiated drives. All 24 ordered products agree to $10^{-10}$. Reversing the transport gives matrix error above 3 in one case. The direct mean work, operator ratio and binary divergence checks pass. These finite matrices test the product algebra, with no assumption of a nonzero scalar commutator at every scale.
* Seed 72019 gave 890 dark records in 50,000 trials on the primary circle grid, standard error .000600 in fraction. The line gave zero. The 500-launch exercise has inadequate false rejection control. With the registered absolute bias .0001 on each probability, at least 20 dark records in the larger run reject the specified line model. Worst binomial risks for the two specified cases are below $3.45\times10^{-7}$ and $10^{-359}$ respectively. These are conditional sampling risks. Check systematic errors, drift, missed triggers, pulse order and offset sampling separately. No other grid is used to select the decision.
* With zero dark records among N independent launches, the upper .999 confidence limit for ideal q is $1-.001^{1/N}+.0001$ capped at one. For N equal to 50,000 the inferred large-loop ceiling is .05975 or less. For a target below .10 it takes 22,695 zero-event trials with 16 tiles, versus 66 direct large-loop trials with the same bias. For 64 tiles that bias alone precludes certification. These are conditional costs given zero records, separate from the two-model decision.

**Decision.** Keep the translated test for a loop whose direct implementation is suspect or inaccessible. Use the large measurement itself when available. The two-path instrument is fully explained by ordinary wave propagation and by the corresponding quantum unitary calculation. It gives no evidence of extra spacetime directions or discrete action transfer.
