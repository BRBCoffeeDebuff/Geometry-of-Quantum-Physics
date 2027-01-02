# 69J · An exchange that catches shared fluctuations

[Index](README.md) · [Prior work and test design](octaveswap-protocol.md) · [Program](octaveswap.py) · [Data](octaveswap-data.csv) · [Checks](octaveswap-checks.csv) · [Grid](octaveswap-grid.csv) · [Trials](octaveswap-trials.csv) · [Replay](README.md#replay)

**Two low notes can always agree with each other yet change together from run to run.** The [octave sign test](octavesign.md) alone misses that case. Bring in a second independently prepared pair and exchange just one member between pairs. If the two low notes always take the same randomly chosen one of two equally probable energies, the exchange gives a minus sign one quarter of the time. A fixed pure payment gives zero.

The combination forces a sharp individual payment in the ideal limit, even if the two notes in a pair were entangled. It needs independent **repetitions** and the octave calibration. It also needs a swap of the actual systems carrying the energy. Swapping only their visible labels can miss the effect completely.

![Failure rates of four controls and the combined variance certificate](octaveswap.png)

## Assumptions and observable quantities

Keep the balanced sign test and the independent evidence that the reader respects a total conserved quantity, as in [69I](octavesign.md). On the low branch take two identical system spaces, arbitrary joint state and local nonnegative energy readings $E_1,E_2$ of the same observable. We no longer require independent energies or identical marginals. Select the order with a fair coin and forget it. This preserves all sum statistics. Call the resulting pair state $\rho$. Assume the separate exchange experiment receives two independent copies of the same low state with independent choices of order. In particular both settings must sample the same preparations. The two settings generally need separate trials.

Let $X=e^{-tE_1},Y=e^{-tE_2}$ for fixed $t>0$ in inverse joules. Treat X and Y as commuting observables or their joint readings. They have common mean m and variance v after randomization. Assume
$$
 |\mathbb E_P e^{-tE}-\mathbb E X^2|\le\eta
$$
for high-branch energy law P. This is the [one-score scale check](../Fields/energy.md) on the pooled marginal. Write f for the probability of a wrong or missing phase sign, g for the probability of a minus on exchanging the second members of the two pairs, with loss handled conservatively. Set $h=2\sqrt f$ and $r=\sqrt{2g}$. Then
$$
 \boxed{\sqrt v\ \le\ r+2h+\sqrt{\eta+4hr+5h^2}.}
$$
At $f=g=\eta=0$ the score is constant and hence so is the energy. Both members share that amount. The high branch has exactly twice the amount because the sector distributions agree. The value is undetermined, possibly zero.

## Proof in two distances

1. Put $z=\mathbb E[(X-Y)^2]/2=\mathbb E X^2-\mathbb E XY$. The low sum law Q has exponential score XY. The sign test bounds $\|\sqrt{dP}-\sqrt{dQ}\|_2\le h$. Now $\|XY-m^2\|_2\le2\sqrt v$ by writing $Y(X-m)+m(Y-m)$. Expand the difference of the two score expectations as in [69I](octavesign.md) after subtracting $m^2$. The linear term costs at most $4h\sqrt v$, the quadratic term at most $h^2$. Thus
$$
 z\le\eta+4h\sqrt v+h^2 .
$$
No correlation assumption was used.
2. Purify two independent copies into a vector $\Phi$ and let S exchange the designated members. Then $\|(S-I)\Phi\|^2=4g$ for an ideal measured swap, or at most this if all missing reports count against the test. Let $T=X-Y$ on the first pair. Since $\|T\|\le1$ and **after** exchanging, the two compared readings are independent,
$$
 \sqrt{2v}=\|TS\Phi\|
 \le\|T\Phi\|+\|T(S-I)\Phi\|\le\sqrt{2z}+2\sqrt g .
$$
This is the only use of independence in the argument. If $\sqrt v>r$ square $\sqrt v-r\le\sqrt z$ and insert the first bound. Solve the quadratic. For $\sqrt v\le r$ the result already holds.

This proof compares what the readings would be before and after an exchange. No joint measurement of the sign and the two energies is assumed. [Twin observables and the exchange estimator](octaveswap-protocol.md) are prior work.

## Failures and independent checks

For a pair in $(|00\rangle+|11\rangle)/\sqrt2$ the energy labels agree exactly. The reduced state is maximally mixed, so the exchange mean is its purity $1/2$ and $g=.25$. The incoherent equal mixture gives the same two energy and purity statistics. In either case an aligned high branch with the matching energies and the necessary coherence in the sign preparation can attain perfect sign recovery. For the mixture one may randomize the common level and prepare the corresponding sign superposition on each trial. An independent product of two pure plus states gives $g=0$ but sign failure at least .14645 because the low sum sometimes takes the intermediate value.

If a single fair draw sets all four levels, a swap always passes and the sign test can still be perfect. The pooled local score then has variance .18691 at $tE_{\rm gap}=2$. This invalidates the independent-repetition step. A pure state with an unobserved energy label can also be incorrectly certified by exchanging the wrong physical subsystem. Conversely unrelated encoding differences or emission times can cause a minus with no price fluctuation. A failed certificate cannot establish fluctuating action.

The [program](octaveswap.py) constructs the actual exchange permutation on two copies and compares its action with the scalar inequalities. It tests 280 complex states through local dimension five with 32 explicit two-copy calculations. The coherent twin family reaches its analytic maximum scatter on each grid. The computed sign failure is the optimal sector limit from the energy laws, favorable to the instrument. It does not assume every mixed source can attain that limit. Tolerance $10^{-9}$ and seed 69010.

## Precision required

Suppose the scale calibration has error at most .0002. At most three failures on each of 350,000 sign trials and 20,000 independently prepared two-pair exchange trials certify $f\le.00005$ and $g\le.001$ for the underlying fixed preparation, with total false certification below .000041. Then $v\le .017977$. The binomial calculation allows absolute biases .000001 and .00002 respectively. At perfect underlying performance the probability of missing certification is at most .00125 by the union bound. These two settings form one certificate. The [trials](octaveswap-trials.csv) use 100,000 simulated batches per case with means within five standard errors.

Calibrate the exchange with identical and orthogonal reference inputs on every energy-carrying mode, and the octave comparison by separately measuring the mean bounded scores. The quoted errors assume the calibration bounds hold. Budget any risk of calibration failure separately. The required efficiencies and stability are stringent. No feasibility claim for current photodetectors is intended. The result gives no raw variance control, absolute unit, or account of why a detector registers a particular trial.
