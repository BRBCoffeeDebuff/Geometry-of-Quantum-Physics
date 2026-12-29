# 34M · Odds under selective attenuation

[Reader explanation](order.md) · [Closest derivations](order-protocol.md) · [Implementation](order.py)

## 1. Restricted operational assumptions

Use a fixed orthogonal basis of $d\ge2$ labels. Each pure preparation is a ray of a complex coordinate vector $x$. A sharp test gives a single exhaustive record with unknown probabilities $p_j(x)$, zero for absent coordinates. Equal magnitudes on the support give the uniform law on that support, for every phase choice. A sharp reading first prepares its label with no further memory affecting the tap.

Tap only label $i$. The through branch has the ray of $D_i(T)x$ with coordinate $i$ multiplied by $\sqrt T$ and the others unchanged. The diverted branch has only label $i$. These are assumptions about conditional **states** of branches with nonzero probability. They do not specify their frequencies. The final label depends only on the resulting ray, just as in a fresh preparation. Let the probability of transmission on an input known to be $i$ be $h_i(T)$. On any other sharp label it is one. Assume $h_i(1/2)=1/2$ by symmetry of the two output flags on a certain tapped input, with no offset-dependent preference. The same hardware at the same setting is used across inputs. Sharp readouts and flag readouts have an ordinary joint probability in each order.

The substantive comparison is equality of these two joint tables. Write $S$ for transmission probability with tap first. For $j\ne i$ this gives
$$
S p_i(D_i(T)x)=h_i(T)p_i(x),\qquad
S p_j(D_i(T)x)=p_j(x),\qquad
S=1-(1-h_i(T))p_i(x). \tag{1}
$$
The diverted column then agrees automatically. If a sharp measurement is destructive or the state retains a hidden history that affects later probabilities, (1) need not hold. We do not infer this assumption from coincidence of final wave amplitudes.

## 2. With arbitrary settings

Where $p_j(x)>0$, transmission has positive probability and the odds $p_i/p_j$ scale by $h_i(T)$. Begin with equal coordinates on $i,j$ only, and compare applying this odds identity twice with applying it once at the product setting. The same final ray gives
$$
h_i(ST)=h_i(S)h_i(T).
$$
Here $S,T$ denote control settings. This argument needs the two-order experiment on each of the intermediate rays. It does not posit a likelihood for combined devices.

Since $h_i$ is bounded in $[0,1]$, it is nondecreasing by factoring a smaller transmission as the larger one times a number in $[0,1]$. Its value at every $2^{-m/n}$ follows from the half tap by taking powers and nonnegative roots. Density and monotonicity give $h_i(T)=T$ on $(0,1]$. At zero (1) and absence give zero. Without the half calibration, $h_i(T)=T^\alpha$ with common positive $\alpha$ and $p_i\propto|x_i|^{2\alpha}$ works for this restricted family. An output symmetry or equivalent test carries real content.

For an arbitrary target start with its support uniformly populated, including its phases, and reduce each component to its target magnitude relative to a largest one. By (1) each affected odds ratio acquires the squared attenuation factor, so
$$
p_i(x)=\frac{|x_i|^2}{\sum_j|x_j|^2}.
$$
An initially zero coordinate is handled by starting on the smaller support. Replacing uniformity by label preferences leaves the family $p_i\propto w_i|x_i|^2$ with arbitrary positive constants, also satisfying (1). A distorted state update can equally hide a different probability exponent. Replacing the amplitude multiplier by $T^{1/(2\alpha)}$ accommodates $p_i\propto|x_i|^{2\alpha}$ even with the standard sharp transmission $T$. The through ray needs separate physical calibration.

The result holds in each basis in which the full premises are met. For a finite list of sharp energies one can apply taps with $T_j=e^{-2uE_j}$ successively. If passing each test leaves exactly the prescribed conditional state and no device memory, the successive normalizations telescope to $\sum_j p_jT_j$. The joint transmitted weight of each bin is $p_jT_j$. This supplies (1) of [34L](quiet-proof.md) on this list. A continuous spectrum needs an independent idealization or a limit with controlled tails and countable additivity. The geometric attenuation is already part of the instrument law.

## 3. How many settings?

With taps at $1/2$ and $1/3$ on each coordinate, suppose the sharp probability is continuous at equal-support rays. Starting from equal coordinates on $i,j$ gives strictly positive odds after any finite halvings there. If $h_i(1/3)=0$ the odds after a third on $i$ and any number of subsequent halvings on $j$ remain zero. Using arbitrarily many thirds on $i$ and suitable halvings on $j$ brings the intensity ratio arbitrarily close to one, a contradiction to continuity. Such positive integers $m,n$ with $m\log 3-n\log 2\to0$ follow by the pigeonhole approximation to the irrational ratio of the logs. Thus $h_i(1/3)>0$. For this sequence continuity gives $h_i(1/3)^m 2^n\to1$. Take logs, divide by $m\to\infty$ and get $h_i(1/3)=1/3$. This works for every label.

