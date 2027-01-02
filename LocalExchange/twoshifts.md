# 89J · Two shifts and a ruler

[Index](README.md) · [Prior work and test design](twoshifts-protocol.md) · [Program](twoshifts.py) · [Data](twoshifts-data.csv) · [Menus](twoshifts-menus.csv) · [LP](twoshifts-lp.csv) · [Example curves](twoshifts-curve.csv) · [Controls](twoshifts-trials.csv) · [Replay](README.md#replay)

Imagine a converter with only two settings. One raises a tone by just over three fifths of a frequency band, the other by the rest. Measure the energy each change costs. To stay inside the band, sometimes use the smaller change backwards. The successive tones fill in a ruler. If higher tones never have lower energy, they bracket the energy of any tone in between.

**The spacing matters.** With quarter and three-quarter steps one can conceal a staircase even with perfect meters. With the two steps in the first row below, 62 comparisons constrain every tone to within 4.43% of the end-to-end energy change. Each exchange must agree to 0.1% of that same span. This remaining ambiguity is real. A staircase realizes it arbitrarily closely.

![Two allowed staircase responses and their worst errors as the balance tolerance changes](twoshifts.png)

| First shift as fraction of band | Error in its quoted cost relative to a linear ruler | Sufficient comparisons | Sharp worst error |
|---|---:|---:|---:|
| 0.6180339887499 | 0 | 62 | 4.42862% |
| 0.25 | 0 | 4 | 25.2% |
| 0.2501 | 0 | 450 | 22.93% |
| 0.4142135623731 | +0.0004 | 40 | 4.14373% |

These are deterministic bounds on possible responses, derived and checked numerically. The reserve of energy associated with one preparation, the zero of energy and the numerical value of the scale still need independent physics. The comparison asks a narrower question than quantization.

## What the apparatus has to do

Prepare one repeatable family of excitations on $[\omega_0,\omega_0+L]$ with stable labels, $L=a+b$, $a,b>0$ angular frequencies. Allow two conversions which separately balance additive time-translation frequencies and independently measured energies. Include the pumps, remaining modes, drive, work, recoil and loss in the balance. If an unobserved source can supply a different amount at each placement, the argument fails. Establish the same energy function $E$ for a given preparation in every use and suppose it is nondecreasing. The two changes cost $U,V$ in energy units.

The conventional fixed one-quantum prediction is $E=E_0+\hbar(\omega-\omega_0)$. A classical harmonic mode prepared at fixed action $J$ gives the same slope test with $J$ in place of $\hbar$. Preparing waves of different action breaks the premise of that comparator. A coherent superposition carrying several frequencies needs a separate assignment of what the instrument actually resolves. The calculation below **allows an unknown energy function**. It adds independent balance tests, an order condition and access to particular conversions. This is more machinery than either linear prediction. Its use is to ask which features of a linear law one can test without assuming it.

## From two intervals to one circle

Put $P=E(\omega_0+L)-E(\omega_0)>0$, $x=(\omega-\omega_0)/L$, $\alpha=a/L$,
$H(x)=(E(\omega_0+Lx)-E(\omega_0))/P$, $u=U/P$, $v=V/P$.
An exact pair of exchanges taking the bottom to the top gives $u+v=1$. For the tolerance calculation use measured prices with this sum. If necessary replace $v$ by $1-u$ and increase the error allowance by $|u+v-1|$. Propagate calibration uncertainty separately. Assume for each valid start $x$ that

$$
|H(x+\alpha)-H(x)-u|\le\epsilon,\qquad
|H(x+1-\alpha)-H(x)-v|\le\epsilon
$$

on the respective domains. Set $\delta=u-\alpha$ and extend $g(x)=H(x)-x$ periodically since $g(0)=g(1)=0$. Then the two inequalities are exactly

$$
|g(x+\alpha)-g(x)-\delta|\le\epsilon .
$$

A step wrapping around the circle uses the complementary exchange read in reverse. The two descriptions agree at the seam. No physical identification of the highest and lowest tones occurs. Order on the band is equivalent to $g(x+h)\ge g(x)-h$ for every $h\ge0$ on the lift to the line. Iteration and boundedness force $|\delta|\le\epsilon$ for the all-placements test.

For zero error the two energy changes must have the same ratio to their respective angular frequencies, $U/a=V/b=P/L$, with units of action. Irrational $\alpha$ gives $g=0$ by the dense multiples of the rotation and the order bound on either side. No continuity is needed. For reduced rational $\alpha=p/q$ the multiples form a grid and $H(x)=\lfloor qx\rfloor/q$ meets every exchange. Its worst shortfall has supremum $1/q$. This distinction is an ideal limit. The decimals in the table are rational.

## A sharp error bound

For $|\delta|\le\epsilon$ use fractional part $\{\,\cdot\,\}\in[0,1)$ and define

$$
D(t)=\inf_{n\in\mathbb Z}
\left(|n|\epsilon-n\delta+\{t-n\alpha\}\right),\qquad
B=\sup_{0\le t<1}D(t).
$$

Make $n$ signed steps and walk the remaining fraction forwards. Each step can lower $g$ by at most its error minus its signed bias. The last walk uses order. Thus $g(x+t)\ge g(x)-D(t)$, in particular

$$
-D(t)\le g(t)\le D(-t).
$$

The bound $B$ applies to the absolute error in **any energy difference** from the predicted chord, in units of $P$. It is best possible. Combining any two walks proves subadditivity of $D$ on the circle. Also $D(0)=0$, $0\le D(h)\le h$ for $h\ge0$, and $D(\pm\alpha)\le\epsilon\mp\delta$. Therefore $g_*=-D$ obeys both order and the two-sided shift bound, by subadditivity applied in each direction. This proves attainability in the sense of a supremum, including jumps. For rational exact steps the same formula gives $B=1/q$. If one direction is free and the rotation irrational, its positive multiples already make $D=0$.

For $\epsilon>|\delta|$ only finitely many terms matter and $H_*=x-D(x)$ is a right-continuous staircase. Even continuous strictly increasing curves approach the bound. Average small forward translates of $g_*$, subtract their value at zero and mix in an arbitrarily small fraction of the identity energy curve. These operations preserve the constraints, converge pointwise to the staircase and allow the error to approach its supremum.

## How many exchanges suffice?

Keep only $|n|\le K$ in $D$, calling the results $D_K,B_K$. Measure the $2K$ links joining consecutive $\{n\alpha\}$ from $-K$ to $K$, reusing identical links. Read a wrap as a physical increment of $1-\alpha$ from the lower tone. From the anchor at zero, each node has both a lower and an upper bound. Walking forward from node $n$ bounds $g(t)$ below by $-D_K(t)$ after optimization. Walking from $t$ to node $-n$ and using its upper bound gives $g(t)\le D_K(-t)$. Only those measured links and order were used. This bounds errors relative to the anchored line. Arbitrary differences with the finite test alone may need **twice** this bound.

Once $(K+1)(\epsilon-|\delta|)\ge B_K$, all omitted terms cost at least $B_K$ and $D_K=D$. A shorter prefix reaching that same supremum also suffices for the uniform error. The first row reaches the cutoff by $K=64$, with the same worst value already at $K=31$. The full staircase provides the matching lower example. No claim of a minimum over arbitrary experimental designs is needed.

At zero bias the square-root scale is intrinsic for well-spaced steps. Cover the circle by forward arcs from $\{n\alpha\}$ of lengths $(B-|n|\epsilon)_+$. For positive tolerance the finite minimum gives

$$
1\le \sum_n(B-|n|\epsilon)_+\le B+B^2/\epsilon .
$$

For the exact golden conjugate and a convergent $p/q$, the first $q$ nodes are each within $1/q$ of their rational grid partners since $|\alpha-p/q|\le1/q^2$. Their largest gap is at most $3/q$. Thus $B\le q\epsilon+3/q$. Consecutive Fibonacci denominators grow by at most a factor two, so taking $q$ near $1/\sqrt\epsilon$ proves the matching order as $\epsilon$ tends to zero. A fixed rounded frequency eventually reaches a rational floor.

## Checks and a possible rejection

Run **python3 -B LocalExchange/twoshifts.py** in the [pinned environment](README.md#replay). No random seed is used. The script uses integer positions and prices in units of $10^{-13}$, evaluates the staircase at every change of either operand including one-sided values and 10,001 mesh points before restriction, and records 20 combinations of prices and tolerances. A separate linear program over all ordered ordinates at the cutoff settings and each held-out target agrees on the minimum to within $3\times10^{-16}$ across twelve targets, against a $10^{-7}$ threshold. Mesh points carry no sampling interpretation.

* **Broken order.** For the ideal golden choice, $H=x+0.2\sin(2\pi kx)$ has exchange error at most $0.4|\sin(\pi k\alpha)|$ for either shift. At $k=987,1597,2584$ this is below 0.000570 despite the 20% deviation. An energy offset can keep all physical energies positive.
* **Calibration.** With an actual repeatable $\alpha'$ within $\eta$ of nominal, each node moves by at most $K\eta$ on the circle. Cover $t-K\eta$ in the nominal menu, then walk at most an extra $2K\eta$ to reach $t$ from the moved node. Hence $B'_K\le B_K+2K\eta+K|\delta'-\delta|$. For $\eta=10^{-6}$ at unchanged bias, the first bound becomes 0.044349 rounded up. Fixed prices require up to another 0.000031. These are linked exchanges with the same physical endpoint used again. Unmatched settings and trial-dependent drift need independent controls. Order alone cannot bound the energy change across a tiny unmeasured frequency mismatch.
* **Instrument.** Measure frequency by beating against a clock and energy by a separately calibrated work or heat balance, in radians per second and joules. Include all launches and monitor other ports. Preselect the first row, a held-out tone at 0.2360679 of the band and one calibration interval for each comparison. Require the whole exchange intervals to fit the allowed errors. If the absolute held-out deviation has lower limit above the corrected bound, reject the joint assumptions. For example $0.047\pm0.001$ would suffice with the stated frequency precision. If the intervals fail the entrance condition, report an unverified exchange premise. A precisely nonzero deviation separately tests the fixed-action prediction.
* **Precision cost.** As an illustration with fixed externally bounded calibration errors, allocate 0.0005 to systematic uncertainty including normalization and 0.0005 to noise per comparison. For independent readings of range length one, Hoeffding plus a union bound over 63 comparisons requires 15,664,029 repeats each at 95% simultaneous coverage. The interval must still fit the tolerance. Use measured noise, repeated anchors and drift checks for an actual design. This tests conditional means if the meters average random outcomes. It cannot establish per-launch conservation.

## What changed in the geometry?

The circle is a way of organizing compatible adjustments of **measured frequencies**. It supplies neither a shorter spacetime route nor a reason for energy to be discrete. [Earlier ordering](../OutcomeGeometry/order.md), [single recoil](../Retention/recoil-proof.md), [two balances](twoledgers.md) and [the two-period limit](threecalibrations.md) isolate neighboring assumptions. Here an affine energy difference can follow from two repeatable physical changes and order. Absolute proportionality still needs an origin such as an independently justified vacuum anchor. The slope remains free. A time-history calculation that starts by weighting each phase by this slope has already supplied that calibration.
