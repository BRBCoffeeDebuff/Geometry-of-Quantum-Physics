# Uniform approximation, exact nonidentifiability and the bright tail

[Explanation](nocap.md) · [Screen](nocap-protocol.md) · [Tests](nocap-check.md)

## A two-variable description without a temporal mode count

Use a one-tick delay with both ends in the aperture, one observed exit, vacuum in unused ports and equal detector efficiency $\nu>0$ across all times and internal states. The input law is fixed independently of the controls. Count the whole exit. Use a first splitter whose early fraction $p$ gives $\rho=2\sqrt{p(1-p)}$, and common phase zero or $\pi$. Equivalently use [48V's path marker](visibility-proof.md) for this total measurement. The one-body detection effect is

$$T_\pm=\tfrac{\nu}{2}(I\pm\rho A),\qquad A=(S+S^\dagger)/2,$$

where $S$ is the one-step shift compressed to input times. $A$ has spectrum in $[-1,1]$ and is independent of the controls. Other known fixed link phases are allowed if $A$ is kept fixed. Its dimension and the unobserved labels will disappear.

In each number sector take the joint spectral distribution of $A$ on the factors as in [48K](collectone-proof.md). Given a spectral list, assign each factor with value $\lambda$ a mathematical plus sign with probability $(1+\lambda)/2$ independently, otherwise minus. Let $a,b$ be the sign totals. This is a convex decomposition of the counting effect. It does not ascribe paths to photons. There is a common probability law $\pi_{ab}$ across all settings. Its number sum $a+b$ has the incident number law, and the two-variable generating function $F(x,y)=\sum\pi_{ab}x^a y^b$ gives

$$\mathbb E[s^K]=F(1-t(1+\rho),1-t(1-\rho)),\qquad t=\nu(1-s)/2$$

for positive phase sign. The negative sign swaps the arguments. Here $K$ is the registered total. Conditional on $a,b$ the positive-sign count is the sum of independent binomials with parameters $(a,\nu(1+\rho)/2)$ and $(b,\nu(1-\rho)/2)$. Number coherence is invisible. All sums converge for bounded scores. We have not assumed a finite first moment.

## Why arbitrary accuracy is possible

Suppose positive contrasts and positive attenuations can each vary in a nonempty open interval inside their physical range. With a yes/no counter take $s=0$ and change the transmission multiplying $\nu$. The two arguments above cover an open subset of $(-1,1)^2$ since the Jacobian has magnitude $2t$. Equivalently one can vary the bounded score $s^K$ on a number record at fixed efficiency. Knowing the response exactly on an open set determines $F$ by analyticity in each variable.

More strongly, finite linear combinations of arrays $(x^a y^b)_{a,b\ge0}$ over that open set are dense in $c_0(\mathbb N^2)$ in the supremum norm. Otherwise Hahn–Banach separation and the dual $\ell^1$ give a nonzero absolutely summable array annihilating every such evaluation. Its analytic series vanishes on a real rectangle. Fix one argument and then the other, applying one-variable uniqueness twice. Every coefficient is zero, a contradiction. The desired array $\mathbf1_{a+b=1}$ has finite support. Approximate it and average with the argument-swapped version to implement a symmetric rule. Thus at any accuracy there is a **finite** experiment uniform over all sources, with no guarantee of small weights. When only signed number scores are used one may choose $|s|<1$ and truncate them at a sufficiently large registered count with uniformly small additional error.

Conversely, given any **fixed** $L$ strictly positive contrasts, [48V's signed product](visibility-proof.md) of degree $2L$ gives two input laws with distinct single probabilities and identical whole totals at every chosen contrast. This survives varying efficiency and common phases. This obstruction allows enough hidden labels. It addresses exact identification by a fixed list, and is consistent with arbitrarily accurate designs using more settings.

## A concrete three-contrast estimator

Use $\nu=.90$ and the [integer score table](nocap-score.csv). For $\rho\in\{.25,.50,.75\}$ define $g_\rho(k)$ as numerator divided by $10^7$ for $0\le k\le12$, zero above 12. Use both signs equally. The estimator targets $\sum_\rho\mathbb E g_\rho(K)$ with the expectation taken at that contrast. For all nonnegative $a,b$,

$$\left|\sum_\rho\mathbb E[g_\rho(K)\mid a,b]-\mathbf1_{a+b=1}\right|<.0201.$$

For a finite certificate, for $n=a+b\le247$ use coefficients of

$$[(400-h_+)+h_+ z]^a[(400-h_-)+h_- z]^b,\qquad h_\pm=9(20\pm20\rho).$$

Divide by $400^n$, average with $a,b$ swapped, and check the integer inequalities after clearing denominators. The [certificate routine](nocap.py) uses exact integer multiplication, independently of the floating-point linear program. The maximum deviation is .0200001. Beyond 247 every Bernoulli probability is at least $45/400$. By coupling to common uniforms the probability of registering twelve or fewer is at most $\Pr[\mathrm{Bin}(248,45/400)\le12]$. Multiply by $S=\sum_\rho\max_k|g_\rho(k)|=29.2435725$ to bound the error by .00979. Averaging the uniform inequalities over $\pi$ proves the claim. These bounds use probabilities of the full response including overflow. A soft threshold or a saturated last bin requires new coefficients.

## What this assumes

A stable calibration and a prescribed quantum counting law are essential. In a classical complex wave calculation the same two spectral components determine the mean transmission. With additional conditional Poisson detection the incoming number law is a mixture of Poisson distributions, and in particular the single weight cannot exceed $1/e$. The inference is about a number law under measurement assumptions. It provides no mechanism choosing the result of a particular launch.