Under continuity throughout each fixed support, the result now follows by density. The odds ratios producible by applying halves and thirds on different labels include all $2^n3^m$ for integer $n,m$ by adding common attenuation to avoid negative operation counts. These products are dense on the positive line, using arbitrarily small nonzero integer combinations of the logs and their multiples. Apply this independently to ratios with a reference coordinate and pass to the target. This is an all-input theorem about two settings, not a finite list of experimental trials.

**One tap.** In two dimensions define $r=|x_1|^2/|x_2|^2$, $t=\log_2 r$ and
$$
\log\frac{p_1}{1-p_1}=t\log 2+\alpha\sin(2\pi k t),\qquad k\in\mathbb N .
\tag{2}
$$
Use the endpoint limits. For $\alpha=.08,k=1$ the log-odds derivative is at least $\log 2-2\pi\alpha>0$. This response is analytic in the interior, monotone and symmetric. It passes (1) on either label at the half tap for every input. It fails at a third. It is continuous at the endpoints but not differentiable with respect to intensity ratio at zero. Indeed $p_1/r$ has different limits along dyadic approaches with different initial ratios. See [endpoints](order-end.csv). A nonstandard globally smooth binary variant with this phase-independent response and a half tap cannot exist. If the derivative at zero exists, the half-tap relation makes the odds divided by $r$ constant along each dyadic approach. Its limit must be common to all approaches and equals one by the balanced case. The same conclusion holds for a phase-independent twice differentiable function of the real amplitude components at the empty port.

**Two taps at finite precision.** With integer $k$ tending to infinity along good approximations of $\log_2 3$, the absolute residual in each joint entry at a third is at most
$$
\frac{2\pi|\alpha|}{4}\operatorname{dist}(k\log_2 3,\mathbb Z).
$$
Indeed the ideal update of the original probability would translate its log odds by $-\log 3$ for a tap on path 1. The actual translated ripple differs by at most $2\pi|\alpha|$ times the indicated distance. The logistic function has derivative at most $1/4$, and $S\le1$. The complementary label has the opposite error. Choose the flag rate according to (1), so the diverted entry agrees exactly. At $t=1/(4k)$ the discrepancy from ordinary sharp probability tends to $(1+e^{-\alpha})^{-1}-1/2$, about .01999. These fast ripples are **not** monotone. This disproves a uniform robustness guarantee with continuity alone. [Refinement](order-near.csv) records the analytic bound separately from sampled maxima. At $k=665$ the bound on the one-third test is below $8\cdot10^{-6}$.

**Tuning the tap instead.** At a desired binary intensity ratio $T\le1$, apply a tap of known transmission $T$ to an equal preparation. If the through-and-label joint entries with tap first lie within $\epsilon$ of $T/2$ and $1/2$ respectively, then, for positive through probability and $\epsilon<1/2$,
$$
|p_1(D_1(T)x)-T/(1+T)|\le 2\epsilon/(1+T).
$$
Maximize and minimize the fraction first entry over their sum. Opposite signed deviations give the extremes, with clipping at zero only improving the bound. Calibration of the balanced state, tap-on-sharp transmission, realized through state and conditional state sufficiency must be included. This is a pointwise alternative to using many unreliable repetitions.

## 4. Broken controls and the measured test

For the half tap with balanced amplitudes, normalized fourth powers in the sharp rule give transmitted path-1 fraction $1/5$. With the flag marginal fixed at $3/4$, the through-and-1 joint probability changes from $1/4$ to $3/20$. With the **sharp marginal** fixed instead, through probability must be $(1/2)/(4/5)=5/8$. The joint through-and-1 probability is then $1/8$. Neither single marginal checks the joint premise. In this restricted experiment both marginals together actually suffice, because diversion implies path 1. If the sharp result is allowed to depend on the preceding filter as well as the ray, classical Bayesian updating of arbitrary prior label weights produces order agreement. It violates state sufficiency if the same transmitted ray has a different law when prepared directly.

[Unitary verification](order.py) couples a two-state blank to the tapped coordinate by a rotation with entries $\sqrt T,\sqrt{1-T}$, and a separate blank label register by a controlled cyclic shift. Direct tensor amplitudes in the two orders are squared and compared with (1) in the ordinary case. [All joint entries](order-data.csv) agree within $10^{-10}$, including the other phases and three labels. Tests of (2) are tabulated [separately](order-periodic.csv). These simulations assume the conventional readout on the unitary side. They verify consistency and distinguish alternative conditional prescriptions. They are not laboratory confirmation of order independence.

For the [single contrast](order-test.csv), subtract two independent equal-sized event fractions, path first minus tap first. Hoeffding gives one-sided risk $\le\exp[-n(.05-.01)^2]$ for the stated difference bias .01 and $n$ trials **per order**. The [instrument protocol](order.md) keeps unresolved outcomes. The broad order-based probability argument is prior. The restricted conditions, smoothness issue and finite calibration choices are the point of this exercise.
