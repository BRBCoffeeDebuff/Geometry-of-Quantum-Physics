# 31Y · A bound with no photon-number cutoff

[Physical picture and design](mask.md) · [Earlier work, exact locations and scope](mask-protocol.md)

## Measurement law

There are $d\ge1$ disjoint input slots. Loss is linear with vacuum in the other inputs. Within and across slots the counter has the same efficiency $0<\eta\le1$, senses all modes and is initially live. It reports whether anything was detected. No dark reports for now. Take a fresh product distribution of shutters, each shut with probability $0<z<1$, or put power transmission $1-z$ everywhere. The two ensembles have the same source law. All variables in this calculation are dimensionless. The letter $N$ below counts photons and differs from the continuous action in Note 12.

For slot occupation numbers $n_i$ and $N=\sum n_i$, write

$$
a=1-\eta,\qquad m_x=z+(1-z)a^x,\qquad b=m_1.
$$

Take $a^0=1$. With power transmission $u$, the no-report effect for one mode has diagonal entries $(1-u\eta)^n$ by expanding the splitter with a vacuum input and summing over undetected photons. Loss modes of different input occupations in the silent branch are orthogonal. A tensor product over an orthogonal mode basis gives the same formula for the sum of unresolved occupations at common transmission. It thus suffices to average the following over the joint number diagonal, including a partial trace over any reference. No independent photon source, choice of relative phase, fixed total, or uniform routing is required.

$$
M(n)=\prod_i m_{n_i},\qquad D(n)=b^N,\qquad \Delta=E[M(n)-D(n)] .
$$

Here $M$ means shutter silence and $D$ uniform dimmer silence. Jensen on a variable equal to 1 or $a$ gives $m_n\ge b^n$ with strict inequality exactly for $n\ge2$. This proves the sign. Equivalently, commute the common loss to the input. With $K'$ occupied slots among $N'$ survivors, the difference is $E[z^{K'}-z^{N'}]$. Empty pulses cancel.

## Sharp unconditional interval

Let $P$ be the ideal input number probability that some slot holds at least two photons. Then

$$
cP\le\Delta\le zP,\qquad
c=\min\{A,B,z^d\},\quad
A=z(1-z)\eta^2 b^{d-1},\quad B=m_2^d-b^{2d}.
$$

The upper bound follows from the survivor expression, since nonzero contributions require a shared input slot and $K'\ge1$. Put ever more photons into one slot to approach $z$. The lower bound has three candidates, attained or approached with populations $(2,1,\ldots,1)$, $(2,2,\ldots,2)$ and $(r,\ldots,r)$ as $r\to\infty$. Mixing with vacuum and between these examples gives sharp bounds in closure using the contrast alone. Absolute rates can add information.

For $\eta=1$, the gap is $z^K-z^N\ge z^d(1-z)$ on the event in question, where $K$ counts occupied slots. This is $A$, the minimum. For $0<\eta<1$, the function $\log m_x$ is convex, as is seen by two derivatives. Moving one photon from an occupation at least two larger than another to the smaller one decreases the product at fixed total.

1. For $2\le N\le d+1$ preserve a pair in one slot and move extras to empty slots until all others are at most single and the chosen pair has size two. Each transfer decreases the product. The final gap is $(m_2-b^2)b^{N-2}\ge A$.
2. For $N\ge d+1$ balancing leaves $d-j$ copies of $k$ and $j$ copies of $k+1$ with $N=dk+j$. Include $j=d$ to join adjacent ranges. The gap is $m_k^{d-j}m_{k+1}^j-b^{dk+j}$. Its forward difference in $j$ is
   $$(1-b)b^{dk+j}-(m_k-m_{k+1})m_k^{d-j-1}m_{k+1}^j.$$
   The ratio of the first positive term to the subtracted term cannot increase, since $m_{k+1}/m_k\ge b$. The minimum is at an end. For $k=1$ start at $j=1$, yielding $A$ or $B$. Thereafter we need only all-equal occupations.
