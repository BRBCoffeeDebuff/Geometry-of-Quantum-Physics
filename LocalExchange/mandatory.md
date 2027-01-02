# 80K · A universal sign model must redraw its arrow

[Index](README.md) · [Prior work and test design](mandatory-protocol.md) · [Program](mandatory.py) · [Data](mandatory-data.csv) · [Matrices](mandatory-grid.csv) · [Multipliers](mandatory-multipliers.csv) · [Finite menu](mandatory-trials.csv) · [Perturbation](mandatory-sectors.csv) · [Risk](mandatory-risk.csv) · [Replay](README.md#replay)

**With one arrow as the whole state, the device has to draw a fresh arrow after the measurement.** Once you know the axis and the answer, knowing the old arrow tells you nothing more about the new one. This is forced if the same device gives the ideal results for every pure input and every later direction. An independent redraw is already a published solution. The question here was whether a gentler update could do the same job.

For a uniformly random first axis the mean angle moved jumps from [12.30° for a single initially uniform ensemble](readturn.md) to **67.5° under the universal rule**. The first figure was the best possible for that one ensemble. The second follows from demanding the same rule work for every preparation. Both are angles of a postulated state, with no established relation to elapsed time, physical space, energy or entropy production.

![The short turn fails on several input states. A different rule can agree on five preparations and fail on the sixth.](mandatory.png)

## The two readings

Use unit vectors on a sphere with normalized area $\sigma$. The hidden arrow $x$ responds to axis $a$ with $Y=\operatorname{sgn}(a\cdot x)$. Prepare the pure direction $s$ with the [unique sign-compatible law](../Receivers/hemisphere-proof.md)

$$
 \mu_s(dx)=4(s\cdot x)_+\,d\sigma(x).
$$

For each fixed $a,y$, set $n=ya$ and $H=\{x:n\cdot x>0\}$. Use a measurable probability kernel $K(x,dx')$ for the new arrow on this branch. This permits private randomness, discontinuities and singular measures. The device receives neither the preparation label nor a separate memory correlated with it given $x$. It must finish the update before the second axis $b$ is available. The next response is the same sign rule on $x'$. Any fixed convention for exact ties suffices.

Ordinary projectors give the first probability and then a pure state along $n$. Require their joint table

$$
 P(Y=y,Z=z\mid s,a,b)=\tfrac14(1+y\,s\cdot a)(1+yz\,a\cdot b).
$$

**Claim.** For fixed $a,y$, the only possible kernel is $K(x,\cdot)=\mu_n$ for area-almost every $x$ in $H$. Outside this branch nothing is prescribed. The null set can depend on $a,y$. This is conditional independence of the *new arrow* from the old one given that outcome and setting. The outcome can still carry information about the old arrow.

## Why the redraw is forced

First fix an input $s$. If the branch has positive mass, its output has the pure sign table for $n$ at all $b$. [32F](../Receivers/hemisphere-proof.md) fixes even a possibly singular output law. The odd part is determined by the sign integrals, and positivity uses up all remaining mass. Thus as measures,

$$
 \int_H K(x,\cdot)\,\mu_s(dx)=\mu_s(H)\mu_n .
$$

This includes the impossible branch at $s=-n$, with both sides zero. An ensemble identity for **one** input would allow many couplings.

For any continuous real test function $f$ put $h(x)=1_H(x)[Kf(x)-\mu_n f]$, where both terms are averages of $f$. The last display gives $\int(s\cdot x)_+ h(x)\,d\sigma(x)=0$ for every $s$. Add the equations for $s$ and $-s$ to find

$$
 \int |s\cdot x|h(x)\,d\sigma(x)=0.
$$

The [cosine transform](mandatory-protocol.md) determines the even part. For a direct check, its Funk–Hecke multiplier in even degree $\ell$ is

$$
 \int_0^1 tP_\ell(t)\,dt=-\frac{P_\ell(0)}{(\ell-1)(\ell+2)}\ne0 .
$$

Multiply the Legendre differential equation by $t$ and integrate by parts twice. The boundary term is $P_\ell(0)$, nonzero for every even degree including zero. Odd degrees vanish. Completeness gives $h(x)=-h(-x)$ almost everywhere. But $h$ vanishes on the opposite hemisphere, so it vanishes everywhere up to area zero. Apply this to a countable dense family of continuous functions, then use uniform approximation to identify the measures off a common null set. This proves necessity. The [known independent redraw](mandatory-protocol.md) proves sufficiency.

Exact constraints on a dense countable set of **preparations** suffice if the entire final sign table is imposed there, since the input integrals are continuous in $s$. This argument makes no claim of numerical stability. A deterministic update of the single arrow is excluded because a point mass cannot equal $\mu_n$. Encoding the input label, retaining a random seed correlated with the preparation, or changing the sign response changes the problem.

## How far the arrow moves

For fixed incoming $x$, write $d=\arccos(x\cdot x')=\pi/2-\arcsin(x\cdot x')$. Only the odd part $2n\cdot x'$ of the new density contributes to the arcsine integral. The vector integral of $x'\arcsin(x\cdot x')$ against uniform area is $(\pi/8)x$ since $\int_0^1t\arcsin t\,dt=\pi/8$. Hence

$$
 E[d\mid x,a,y]=\pi/2-(\pi/4)n\cdot x .
$$

At an independent uniform first axis $E|a\cdot x|=1/2$ and the mean is $3\pi/8$. For pure $s=a$ at a fixed axis the height has mean $2/3$ and the cost is $\pi/3$. In the random-axis experiment the essential supremum is $\pi$. The old arrow can lie arbitrarily close to the equator, with a positive probability of redrawing close to its antipode on the permitted side. Exact antipodes have probability zero. A strict angular travel budget below $\pi$ cannot implement this universal model.

## Why a finite test can fool us

For $m$ prepared directions choose $m+1$ positive-area disjoint patches in $H$. Their $m$ rows of preparation probabilities have a nonzero null vector. Let $h$ take those coefficients on the patches and zero elsewhere, scaled to $\|h\|_\infty=1$. For a transverse unit vector $v$ use

$$
 K(x,dx')=\mu_n(dx')\,[1+\tfrac12 h(x)\operatorname{sgn}(v\cdot x')] .
$$

Reflection across the transverse test plane makes this a probability law. It stays positive and preserves **every** subsequent sign probability at all listed inputs. Use ordinary redraw on other branches. The rule differs on positive area, so by the proof some other preparation must detect it. This finite-menu failure needs no experimental noise.

With $a$ north, $y=+$, $v$ east and six longitude sectors, fit five random inputs and test the sixth at $b=v$. The computed shift of the joint $++$ probability is one quarter of the corresponding weighted sum. Refining from 128 to 384 nodes per coordinate left shifts below $1.2\times10^{-7}$ on the five and **+.00704127** on the sixth. These quadrature values illustrate the exact dimension argument. For a different discrete inversion test the condition number grew from 80 to over 10,000 as the number of unknowns grew from 12 to 192. Numerical recovery on a finite mesh does not prove the continuum result.

## Reproduction and a simple experimental contrast

Run `python3 -B LocalExchange/mandatory.py` with the [recorded environment](README.md#replay), seed 80011. Independent Legendre quadrature through degree 20 agrees within $10^{-12}$. Each of six axis cases used 220,000 arrows, sharing random draws across comparisons. All independent redraw joint errors were below .006 and mean angular errors below .005 radian. The random-axis mean was 1.17942 radians. These are numerical diagnostics. The theorem uses no sampling.

For a separate illustrative design, prepare $s=a$, read $a$ and then read an axis tilted 60°. The square-root update predicts $27/32$ joint positive and the ordinary projective rule $3/4$. The simulation gave .842668 and .750164. In 3,000 independent pairs, count **all** launches, with missing or unresolved outcomes counted outside $++$. With at most .01 independently bounded total probability bias from preparation, intervening instrument, orientation, timing, loss and readout, reject the square-root rule at 2,390 or fewer positives. Its worst binomial false rejection is below $6.2\times10^{-8}$ and the miss bound under the projective law below $7.6\times10^{-7}$. This single contrast can exclude that particular update. It cannot certify independence. No apparatus data were used.

**Assessment.** The conventional account uses two projector probabilities with the first projector supplying the next state. The arrow account adds two continuous hidden coordinates, their preparation law, a sign rule and a stochastic replacement. The proof removes freedom in that replacement under the hypotheses. It supplies no source of fresh randomness and no improvement in predictive scope. Next seek an average cost accessible from one randomized return test.
