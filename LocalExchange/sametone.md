# 89O · Use each tone on both sides

[Index](README.md) · [Prior work and test design](sametone-protocol.md) · [Program](sametone.py) · [Data](sametone-data.csv) · [Large grids](sametone-large.csv) · [Continuous band](sametone-integrals.csv) · [Controls](sametone-controls.csv) · [Trials](sametone-trials.csv) · [Precision](sametone-budget.csv) · [Replay](README.md#replay)

Use one family of tones, starting at a positive frequency and including its integer multiples. Pick two labels such as 2 and 5, then prepare a **fresh** copy of tone 7. Measure all three energies and compare the first two added together with the third. Sometimes use tone 7 as an input. Each tone has to keep its calibration whatever job it does.

Why does this fix the zero? A fixed extra energy is paid twice on the two-input side and only once on the other. The comparison sees it. No one has to prepare a zero-frequency wave.

**A useful rule for imperfect readings.** Pick uniformly among ordered positive pairs whose sum stays on the list. If the root mean square mismatch is at most 10 millijoules, the root mean square error of a uniformly chosen reading from its best energy line through zero is at most 7.08 millijoules. That includes both a bend of the average and fluctuations at each tone. Every reading must be independently prepared given its setting.

![All harmonic additions bound the error. Only adding the first tone loses sensitivity as the list grows.](sametone.png)

A trap is to let the first two readings supply the third. Suppose every tone has random energy, and the **distribution** at tone 7 is exactly the distribution of the sum at 2 and 5. Reusing the same sum gives perfect agreement. A fresh draw from that very same distribution usually disagrees. This extra test of repeatability goes beyond conservation. An ordinary frequency converter is under no obligation to replace its output by an independent sample.

## The two quantities

At angular frequencies $k\omega_0$, $k=1,\ldots,d$, $d\ge2$, let one reading $X_k$ have mean $f_k$ and finite variance $v_k$. Use fixed preparation and meter protocols across all roles. Select a pair uniformly from the $N=d(d-1)/2$ possibilities $i,j\ge1$, $i+j\le d$. For each group draw three independent readings from the respective laws even when the labels coincide. Compare

$$
L=\mathbb E(X_i+Y_j-Z_{i+j})^2,\qquad
F=\min_c \frac1d\sum_{k=1}^{d}\mathbb E(X_k-ck)^2 .
$$

Both quantities have units of energy squared. Here $Y,Z$ are fresh readings. The slope $c$ is an energy per harmonic, $c/\omega_0$ an action. There is one fitted number. One need not estimate it to bound $F$.

**Sharp inequalities**

$$
\boxed{\,2F\le L\le (4+6/(d-1))F\,}.
$$

Exact agreement therefore forces a deterministic linear energy on the tested family. This removes the free intercept in [89N](joinpair.md). It does not derive an indivisible excitation, show that energy is always positive or fix the numerical coefficient. A quantum preparation with one excitation of frequency $k\omega_0$ gives $c=\hbar\omega_0$ above vacuum. A classical oscillator prepared at fixed common action gives the same comparison with arbitrary $c$. The geometric interpretation is that only one direction in the space of energy lists is invisible. A least-squares fit is the shortest conventional calculation.

## Prior result and proof

For fixed energies this is the **same matrix** as the phase equations studied by [Dou, Fan and Zhou, Lemma 4.7](https://arxiv.org/pdf/2205.01847#page=10), published in [The Annals of Statistics](https://doi.org/10.1214/23-AOS2346). Their integer spectrum bound gives the required deterministic inequalities. A first scan here also found integer eigenvalues. The [additional literature screen](sametone-protocol.md#supplemental-originality-checkpoint) identified their proof. We use it as prior work. The order in which endpoints are removed gives a convenient way to see which constants are attained.

Write $M$ for the matrix of rows $e_i+e_j-e_{i+j}$ in the coordinate basis. The exact null vector $k=(1,\ldots,d)^\top$ spans the kernel by the equations with $i=1$. With $T=M^\top M$, expansion gives

$$
T_{ab}=(2d+1-a)\mathbf1_{a=b}-2\mathbf1_{a+b>d}.
$$

The repeated label at $i=j$ contributes a coefficient two in its row. Omitting it changes this formula. The span of the vector of ones and $k$ is invariant since $T\mathbf1=(2d+1)\mathbf1-3k$. Its eigenvalues are 0 and $2d+1$. On the orthogonal complement both the sum and first moment vanish. The last and first coordinates of $Tf$ there are $(d+1)f_d$ and $2d f_1-2f_d$.

For $d\ge4$ these two endpoint coordinates can be prescribed freely because two distinct interior coordinates suffice to satisfy the two moment conditions. On the two-dimensional quotient they give a triangular matrix with eigenvalues $d+1,2d$. Setting both endpoints to zero leaves the same two moment conditions on the interior after shifting the index. Its matrix is the size $d-2$ formula plus three times the identity. Continue the recursion on that restricted space. At size three the single remaining eigenvalue is four. At size two the restricted space is empty. Thus for $d\ge3$ the smallest positive eigenvalue is $d+1$, and the largest is $2d+1$. For $d=2$ the only positive eigenvalue is five.

Let $F_f$ denote the best mean squared line error of the means. Dividing by the pair count gives

$$
\frac{2(d+1)}{d-1}F_f\le\frac{\|Mf\|^2}{N}\le
\frac{2(2d+1)}{d-1}F_f .
$$

The lower bound is attained for $d\ge3$ by $f_i=3i-(d+1)$ for $i<d$, $f_d=-(d-1)(d-2)/2$. The upper bound is attained by a constant offset. Add a sufficiently steep line if positive energies are needed.

**Variation at a fixed tone.** Conditional independence contributes the sum of three variances. Tone $k$ appears $2(d-k)$ times as an input and $k-1$ times as the sum. Therefore

$$
L=\frac{\|Mf\|^2+\sum_k(2d-k-1)v_k}{N},
\qquad F=F_f+\frac1d\sum_k v_k .
$$

The ratio for the variance term lies between 2 and 4. Combining the two decompositions proves the stated bounds. Fluctuations confined to the highest tone of an otherwise straight family attain 2. Every size permits the full upper ratio by a deterministic offset. The weakest test for a systematic bend and the weakest test for a fluctuating energy are different.

## Continuous frequencies

Rescale the band to $0<x\le1$, choose $(x,y)$ with probability density two on $x,y>0,\ x+y\le1$, and compare to a fresh reading at $x+y$. Give the fitted line error $F$ uniform weight over the single band. For square integrable readings the sharp inequalities are

$$
2F\le L\le4F .
$$

For continuous mean curves, sample on $k/d$ and take Riemann limits of the finite inequalities. The projection coefficient converges since $\int_0^1x^2dx=1/3$. Extend by density to $L^2$: the three marginal densities $2(1-x),2(1-x),2x$ are bounded, so taking the three-term difference is continuous in mean square. The variance term is $\int_0^1(4-2x)v(x)\,dx$. A constant offset attains the upper constant. Variance concentrated near one approaches the lower. Even deterministic curves attain the lower ratio in the limit. For the indicator of the last $\epsilon<1/2$ of the band, the mean squared mismatch is $2\epsilon-3\epsilon^2$ by subtracting the two small triangles where an input is also high. The best line error is $\epsilon-3(\epsilon-\epsilon^2/2)^2$.

Uniform sampling over labels is an experimental design, not a distribution derived for a natural radiation source. This continuous statement reaches arbitrarily near zero. Applying it directly to a narrow band bounded away from zero would change the question.

## What the failures reveal

* **One increment only.** With $f_i=(i/d)^2$ the error when adding tone 1 to tone $i$ is $-2i/d^2$. Every such comparison tends to zero while the uniform squared line error tends to $1/80$. Full testing gives limiting loss $2/45$. Exact recurrence using the first tone fixes all values, but accumulating small errors is unsafe.
* **An independent calibration for the upper role.** Reading $i+0.24$ on inputs and $k+0.48$ on the sum reference passes every comparison. The reference must use the same family. A missing tone likewise permits an isolated anomalous reading. This is a reason to account for unsuccessful requests.
* **A correlated reference.** Use a gamma distribution of shape $k$ and scale one at each harmonic. Adding the first two independent readings gives exactly the right law at $i+j$. Reusing that number for the reference gives zero. Independent draws give conditional loss $2(i+j)$, averaging to $4(d+1)/3$ since $i,j,d+1-i-j$ are exchangeable. For 17 tones the prediction is 24. The simulation gives $23.9709\pm0.0528$ sampling standard error at 524,288 groups. This reproduces the [continuous-energy ambiguity](../Fields/energy-proof.md) and states precisely which new premise removes it.
* A common random gain can keep every comparison exact within a group. Randomly intermingle readings from independent runs and monitor common drift. A calibration factor fixed across the entire experiment is inseparable from the fitted slope.

## Reproduction and an instrument decision

Run **python3 -B LocalExchange/sametone.py** in the [pinned environment](README.md#replay), NumPy seed 89015. The script forms every individual comparison through 65 harmonics including held-out 37. The ordered eigenvalues differ from the recursion by under $1.2\times10^{-13}$ versus a $10^{-9}$ tolerance. It checks independent symmetric fluctuations by enumerating eight sign combinations. A separate cumulative-sum implementation verifies the weakest vector through 65,536 tones. Direct continuous quadrature at orders 4–64 agrees on the quadratic. Order four misses the ripple ratio by over 0.5. Sampling, quadrature and deterministic matrix checks are separate.

Use independent launches and the same calibrated calorimeter or interchanged meters. Record the harmonic labels by a clock, the energies in joules and all losses, background and unpaired requests. This is a three-preparation comparison. It requires no approved conversion event. Real meter noise contributes to $L$ even if the underlying energies are fixed. Interpret the theorem first for the **recorded distribution**. An inference about incident energies needs an independently bounded meter error. To use the [inverse comparison](joinpair.md) instead, its score can average over an independently drawn third reading, but the selected inputs, normalized weights and finite score range must match this design. Choosing only pairs that converted changes the measure.

For example, set one external energy unit and test $F\ge0.0002$. It implies $L\ge0.0004$. Require an independent cap of 0.1 on the absolute mismatch without clipping, and total systematic bias at most 0.00005 on the mean squared reading. The cap also must cover missed readings, charged conservatively. With 18,445 independent groups the two-sided 95% Hoeffding allowance is 0.0001. Reject the stated lower limit on $F$ if observed loss plus 0.00015 is below 0.0004. This is one preselected contrast. A constant extra cost 0.02 would by itself give loss 0.0004. Without the cap or other tail information, small observed errors cannot exclude extremely rare large payments.

**Decision.** A fresh same-family reference replaces an unmeasured intercept with a repeatability test. Much of the matrix mathematics is known. Ordinary quantum and classical predictions remain shorter given their respective preparations. The next question is what a clock can check without an energy meter. Wrapped phases cannot simply be inserted in a real least-squares formula.
