# 74B · One finite turn for the amount and the destination

[Index](README.md) · [Prior work and test design](onecontrast-protocol.md) · [Program](onecontrast.py) · [Data](onecontrast-data.csv) · [Bounds](onecontrast-bounds.csv) · [Ports](onecontrast-checks.csv) · [Optimization](onecontrast-lp.csv) · [Angle](onecontrast-scans.csv) · [Curve](onecontrast-curve.csv) · [Controls](onecontrast-controls.csv) · [Power](onecontrast-power.csv) · [Trials](onecontrast-trials.csv) · [Replay](README.md#replay)

**Draw a straight line from the origin that just touches the first hill of the curve $1-\cos x$.** That contact gives a short test of two claims at once. Does every nonempty pulse give the same amount? Does it all go to one meter?

Give one meter a positive phase tag and the other an equal negative one. Amounts in opposite meters cancel part of the turn. An equal split cancels it entirely. Even with no split, a pulse that is too small or too large gives less sideways displacement per unit of action than the pulse at the point of contact. The displacement used here is the loss of the in-phase component, half the squared chord on a unit circle.

![The contrast curve touches the available action line at one positive amount. In the circle, interchanging the destination rates changes only the vertical coordinate of the mean point.](onecontrast.png)

Measure the mean total independently. **If the observed in-phase change reaches the line, every trial is blank or delivers one candidate unit entirely to one meter**, up to events of probability zero. A quarter-cycle reading then recovers the destination frequencies. There is no assumed maximum amount and no need to model a sequence of dividers.

This is a conditional test of measured amounts. The point of contact is [Chau's known bound](https://doi.org/10.1103/PhysRevA.81.062133). The phase per unit of delivered action must be calibrated, and reaching the bound is an experimental hypothesis. Geometry alone does not explain why any source should reach it.

## What an instrument would read

At a narrow angular frequency $\omega$ express each measured energy as an action by dividing by $\omega$. Denote the two nonnegative actions by $J_1,J_2$. Fix a positive coupling $\kappa$ in radians per unit of action. An ideal two-arm reference acquires a relative phase $\kappa(J_1-J_2)$. The probability of the reference difference port is
$$
 q=\tfrac12(1-\operatorname{Re}\chi),\qquad
 \chi=\mathbb E e^{i\kappa(J_1-J_2)}.
$$
A reference shifted by a quarter-cycle on a separate ensemble measures the imaginary part with sign fixed by its calibration. In quantum mechanics this follows from applying a controlled exponential of the two commuting action observables to an equal superposition of reference arms. The same formula holds for a classical reference with a random phase. The assumed coupling must concern the **same quantities** as the energy meters. Software evaluating the formula after measuring both deposits is a consistency check, not an independent phase experiment.

For the comparison set
$$
 \theta=2.33112237\ldots,\quad \tan(\theta/2)=\theta,\quad 0<\theta<\pi,\qquad
 a=\theta/\kappa,\qquad c=1-\cos\theta.
$$
Here $a$ is the candidate action amount. Use $X=J_1/a,\ Y=J_2/a,\ T=X+Y,\ S=X-Y,\ \mu=\mathbb E T<\infty$. Fix the coupling before testing. If it was fitted on pilot data, test the resulting prediction on new launches.

With $\mu=.75$ the limiting difference-port rate is $c\mu/2=.633434$. Replacing ten percent of **all** trials by equal splits in place of occupied unit trials reduces this to .548976. In [the previous fractional example](equaltilts.md) each pulse is entirely in one path and the first two moments of the total still match, yet the rate is .469364. This single finite reading distinguishes cases that all local angle and phase inner products at one setting can miss.

## The proof in two inequalities

The scalar inequality from [Chau, Eqs. (5)–(7)](https://arxiv.org/pdf/1003.0726#page=2) is
$$
 f(u)=\frac{1-\cos(\theta u)}{c}\le |u|,
 \qquad f(u)=|u|\ \Longleftrightarrow\ u=0,\pm1 .
$$
For completeness, $(1-\cos v)/v$ on $0<v<\pi$ has derivative of the sign of $v-\tan(v/2)$. Strict convexity of the tangent there gives one positive critical point. Beyond $\pi$ the ratio is at most $2/\pi$, less than that maximum. Reflection handles negative values.

On every trial
$$
 f(S)\le |S|\le T .
$$
Thus the directly estimable deficit is
$$
 \Delta=\mu-2q/c
 =2\mathbb E\min(X,Y)+\mathbb E\big[|S|-f(S)\big]\ \ge0. \tag{1}
$$
Both terms must vanish at equality. The first requires that one port be empty, the second that the nonempty one receive exactly one. The converse is immediate. If $\mu>1$ equality is impossible. A significantly negative measured deficit challenges the joint calibration or model rather than indicating even stronger concentration.

For $\Delta=0$, let $p_1,p_2$ be the unconditional probabilities of the two unit outcomes. Then
$$
 p_0=1-\mu,\quad
 p_1=\tfrac12(\mu+\operatorname{Im}\chi/\sin\theta),\quad
 p_2=\tfrac12(\mu-\operatorname{Im}\chi/\sin\theta).
$$
At mean .75 and conditional 70/30, $\operatorname{Im}\chi=.2173834$ gives $.525,.225$. The in-phase reading alone cannot distinguish 70/30 from 30/70. This infers frequencies. It does not derive the input gains or say which meter lights on a particular launch.

## What survives error

Equation (1) gives a sharp bound $\mathbb E\min(X,Y)\le\Delta/2$. Equal splits mixed with ideal launches attain it. In particular if the two meters each take at least $b>0$ in an event, its probability is at most $\Delta/(2b)$.

For $0<\eta<1$ put
$$
 k_\eta=1-\max\left\{\frac{f(1-\eta)}{1-\eta},
 \frac{1-\cos(\min(\theta(1+\eta),\pi))}{c(1+\eta)}\right\}>0 .
$$
Then
$$
 \mathbb E\big[T\,\mathbf1_{|T-1|\ge\eta}\big]\le\Delta/k_\eta. \tag{2}
$$
Indeed the largest possible $f(S)$ for fixed $T$ is $f(T)$ until $T=\pi/\theta$ and $2/c$ thereafter. Divide by $T>0$. The envelope increases up to one and decreases afterward. Outside the window it is bounded by $1-k_\eta$. The zero case contributes nothing. At $\eta=.25$ the constant is .065006. A deficit of .001 limits mean action outside the window to .01539 units. At $\eta=.01$ the constant falls to .000111, so resolving one-percent changes is demanding. These are separate bounds, not additive allowances.

No small positive deficit alone bounds the probability of *any* splitting. Use $(1-\epsilon,\epsilon)$ or $(\epsilon,\epsilon)$ with first probability $(.75-2\epsilon)/(1-2\epsilon)$ for small positive $\epsilon$. Every launch splits, the mean stays .75 and the deficit goes to zero. With $\epsilon=10^{-7}$ it is about $2\times10^{-7}$. Similarly a rare very bright pulse can dominate a second moment despite a small deficit. Mean action calibration must account for tails independently. A finite sample with no tail assumption cannot supply a distribution-free upper confidence bound on an unbounded mean.

## Several ports require different signs

Let $X_i\ge0$, $T=\sum X_i$ and $S=\sum \sigma_i X_i$ for a pattern of signs chosen independently of the delivered amounts. Average $q$ over the chosen patterns. Again $\Delta\ge0$ and (2) applies. Equality forces a unit total whenever nonempty, and all active indices must have the same sign for every pattern having positive probability. Therefore the equality test forces a single destination **if and only if** the columns of the sign table are distinct. Identical columns permit a split of one unit across their ports. At least $\lceil\log_2 m\rceil$ patterns are needed for $m$ columns, and distinct binary words attain this number. These settings test exclusivity. Route frequency recovery requires sufficient independent linear combinations as well.

Let $\delta$ be the smallest probability that a pair of columns receives opposite signs. For $\delta>0$ the following bound is convenient, without a claim of optimality for all splits,
$$
 \mathbb E[T-\max_i X_i]\le\Delta/\delta .
$$
For $T>0$ and sums $P,N$ on the two sides, $T-|S|=2\min(P,N)\ge2PN/T$. Averaging the product over signs yields at least $\delta\sum_{i<j}X_iX_j$. Finally $2\sum_{i<j}X_iX_j=T^2-\sum X_i^2\ge T(T-\max_i X_i)$. In the binary case (1) is stronger.

To maximize **minimum pair separation**, a pattern can separate at most $\lfloor m^2/4\rfloor$ pairs. Averaging over pairs bounds $\delta$ by that number divided by $\binom m2$. Uniform balanced cuts attain it by permutation symmetry. For four ports the three patterns $++--,+-+-,+--+$ give $2/3$. This is the usual pair-counting argument behind the Plotkin bound. If the delivered amounts can depend on the pattern, they can always occupy two equal-sign ports and pass. An undisturbed joint law or an independent randomized setting is essential.

## Failure cases and metrology

* **Wrong observable.** The squared return $|\chi|^2$ loses the phase. A vacuum mixture with amount 1.64040712645 entirely in the first port when occupied, at the same mean .75, gives the same squared return .118474 as the 70/30 example. The actual difference-port rates are .40601 and .63343.
* **Wrong generator.** Give the reference a full phase when an upstream flag fires while splitting the delivered unit equally. The test appears ideal although every occupied trial splits. A tag on incident light cannot certify a downstream deposit without a transfer law. A 2% phase gain increase alone changes .63343 to .64582.
* **No mechanical necessity.** A continuously divided classical wave with $X=.525,Y=.225$ gives .11737. A classical ensemble of identical grains satisfies equality as well as the ordinary vacuum and one-photon model. Standard linear optics and a one-photon input give the probabilities immediately by squaring the amplitudes. This comparison tests the joint preparation and instrument, not quantum mechanics as a whole.

## Registered test and decision

Use all triggered trials including blanks. Independently calibrate the mean, phase gain and zero, reference visibility, timing, extra light, recovery and loss. For example if the visibility is $v$ the ideal rate changes to $(1-v\operatorname{Re}\chi)/2$ before other errors. A phase error $\delta\theta$ in the normalized gain changes $q$ by at most $\mu|\delta\theta|/2$. A conservative total rate allowance includes $c|\delta\mu|/2$, that term, half the visibility error and bounded backgrounds, missed events and drifts. Without a demonstrated .004 combined bound the following numerical decision is inapplicable.

For the specified binary preparation reject ideal support at mean .75 if the difference-port fraction falls below $.633434-.004-\sqrt{\log(1000)/(2n)}$. At $n=8192$ independent launches this is .60890, with size at most .001 and power at least .999 against ten percent equal splits by Hoeffding. The simulated rates were .62866 for the ordinary source and .55530 for the split alternative. The 512-run and all other alternatives are diagnostics. No exact equality can be verified in finitely many launches. To report a one-sided upper bound on $\Delta$, use the corresponding lower confidence limit for $q$ and upper limit for $\mu$ with joint error control, or propagate the stated combined rate allowance only once.

[The program](onecontrast.py) computes both reference outputs from controlled complex amplitudes, checks the scalar maximum on separate meshes and searches for violations by linear programming on grids through 8,385 two-port points. At tested deficit budgets both sharp binary examples meet their analytic limits. Random nonnegative inputs at 2, 3, 4 and 8 ports test the separate multiport argument. Seed 74002, numerical tolerance $10^{-9}$. The grids are not experimental samples.

**Decision.** Keep the point of contact as the simpler explanation of this conditional test. One signed contrast plus a calibrated mean replaces the small-angle hierarchy, moment matching and sequential factorization assumptions for testing zero or one. The phase coupling, saturation and the reason a single action scale applies across physical devices are still unexplained. If individual calorimetry is available, checking both deposits directly remains simpler. The next question is how reliably the destination weights themselves follow from imperfect phase measurements.
