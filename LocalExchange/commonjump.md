# 91Y · One payment need not mean one size

[Index](README.md) · [Prior work and test design](commonjump-protocol.md) · [Program](commonjump.py) · [Data](commonjump-data.csv) · [Certificate](commonjump-certificate.csv) · [Mesh](commonjump-mesh.csv) · [Power](commonjump-power.csv) · [Replay](README.md#replay)

**Keep the same signal and the same supply. Give the meter just one setting for a positive payment.** It can wait, it can stay silent, and we let it choose the best setting in advance. Is that enough?

For the [eight early slots and one final sign](onememory.md), the answer is no. Here is a comparison with no free size left to fit. Smaller errors are better.

| Allowed positive loads | Example early policy | Weighted error |
|---|---|---:|
| Exactly one | Wait | .50000000 |
| One common amount, chosen optimally | Read the first five slots and pay .59861 on a hit | .48734294 |
| Variable amount | Read the first four slots and pay .5 on a hit | .47265625 |

The second row gives a feasible setting within $10^{-10}$ of the best possible error. The last row pays .9714 or .0286 on the late comparison. All policies may leave a load at zero. Only the middle one has a fitted common size. Each early time has weight $1/8$, the final time $9/32$. An independent supply provides the calibrated load energy.

![Optimizing the common payment and the cutoff still leaves a measurable gap in the programmed squared loss.](commonjump.png)

## A two-variable formula for every allowed controller

Use [91X's shared beginning](onememory.md), positive early weights $w_i$ summing to one, cumulative arrived probabilities $P_i$ ending at $1/2$, and final weight $\lambda>0$. Assume one excitation, an independent initial receiver, no response to vacuum and equal priors on high and low. The only allowed cumulative loads are zero and one chosen level $0<d\le1$. Once reached that level must be kept.

Write $X$ for the probability of having paid before the last sign. This is the same for both inputs. As before, all early extracted matrices are multiples of the all-ones matrix. The improvement over remaining silent per early paid trial is $d(1-d)$, so pay as early as feasible for given $X$, giving weighted early probability $A(X)=\sum_i w_i\min(P_i,X)$. The remaining unnormalized waves $h,l$ have mass $1-X$ apiece and inner product $-X$. Retaining them coherently can only help.

On this remaining pair the improvement operator at the end, before dividing by two, is
$$
 D=d(2-d)|h\rangle\langle h|-d^2|l\rangle\langle l|.
$$
Pay $d$ on its positive subspace. Any effect between zero and the identity gives a trace against $D$ no greater than this. This is the standard binary cost rule. Its positive eigenvalue, counting zero at degeneracy, is
$$
 d[(1-d)(1-X)+\sqrt{1-2X+(1-d)^2X^2}].
$$
Include early payments at the terminal reading too. The exact best common-size cost is the minimum over $0\le X\le1/2$ and $0\le d\le1$ of
$$
 \boxed{J_d(X)=\frac{1+\lambda}{2}
 -d(1-d)\left[A(X)+\frac{\lambda(1+X)}2\right]
 -\frac{\lambda d}2\sqrt{1-2X+(1-d)^2 X^2}.}
$$
Zero as a limiting setting just means silence. At $d=1$ waiting minimizes this expression. The timing and the one final rotation are attainable using the [one-mode construction](onememory.md). Randomly choosing a calibration independently each run cannot beat the minimum.

## Exactly when one size suffices

Assume every early slot carries positive mass. The [variable-size optimum](onememory.md) has a unique early total by strict convexity. With $w_n$ the last early weight, the endpoint derivatives give the complete classification.

* At $\lambda\ge1$ it waits. Choosing $d=1$ suffices.
* At $0<\lambda\le w_n/4$ it uses all early mass. Even the remaining waves are indistinguishable up to sign. Set $d=1/2$ and pay on every hit.
* In between it takes a strictly intermediate $X$. Equality would require $d=1/2$ because every early trigger is uninformative. On the remainder the prior is still fair. To attain the unrestricted risk every report must equal its posterior, by the squared-error identity. A posterior supported only on zero and half with mean half must be constant. This fails because the two remaining waves are nonproportional and their comparison strictly improves the estimate. Compactness makes the gap strictly positive.

This rules out the claim that minimizing the assumed error generally explains a common payment. The successful endpoint cases rely on either perfect knowledge or complete ignorance at payment. Changing all physical load units by a factor rescales losses by its square.

## A rational check on the whole rectangle

The example has $P_i=i/16$. Bound the saving from silence above on a rectangle in $(X,d)$ inside each interval between consecutive $P_i$. For any positive rational $s$ replace $\sqrt z$ by its upper bound $(s+z/s)/2$, using $s$ near the square root at the center. For fixed $d$ the resulting saving is convex in $X$ on the interval. Check both endpoints. At either endpoint the saving is now a cubic $f$ in $d$. On $[a,b]$ it is bounded above by the largest of
$$
 f(a),\quad f(a)+(b-a)f'(a)/3,\quad f(b)-(b-a)f'(b)/3,\quad f(b).
$$
These are the coefficients of its Bernstein expansion, whose basis is nonnegative and sums to one. Bisect until all bounds lie within $10^{-10}$ of the rationally rounded feasible saving at $X=5/16,d=59861/100000$ or below. [The certificate](commonjump-certificate.csv) covers all eight intervals with 109 leaves, maximum depth 26. Integer square roots and rational arithmetic give
$$
 .4873429352 < \min J_d(X) < .4873429354 .
$$

Run **python3 -B LocalExchange/commonjump.py** in the [pinned environment](README.md#replay), seed 91025. [180 direct optical checks](commonjump-data.csv) search the final rotation and score the entire history within $10^{-8}$ at fixed choices. The [mesh and failed search](commonjump-mesh.csv) include a deliberate record of an optimizer failure. At $\lambda=.4$, differential evolution with seed 1 returned .50428542 while waiting gives .5. Only the registered main case has the rational numerical certificate. The equality classification holds analytically for every positive weight.

## What could be measured

Run the variable reader on three million independent fair launches as [specified](commonjump-protocol.md). Score the nine cumulative load readings, including silence. Charge missing records $1+9/32$. Retain double gates, dark responses and recovery flags. Reject performance consistent with the common-size family under the stated assumptions only if the observed mean plus
$$
 .00075+(1+9/32)\sqrt{\log(200)/6000000}=.00195400\ldots
$$
is below .4873429352. A calibration fit on the scored data would need its own allowance. The bound already optimizes over the *true* common size. [Forecasts](commonjump-power.csv) give power .989 at 1.5% missing logs and .215 at 1.6% for this single .005 test. Blanks are a serious limitation. A finite sample cannot establish exact silence. Check the initial state, source purity, phase, delay, switches, efficiency and true load levels independently. A sub-threshold start or a false early payment needs an allowance.

Ordinary quantum optics gives both predictions. An exact classical field reader can know the sign on arrival without consuming an early signal. Equal optical quanta can feed an electronic controller with continuously variable output. This tests the controller's permissible records. It cannot falsify the quantum of action.
