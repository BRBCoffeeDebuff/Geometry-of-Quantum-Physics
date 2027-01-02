# 81X · One angle is enough to price a reserve

[Index](README.md) · [Prior work and test design](oneanglebank-protocol.md) · [Program](oneanglebank.py) · [Data](oneanglebank-data.csv) · [Transport](oneanglebank-lp.csv) · [Power](oneanglebank-power.csv) · [Trials](oneanglebank-trials.csv) · [Replay](README.md#replay)

A balanced splitter receives two units. The left pad receives zero, one or two with probabilities 1/4, 1/2 and 1/4. Imagine a meter that always pays zero or two with equal chances, independently on successive launches. Both averages are one. Could a little rechargeable store smooth out the difference indefinitely?

**No.** Long runs of high payments are too frequent. The same is true of long runs of low payments, which take up storage space. With a chosen fixed starting charge the least capacity per site grows by about **0.46017 units per launch** in the long run. The result only needs a single splitter angle. The meter may know it.

![Two curves giving required starting charge and empty space, and exact rankings approaching the limiting widths](oneanglebank.png)

There is a way to approach this cost without anticipating an incoming pulse. Work in batches. A batch that has just arrived ranks somewhere from unusually light to unusually heavy. Use its rank to choose an equally unusual payment total for the *next* batch. Randomize the order of those payments. Charge the first batch separately against the same store. The price of the delay becomes small per pulse.

## Fixed-setting theorem

Use additive units of action at a common angular frequency, or energy throughout. Let the left incoming amounts be iid with bounded law $X$ in $[0,n]$, the required left payments iid with law $Y$ in the same range. Here iid means independent and identically distributed within each stream. Dependence between streams is allowed. Right quantities are the respective complements to $n$. Each site has local conservation, a sharp starting charge chosen in advance and one store of range $[0,W]$ that includes all unreported energy. No other exchange, feedback into the source or resets during the $L$ launches. Require exact output laws, including arbitrarily rare words.

Allow coordinated randomness independent of the incoming pulses and unlimited energetically degenerate records. The upper bound uses readable input amounts, arbitrary required levels and no erasure during the horizon. It is a classical construction. For discrete optical inputs, local number dephasing and controlled translations into available levels suffice, keeping orthogonal input and program tags. At finite support and finite horizon this takes only finitely many reachable levels and branches. No assertion that a given passive splitter includes this apparatus.

Write $W_L$ for the infimum common width on each side with causal operation. Define

$$
 r_Z(t)=\frac{\log E\exp(tZ)}{t},\qquad
 d_+=\max_t(r_Y(t)-r_X(t))_+,\qquad
 d_-=\max_t(r_X(t)-r_Y(t))_+.
$$

The tilt has inverse units. Extend at zero by the mean, and at the two infinities by the essential minimum and maximum. These extensions are continuous for bounded laws, by squeezing the exponential moment between the support bound and the contribution within any positive distance of that bound. Then

$$
 W_L\ge L(d_++d_-),\qquad \lim_{L\to\infty}W_L/L=d_++d_-.
$$

Thus any fixed finite capacity sufficient for arbitrarily long records forces equality **in law**. Indeed every exponential moment then agrees, which determines a bounded law. Conversely a direct pass-through suffices. If initial charges can depend on a hidden program the lower bound $L\max(d_+,d_-)$ still follows by using range alone. The sharp-fill proof does not settle the optimal variable-fill rate.

### Necessity, including a quantum inventory

For initial charge $A$ and total sums $S_X,S_Y$,

$$
 S_X+A-W\ \le_{\rm st}\ S_Y\ \le_{\rm st}\ S_X+A.
$$

Classically this holds pathwise. Quantum mechanically resolve the final retained payment and the remaining inventory, which commute and sum to the conserved local total. In each total sector the allowed payment lies in the indicated interval. The incoming total distribution is that of $S_X+A$ by sharp initial charge. The spectral inclusions give the tail inequalities without assigning joint values to incompatible initial and final measurements. This requires a locally closed system including the register. Coherent driving with an omitted work source would invalidate the comparison.

The functional $r$ preserves stochastic order also at negative tilt, since both exponential monotonicity and the sign of division reverse. It adds on independent sums and shifts by constants. Thus $A\ge Ld_+$ and $W-A\ge Ld_-$. For variable initial charge use $[0,W]$ twice to sandwich by $S_X\pm W$. Memory inside the device causes no difficulty as long as the asserted output law holds.

### Sufficiency, including every intermediate time

Choose $\epsilon>0$. For all sufficiently large fixed batch sizes $B$, the cited [Aubrun–Nechita Proposition 2.5](https://arxiv.org/pdf/0707.0211#page=4) applied in both directions gives

$$
 S_X^{(B)}-B(d_-+\epsilon)\le_{\rm st} S_Y^{(B)}
 \le_{\rm st} S_X^{(B)}+B(d_++\epsilon).
$$

Indeed a shift per symbol by the indicated amount makes all tilt, mean and endpoint inequalities strict. A single common quantile couples both bounds simultaneously. For an observed input total $x$, take a uniform rank between $F_X(x^-)$ and $F_X(x)$ for the batch CDF, using its value for a zero-width interval. This gives a uniform rank unconditionally. Map to the target quantile, then draw a target word conditional on that sum under the iid law. Conditional distributions exist on these ordinary real spaces.

Pay an independent first word. Each later word is generated by the previous input batch and fresh randomness. Hence all output words have the product law and are mutually independent, even though they can reveal earlier inputs. Each site can recover the same input word from its local complementary record and shared conventions. The right pays the complement. No signal between sites is required for this particular redundant input.

At any prefix pair every completed output batch except the first with its preceding input batch. At most two batches of inputs and at most two of outputs remain unpaired, including partial ones. Their *difference* lies within $\pm2nB$. Therefore cumulative paid minus received is between $-L(d_-+\epsilon)-2nB$ and $L(d_++\epsilon)+2nB$. Choose initial left fill equal to the positive bound and free space equal to the magnitude of the negative one. Reverse these on the right. Stop at any prefix of the final word. First let $L$ grow with $B$ fixed, then decrease $\epsilon$. This proves the limit without claiming that a finite batch transport by itself was causal.

## Arithmetic, controls and limits

For $X\sim\operatorname{Bin}(2,1/2)$ and $Y/2\sim\operatorname{Bernoulli}(1/2)$ the difference is the odd function $f(t)/t$ with $f=\log\cosh t-2\log\cosh(t/2)$. For positive $t$, $tf'-f$ first rises then falls to $-\log 2$. Its derivative is $t[\operatorname{sech}^2t-\operatorname{sech}^2(t/2)/2]$, changing sign once since $\cosh(t)/\cosh(t/2)$ increases from one to infinity. The unique positive maximizer is near 1.80304. Each side of the range costs 0.2300832 per launch. Compare **two** units per launch with the same sharp-fill condition over the entire [81W sweep](paythesample.md).

The [rank calculation](oneanglebank-data.csv) uses all integer probability masses including the extremes. For 1,024 launches the best coupling of totals uses 237 units each way, width 0.462890625 per launch. This is a lower bound on the finite running store. The held-out five-unit, two-draw case at 30% gives 147 and 56 at 128 launches, against an estimated limiting width of 1.55954 per launch. The latter optimization is numerical. A [separate linear program](oneanglebank-lp.csv) agrees on every tested small batch. The [causal simulation](oneanglebank-trials.csv) at seed 81024 has mean 1.00028, variance 1.00000 and lag covariance −0.00168 over 262,144 pulses in batches of eight. These are checks, with the exact independence established in the construction.

Two broken inferences matter. In a stationary stream take an independent initial $X_0$ as fill and retain each new $X_i$ to pay $X_{i-1}$. All payment statistics match yet a particular launch often differs. Or store half the previous arrival and pay $(X_i+X_{i-1})/2$. A width of one suffices forever, with marginal variance 1/4 and lag covariance 1/8. This violates independence. Both controls allow a randomized starting charge. Starting empty and paying half of the first input instead gives the same averaging control from launch two. Conservation alone does not give the single-launch law.

## A measurement with one setting

Prepare independent two-excitation pulses into one input, vacuum at the other, calibrate fraction 1/2 by separate optical measurements. Bound all local reserves to width two, initially one. Record cumulative locally retained action after 32 pulses in units of the incident excitation, with independent calorimetric checks of energy and frequency. Keep incomplete and missed records. Paying at least 44 needs at least 43 incoming. Its probability is at most 0.00407345 by the ordinary optical input law. The independent two-or-zero target predicts 0.02505123. A classical apparatus receiving the same random amounts has the same bound. A mere relabeling of a photodiode signal has none.

The [ideal test](oneanglebank-power.csv) rejects the joint supply, conservation and capacity assumptions at 57 or more such events in 10,000 independent reset blocks. Size 0.00909, power above 0.999 under the target. The cap can rise only to about 0.00409490 at this cutoff. Recompute the threshold from the worst independently supported input tail, charge and readout error, allocating confidence to calibration as needed. Unresolved records count against rejection. This is sensitive to hidden work, incorrect input purity and shifts of the energy threshold. A low rate challenges the iid target only with a separate lower-tail test and adequate sensitivity. This single diagnostic is not a general test of independence.

Run `python3 LocalExchange/oneanglebank.py` in the [replay environment](README.md#replay). Exact laws for *all* words and approximate agreement in typical runs are different requirements. Rare events drive the width. The remaining problem is to test the fate of each launch without assuming independent payments.
