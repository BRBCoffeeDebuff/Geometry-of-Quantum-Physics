# 91A · Three averages for one payment

[Index](README.md) · [Prior work and test design](threeaverages-protocol.md) · [Program](threeaverages.py) · [Data](threeaverages-data.csv) · [Mesh](threeaverages-mesh.csv) · [Examples](threeaverages-examples.csv) · [Power](threeaverages-power.csv) · [Replay](README.md#replay)

**Can we check individual deposits with a meter that only measures total heat over many pulses?** Yes, conditionally. Measure the starting store on one set of launches. Admit a whole pulse on a second set. On a third, stop at a random point, record whether a mark has occurred and sum the heat. The three averages below bound how much the individual full-pulse payments can vary around one unit.

The receiver must commit the amount when it marks. If it can decide later, a device with a wide range of payments can pass the same comparison.

![Optimization over finite models and a delayed-payment example that defeats the bound](threeaverages.png)

## One arm and three numbers

Use [90Z's common prefixes](firstbill.md), with energy in units of a known reference pulse. Before a fresh stop, let the reserve be $0\le R\le1$, let $0\le T\le1$ be the amount of input when a mark first occurs, and let $0\le Y\le R+T$ be the payment irrevocably committed then. A never-marking trial has $T=1,Y=0$. The exact full exposure records misses as zero. The variables may be dependent and have atoms. No uniform threshold, spare sum, paired detector or linear mean curve is assumed.

Use independent preparations from the same law. Let $X$ be the random admitted energy uniform on $[0,1]$, $H$ the mark flag and $L$ the delivered energy at that stop. Their required relation is $H=1_{\{X\ge T\}}$, $L=YH$ almost surely under that continuous inspection. Estimate
$$
 A=\mathbb E(R^2+R),\qquad B=\mathbb E Y,\qquad
 G=\mathbb E[(2X-1)H-2L].
$$
Only the first measurement requires a nonlinear energy reading. The flag is weighted by the known stop. The heat in the last two groups can be totaled before dividing by the trial count.

Then
$$
 \boxed{\mathbb E[(Y-1)^2]\le J=1+A-B+G.}
$$
For a fixed triple, integrating the stop yields $T(1-T)-2(1-T)Y$. Substitute and subtract the target. The difference is exactly
$$
 J-\mathbb E[(Y-1)^2]=\mathbb E[(R+T-Y)(1+R+Y-T)]\ge0 .
$$
Both factors are nonnegative. Spending everything present at the crossing gives equality, with arbitrary threshold statistics. The second factor can also vanish at $R=Y=0,T=1$. Ignoring unused energy would miss the latter case. In the alternative identity using $1+\mathbb E R^2-\mathbb E T^2-2\mathbb E[(1-T)Y]$, a slack correction of $\mathbb E(R+T-Y)$ suffices. Its coefficient one cannot be reduced, as a never-marking empty receiver shows.

A small upper bound implies small **mean squared error** including bias. For example $J=.002$ permits at most .05 probability of a deviation of at least .2. One cannot claim a discrete histogram at finite accuracy. At exactly zero the deposit must be one and the store must exactly cover the missing fraction.

## Controls

* For $R=1-T,Y=1$, the bound vanishes for any distribution of $T$, including a point mass. [90Z's full-or-empty reserve](firstbill.md) gives $J=1/6$.
* Pay .95 at the same crossing. The bound is .10 while the actual mean squared error is only .0025. Failure of the sufficient condition is inconclusive.
* Wait until the gate closes at $x$ to pay $1\pm(x-T)$ on a mark, with one fair sign selected in advance. For uniform $T$ and $R=1-T$ all three averages are unchanged from the fixed law. The full squared error is $1/3$. The amount is no longer fixed at the first response. This model has not committed a running load as the pulse proceeds.
* A standard single photon of energy $E_0=\hbar\omega$ in uniformly weighted bins gives a mark and a whole deposit with probability $x$ under a shutter transmitting the prefix $x$. With no participating store, $A=0,B=1,G=-5/6$. The negative result rules out the proposed classical budget and first-response description. A quantum state with a fraction of its norm in the prefix need not have exactly that energy available there on every realization. This comparison would already be accessible from an early resolved deposit above the entire available classical energy. With an independent spare balance uniform on the unit interval, the photon comparison instead gives $J=0$. An engineered complementary store and cutoff can then fit these three data.

## Precision and replay

Take $n=200000$ independent attempts per group. For the last group $-3\le(2X-1)H-2L\le1$ because $L\le1+X$ on a response. The other two ranges have width two each. The upper limit for the measured linear combination is
$$
 U=\widehat J+.005+\sqrt{24\log(200)/(2n)}=\widehat J+.022830\ldots .
$$
This single one-sided Hoeffding bound has risk .005. Require an independent .005 adverse-error allowance including preparation drift, reserve calibration, shutter leakage, unresolved late heat, recovery, extra excitations and dark signals. Use largest possible score on missing launches. Check the identical prefixes physically. Fractional light passing a variable attenuator with fixed duration is insufficient. For $m$ midpoint stops a discretization allowance $3/m$ suffices under the same model. All complete cells integrate the linear function exactly and at most one cell straddles the mark.

Only certify mean squared error below .03 when $0\le U<.03$ and the premises are independently credible. A negative upper limit challenges the premises. The initial numerical classifier grouped negative limits with certificates and was corrected before reporting. Simulated standard error for the ideal fixed law is .00239. A normal forecast gives .9986 nominal certification probability. Sixty complete simulations all passed. The delayed control also passed all sixty, illustrating the essential limitation. No measurements were made.

Run **python3 -B LocalExchange/threeaverages.py** in the [pinned environment](README.md#replay), seed 91001. Piecewise integration checks the analytic inspection average. Linear programs on 20 calibration problems maximize error over alternative hidden triples. Bounds held to $10^{-8}$. [Mesh bias](threeaverages-mesh.csv), [direct simulations](threeaverages-examples.csv) and [power](threeaverages-power.csv) are recorded separately.

**Decision.** Three averages suffice under an immediate budget. The next test is whether a physically irreversible accumulating load can evade the inference.