3. Extend those to real $x\ge2$. For $f(x)=m_x^d-b^{dx}$,
   $$\frac{f'(x)}{d b^{dx}}=-\log b+(1-z)(\log a)\frac{a^x m_x^{d-1}}{b^{dx}} .$$
   The magnitude of the second term is log convex. Therefore $\{x:f'(x)\ge0\}$ is an interval. It contains 1 because $(1-z)a\log a-b\log b>0$ by strict convexity of $t\log t$. On $[2,\infty)$ a decrease cannot be followed by an increase. The infimum is $f(2)$ or $f(\infty)=z^d$. This proves the claim without extrapolating any numerical cutoff.

At $\eta=0$ or $z=0,1$ both probabilities coincide regardless of the source. Unknown common efficiency still permits $P\ge\Delta/z$. The converse can become useless as efficiency tends to zero. An unbounded number of slots likewise destroys a uniform positive floor.

## Which coin to use?

Maximize the guarantee $c$ for given $d,\eta$. The strictly log-concave $A$ peaks at the unique $z_*\in[1/2,1)$ solving

$$
(1-2z_*)b_*+(d-1)\eta z_*(1-z_*)=0 .
$$

For $d\ge2$ this implies $(d-1)(1-b_*)/b_*\le1$, so $b\ge(d-1)/d$ for $z\ge z_*$. Factoring the difference of powers gives

$$
\frac{B}{A}=\frac{\sum_{j=0}^{d-1}m_2^j(b^2)^{d-1-j}}{b^{d-1}}\ge d b^{d-1}\ge1,
$$

where the last step uses Bernoulli's inequality. For $d=1$ there is equality. Finally $z^d/A=(z/b)^{d-1}/[\eta^2(1-z)]$ increases strictly. Thus if $z_*^d\ge A(z_*)$ the peak is optimal. Otherwise the unique larger crossing $z^d=A(z)$ is optimal. To its left $z^d$ caps the guarantee and to its right $A$ decreases. In [32 slots at efficiency .1](mask-dense.csv) that crossing sets the optimum. Maximizing the pair response alone would miss it. This design optimizes the worst contrast, without accounting for different variances or switching costs.

## Controls and uncertainty

* A common independent probability $r$ of a dark report multiplies both quiet rates and the contrast by $1-r$. A known common factor can be divided out, propagating its uncertainty. Setting-dependent loss, mask correlations, a blind polarization, source feedback or pre-existing dead time require separate controls. With two separated photons a common shutter produces exactly the same contrast as a shared pair. With three separated photons, equiprobable even parity patterns of fair switches are pairwise independent yet give .28 versus .216 for efficiency .8. The third-order dependence matters.
* A coherent pulse of mean $\mu$ in one slot gives $M=z+(1-z)e^{-\eta\mu}$ and $D=e^{-(1-z)\eta\mu}$. A distinct classical device fires when a fresh uniform threshold on $[0,1]$ is below $\eta$ times the transmitted energy in units of one test pulse. At unit energy both settings then give silence $b$ even for a continuous field. This device saturates at higher energies. Its response needs independent calibration.
* Let $\widehat\Delta$ be the difference of two independent sample means with $n$ attempts each. Hoeffding gives a two-sided tail $2\exp(-n t^2)$ for sampling error greater than $t$. With a combined absolute bias budget .001, the single primary cutoff .004 has size at most .00015941 under zero contrast at $n=2^{20}$. Against .01024 the miss bound is $\exp[-n(.01024-.004-.001)^2]\simeq3.14\,10^{-13}$. At 99% confidence expand the observed contrast by $\pm(.001+\sqrt{\log(200)/n})$ before taking bounds on $P$. Minimize $c$ over permitted calibrations and use the largest permitted $z$ for the lower inference. An inconsistent interval challenges the assumptions. Conditional on the nominal calibrations the exact-contrast example in the [main text](mask.md) omits these finite-sample errors.
* [Simulation](mask.py) independently expands splitter probabilities and enumerates patterns, compares all nondecreasing slot vectors with occupations 0 through 6 plus a dense case at 2048 each, and numerically maximizes the guarantee. This truncation is only a check. Identities use $10^{-9}$ absolute tolerance and optimized settings $10^{-6}$. The two sizes use independent seeds, per-photon random losses and switches. All eight quiet counts fall in their 99% simultaneous binomial prediction ranges by Bonferroni. No parameter was fitted to these observations.
