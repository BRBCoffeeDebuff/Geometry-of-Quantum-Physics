# 65W · When a continuously running memory costs more

[Index](README.md) · [Prior work and test design](continuousbit-protocol.md) · [Program](continuousbit.py) · [Data](continuousbit-data.csv) · [Independent optimization](continuousbit-grid.csv) · [Generators](continuousbit-check.csv) · [Trials](continuousbit-trials.csv) · [Replay](README.md#replay)

Suppose a bit can relax at any moment, even between clock ticks. Can an unlimited collection of hidden parts make the cheap example in [65V](restingbit.md) as accurate as we like?

**No.** The same four readings force the minimum hidden free energy up from .35688 to a limiting value of **.42284** in units of $k_BT$. A mechanism with four connected states can get as close to that limit as we want. Every finite rate still leaves a little extra cost.

The reason is simple. If many kinds of zero almost always turn into ones, where do those ones go in a resting detector? In continuous reversible relaxation they need enough equilibrium probability to accommodate them. The available probability totals one. This turns into a bound involving the reciprocal of each chance to stay.

![Connected four-state memories approach a higher limit. The right panel shows convergence on a logarithmic vertical scale.](continuousbit.png)

This is a result about a particular classical model of the apparatus. It uses observations made on resting and freshly written detectors. The light's path does not determine its storage mechanism.

## How much probability does a group of hidden states need?

Keep the [65V notation](restingbit.md). The zero group is $A$ of equilibrium mass $q$. Its conditional distribution is $p$, and $H_i$ is the probability of displaying one after delay $\tau$ starting at $i\in A$. The specified data are
$$
 q=\tfrac12,\qquad E_pH=\mu=\tfrac14,\qquad E_p H^2=b=\tfrac5{32},
 \qquad E_w H=m=\tfrac9{16}.
$$
Here $w$ is the hidden law just after writing zero. Only these four summaries enter the calculation. We do not assume agreement of the entire raw records, in particular those for triples with a central one.

**Criterion.** A finitely supported change law under $p$ can be realized by some finite continuous-time reversible rate model at a single positive delay, with $0<q<1$ and $\mu>0$, exactly when
$$
 q E_p\frac{1}{1-H}<1. \tag{1}
$$
An identically zero law is realized by a frozen detector. The criterion allows disconnected models and arbitrary finite rates. It does not test whether a particular full transition matrix has a rate generator.

**Necessity.** Let $K=e^{\tau Q/2}$ be the half-step matrix and $z=K1_A$. By reversibility and the Jensen inequality for reciprocals,
$$
 \sum_{i\in A}\frac{\pi_i}{(Kz)_i}
 \le \sum_{i\in A,j:z_j>0}\pi_i K_{ij}/z_j
 =\sum_{j:z_j>0}\pi_j\le1 .
$$
Here $(Kz)_i=1-H_i$. Every communicating component has strictly positive half-step entries within it. In a component containing both displays the inequality is strict. Otherwise $z$ would be constant there and invertibility of $K$ would make $1_A$ constant too. Nonzero flow ensures such a component. The weak bound also follows from [Leinster and Meckes, Proposition 10.3](continuousbit-protocol.md), applying their order-zero diversity bound to $Z_{ij}=(K^2)_{ij}/\pi_j$ with weighting $\pi$ and test distribution $\pi(\cdot\mid A)$.

**Sufficiency.** For each distinct hazard $h_i$ of positive conditional mass $p_i$ give a zero its own partner displaying one. Let their probability to relax to the pair's thermal law during the delay be $e\in(\max h_i,1)$. The equilibrium fraction displaying one within the pair must then be $\rho_i=h_i/e$. The required pair mass is $qp_i/(1-\rho_i)$. For $e$ sufficiently close to one these masses sum to less than one by (1). Use any remainder for an isolated one. Set the two rates to $\rho_i[-\log(1-e)]/\tau$ and $(1-\rho_i)[-\log(1-e)]/\tau$. A zero hazard just needs an isolated zero. This realizes the entire conditional law by exponential relaxation. The freedom to allocate thermal weights assumes adjustable energies or degeneracies.

## The geometric reduction to two numbers

Build a probability law $\nu$ by weighting $p$ at each $x=H$ by $q/(1-x)$ and putting the remaining mass at 1. Its first three moments are forced,
$$
 E_\nu x=1-q,\quad E_\nu x^2=1-q(1+\mu),\quad
 E_\nu x^3=1-q(1+\mu+b).
$$
Indeed $(1-x)d\nu=q\,dp$ on the hazard values. For the given readings the quadratic $x^2-(7/8)x+1/16$ is orthogonal to $1,x$ under this law. Its roots are
$$
 u,v=(7\mp\sqrt{33})/16.
$$
Replacing $\nu$ by masses on $u,v$ with the same total and mean therefore preserves expectations of all cubics. Divide any cubic by the quadratic to see this. Multiplying the new law by $(1-x)/q$ gives probabilities $1-r,r$ on $u,v$ where $r=(\mu-u)/(v-u)$. Define $s=(m-u)/(v-u)$.

For $\lambda=\log[s(1-r)/(r(1-s))]/(v-u)=2.62578254$ consider $f(x)=(1-x)e^{\lambda x}$. Its fourth derivative is
$$
 \lambda^3 e^{\lambda x}[\lambda(1-x)-4]<0.
$$
The unique cubic $G$ matching the function and its derivative at both roots therefore lies above $f$. The Hermite interpolation remainder is the fourth derivative at an intermediate point times $(x-u)^2(x-v)^2/24$. Consequently
$$
 E_p e^{\lambda H}=E_\nu f/q\le E_\nu G/q
 =(1-r)e^{\lambda u}+re^{\lambda v}=M .
$$
The entropy comparison from 65V gives
$$
 D(w\|p)\ge \lambda m-\log M=d(s\|r)=.42284381724\ldots \tag{2}
$$
with strict inequality for a finite realization because $\nu$ has positive mass at 1. This uses [standard quadrature and response bounds](continuousbit-protocol.md). The sign check limits the argument. No extension to arbitrary tilts is assumed.

## Four connected states approach the bound

Let $h=v-\delta$ for small $\delta>0$ and put
$$
 l=\mu-\frac{b-\mu^2}{h-\mu},\qquad
 p_h=\frac{\mu-l}{h-l},\qquad w_h=\frac{m-l}{h-l}.
$$
Use low and high hazards $l,h$ with these high probabilities. The three change moments hold exactly. At $h=v$ the left side of (1) is one. For $h<v$ nearby it is smaller. In fact it equals
$$
 q\,\frac{1-l-h+\mu}{(1-l)(1-h)} .
$$
It increases with $h$ along this family. For example write it as $q/(1-\mu)$ times $1+(b-\mu^2)/[(1-l)(1-h)]$ and note that $l$ increases with $h$. The initial attempt taking $h>v$ had no physical solution. It needed more equilibrium mass than exists.

Choose $e$ so the two pairs together use exactly unit mass. The sum of required masses decreases continuously from infinity to a value below one as $e$ goes from $h$ to 1. To make the model connected, allow an independent reset to its own global equilibrium distribution with small probability $\eta$ in one delay. Before constructing the pairs use adjusted hazards $(x-\eta(1-q))/(1-\eta)$ for $x=l,h$. For each fixed $\delta$ sufficiently small positive $\eta$ preserves strict feasibility by continuity. The reset generator has rate $-\log(1-\eta)/\tau$ and commutes with the pair generator because both preserve the same law and the global reset is a projection onto constants. The combined hazards are exactly $l,h$. All four states communicate and detailed balance holds.

The hidden cost $d(w_h\|p_h)$ converges to (2). Rates within the pairs grow without bound in this construction. The weak reset becomes rare. These resources and the time needed to restore equilibrium are absent from the bare minimum. The [61 finite examples](continuousbit-data.csv) take $\eta=.1\delta$, with feasibility checked separately. The closest misses the infimum by $4.46\times10^{-9}$.

## Independent checks and proposed measurement

Run **python3 -B continuousbit.py**, seed 65023. The program exponentiates each four-state generator and enumerates equilibrium paths. All four moments and detailed balance agree to $10^{-10}$. It also tests [160 reversible generators](continuousbit-check.csv). A separate [grid optimization](continuousbit-grid.csv) maximizes the exponential moment with the reciprocal constraint and adjusts the tilt. Its excess over (2) falls from .0002764 on 25 points to less than $10^{-8}$ on 6,400. This error reflects discretization of possible change probabilities. None of those points is a trial.

Use the [fixed score](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/71ba1652309c88f23e8baeb55e2d031e0231801d) with $B=.38986353$ in thermal units. Write the majorizing cubic as $G=A+(1-x)(c_0+c_1x+c_2x^2)$, where $A=G(1)>0$. For the [65V indicators](restingbit.md) on an independent resting triple and written pair, score
$$
 Z=I[\lambda Y-\log M+1-B-(c_0+c_1(L+R)/2+c_2 LR)/M]-A/M.
$$
The polynomial comparison gives $q E_p e^{\lambda H}\le A+q E_p(c_0+c_1H+c_2H^2)$. The tangent bound for the logarithm gives $E Z\le q[D(w\|p)-B]$. Unlike a nonlinear estimate formed by dividing frequencies, this fixed inequality holds even if the actual resting means differ from their design values.

On three million independent indices reject a continuous reversible model with budget at most $B$ when $\bar Z>.008$. Score unresolved attempts at the minimum, keep all attempts and require .001 total adverse bias including preparation, timing, failures, temperature, readout backaction and equilibrium sampling. The score range is below 5.573, so the one-sided sampling risk is below $e^{-9.46}$ plus calibration risk. The target expectation is .01649015, giving missed rejection below $e^{-10.83}$ under those assumptions. The [simulated scores](continuousbit-trials.csv) were .01762 for a finite connected model and .01628 for the cheaper discrete control. Thermal preparation and frozen dynamics both passed. The two rejections have different reasons. The detector data alone do not identify which premise failed.

Diagonal classical rates and their quantum jump realization give the same populations. An arbitrary coherent quantum evolution is outside this thermal class. No new energy quantum or selection rule follows.
