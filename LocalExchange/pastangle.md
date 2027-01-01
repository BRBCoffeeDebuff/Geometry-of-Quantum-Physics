# 81S · How much of the next sign can the past predict?

[Index](README.md) · [Prior work and test design](pastangle-protocol.md) · [Program](pastangle.py) · [Data](pastangle-data.csv) · [Distances](pastangle-mesh.csv) · [Angles](pastangle-sweep.csv) · [Trials](pastangle-trials.csv) · [Replay](README.md#replay)

Start with a bit from the past. It could say which lamp lit last. Show it to a forecaster. Only then prepare a fresh balanced wave. Can the forecaster tell which lamp will light next?

With perfect calibration a simple distance rule forces the answer to be no. With even **1% error** two versions of the same rule give very different limits. If the distance rule holds separately after each past, success cannot exceed **59.95%**. If only the combined record has to obey it, **84.72%** is possible. Both models can give equal numbers of the two signs on balanced trials.

![An average bound on statistical speed allows far better prediction than the same bound imposed in each history group](pastangle.png)

The distance is the angle between two lists of square roots of probabilities. A change in the input polarization gives us an angle to spend changing the output statistics. When one shared allowance covers two groups of trials, the meter can use most of it on the first group during the first half of the turn. During the second half it can favor the other group. A fresh unknown qubit measured by a fixed apparatus has a **separate** allowance within each group.

## Hypotheses

The tag $h$ belongs to a finite list, with probabilities $w_h>0$ fixed before the wave is chosen. Vary only the new wave along $(\cos\theta,\sin\theta)$, $0\le\theta\le 2L$ with $L=\pi/4$. Polarization modes and the apparatus arrangement are held fixed. These are wave angles, half the corresponding Bloch angles. Include every launch with a fixed reporting rule for the two signs. Extra outcomes may be coarsened by a fixed rule, recording their frequencies separately. This is a test of the resulting binary record.

Write the chance of plus given $h$ as $\cos^2\phi_h(\theta)$ with $0\le\phi_h\le2L$. This is a coordinate for **any** binary law. Wrong sign probabilities on each pole and each tag are at most $\epsilon\in[0,1/2]$. Equivalently $\phi_h(0)\le\alpha$ and $\phi_h(2L)\ge 2L-\alpha$, $\alpha=\arcsin\sqrt\epsilon$.

* **Joint bound.** The square-root vector with pairs $\sqrt{w_h}(\cos\phi_h,\sin\phi_h)$ is absolutely continuous with Euclidean speed at most one almost everywhere. Its squared speed is $\sum w_h(\phi_h')^2$. This follows by differentiation, including the zero-coordinate cases by absolute continuity. Each angle is absolutely continuous because inverse angle on the closed quadrant arc is Lipschitz for chord distance. One can equivalently bound the angular distance between every two output vectors by the input angle.
* **Separate bound.** Require $|\phi_h'|\le1$ almost everywhere on each absolutely continuous curve. This follows for a new isolated qubit uncorrelated with the past and its apparatus, with a fixed measurement given that past. Even if memory changes the measurement, for that group the overlap between the input vectors is at most the sum of the square roots of matching outcome probability products. Insert the effects summing to identity and use Cauchy–Schwarz. This gives the angular bound. A leaked preparation label or a second copy changes the premise.

If an expanded log satisfies the joint bound then a fixed coarsening does too, since grouping coordinates into Euclidean norms cannot increase distance. A marginal sign histogram alone does not control the expanded log.

## Exact calibration, with memory allowed

At $\epsilon=0$ the vector of angles starts at zero and ends at the constant $2L$ in the weighted Euclidean space. Its endpoint distance is $2L$. There is only that much time at speed one, so the path must be straight, $\phi_h(\theta)=\theta$ for every $h$. No tensor-product model for the records is needed. This uses the same metric rigidity as the [known projective result](pastangle-protocol.md).

In a sequential experiment let the tag be the entire finite recorded past at each gate. Require the corresponding comparisons for every prefix of preparations, with the next setting chosen independently after that past. The conditional sign probabilities are then the ordinary squares and do not depend on the previous signs. Multiplication gives the product law for fixed input schedules. For feedback schedules the corresponding conditional probabilities still hold, though the settings themselves can carry dependence. Testing a single coarse tag only constrains that tag. None of these claims specifies unobserved variables or pulse energy.

A broken control uses one hidden uniform draw $U$ for all launches. Show plus if $U<\cos^2\theta$. Every marginal is correct, both calibration poles are perfect and two balanced signs always agree. The recorded joint square-root curve moves too fast near the balanced point.

## Sharp result at nonzero error

The best success given the tag at $\theta=L$ is
$$
 P_{\mathrm{guess}}=\frac12+\frac12\sum_h w_h\sin(2s_h),
 \qquad s_h=|\phi_h(L)-L|.
$$
For the separate bound, the two endpoint distances imply $s_h\le\alpha$. Hence success is at most $1/2+\sqrt{\epsilon(1-\epsilon)}$. Projective analyzers rotated by opposite angles $\pm\alpha$ attain this with either tag. The absolute values in the square-root coordinates fold the output angle at a zero probability.

For the joint case put $z=L-\alpha$ and $f(s)=((z+s)^2+(z-s)_+^2)/2$. The two half-path distances in the weighted space are at most $L$ each. Given a middle angle, its minimum distances to allowed initial and final angles are $(\phi_h(L)-\alpha)_+$ and $(2L-\alpha-\phi_h(L))_+$. Squaring, summing and averaging the halves gives $\sum w_h f(s_h)\le L^2$. Convexity of $f$ and concavity of $\sin(2s)$ on $[0,L]$ yield

$$
 P_{\mathrm{guess}}\le \tfrac12+\tfrac12\sin(2s_*),\quad
 s_*=\min\left(L,\begin{cases}
 \sqrt{L^2-z^2},&z\ge L/\sqrt2,\\
 \sqrt2 L-z,&z<L/\sqrt2.
 \end{cases}\right)
$$

To attain the bound take two equally frequent tags with middle angles $L\pm s_*$. For each tag choose the nearest allowed starting and ending angles. Interpolate linearly on each half. The two groups interchange their fast and slow portions and both joint speeds are $\sqrt{f(s_*)}/L\le1$. At 1% error the faster group has speed 1.36114. This is an explicit continuous probability law on the full meridian. An informed classical controller can generate it. It exceeds the fresh-qubit limit. The bound holds for arbitrary weights, but need not be tight for a specified unbalanced tag.

For small $\epsilon$ the joint advantage over chance scales as $\sqrt{\pi/2}\,\epsilon^{1/4}$ whereas the separate advantage scales as $\sqrt\epsilon$. Perfect prediction becomes possible under the averaged restriction at $\epsilon=\sin^2((2-\sqrt2)L)\simeq .19715$.

## A finite check

Use independent two-launch runs. The first sign is the tag. Generate it with a fair source or simulate this memory input with a fair private bit, testing the corresponding setup. Then randomly select north, balanced or south for a separately prepared wave. Record every earlier sign, subsequent sign, timing, erasure and coincidence. Predeclare guessing the same sign. Compare wrong-pole rates in all four groups and the balanced success separately for both tags, using their equal-weight average. Keep all misses under a fixed assignment or take the worst cases for error and guessing. Calibrate preparation errors, temporal overlap, extra photons and source leakage before testing. This comparison concerns a binary record. It is silent on detector heat.

For $n$ independent observations per cell, add $r=\sqrt{\log(600)/(2n)}$ to the largest of the four observed errors and subtract $r$ from the equal-weight average of the two successes. The six one-sided Hoeffding allowances together cost at most .01. Use actual sample sizes per cell if unequal, with no postselection. Predetermined allocation or stopping by independently chosen cell identities only is assumed. Increase allowances for known input trace distances and record uncertainty. If the lower success exceeds the separate bound using the upper error capped at .5, reject that calibrated fresh-input hypothesis. A failed preparation or leaked label can do this. One test cannot establish a continuous speed limit. The weaker model only **allows** the larger effect.

At $n=200{,}000$ per cell, $r\simeq.004$. In simulation the averaged controller gave lower success .84361 against .61839 allowed and the rotated analyzer gave .59519 against .61761. The independent optimization varied the group endpoint and middle angles and enumerated prediction choices. It found .847211 at equal weights and .750445 at 80/20 for the primary error. At zero error the optimizer exceeded one half by less than $2\cdot10^{-7}$, an infeasibility tolerance effect at a tangent constraint. The proof fixes the exact value. In checking dark ports on the mesh, subtracting nearly unit probability from one lost precision in a square root. The program now uses the orthogonal projected amplitude directly. The speed tests on a grid are diagnostic only.

Run `python3 -B LocalExchange/pastangle.py` in the [recorded environment](README.md#replay). The exact result is a compact geometric explanation of conditional probabilities once the distance rule and calibration are supplied. The ordinary qubit proof already gives a stronger restriction in the noisy case. Neither argument fixes how much is paid.
