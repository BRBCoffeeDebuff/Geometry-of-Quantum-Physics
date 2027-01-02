# 84U · Which pair takes longest to decide?

[Index](README.md) · [Prior work and test design](longdecisions-protocol.md) · [Program](longdecisions.py) · [Data](longdecisions-data.csv) · [Limits](longdecisions-limits.csv) · [Trials](longdecisions-trials.csv) · [Replay](README.md#replay)

A close race can last a long time. A third competitor can make it last even longer. This changes which two lamps we are likely to see still competing if we look late.

In the 60/30/10 example, lamps 2 and 3 are the two lowest pitches in about **11%** of very close finishes by pitch. Yet they make up about **21%** of very late decisions by the [powered device](powered.md). The third lamp affects the time even when it loses. Counting pairs from frequency alone gives the wrong answer.

![The predicted exponential decline fits better at long deadlines. The three competing pairs approach different shares from the dotted close-pitch predictions.](longdecisions.png)

Start the clock when the pump begins. Call a launch unresolved until one lamp is ten times brighter than the next. This is an observer's contrast convention. Nothing switches in the equations. With twice as much cross-inhibition as self-inhibition the fraction still waiting eventually falls by a factor of $e$ every **three growth times**. At the same gain the exponent is identical for two and three ports, while the coefficient changes by a factor of seventeen in the examples below.

| Input | Mean waiting time, simulation | Late fraction at 24, numerical | Long-time formula at 24 |
|---|---:|---:|---:|
| 70/30 | 11.976 ± .008 | .006692 | .006692 |
| 60/30/10 | 17.968 ± .010 | .07485 | .11423 |
| Three equal | 19.225 ± .011 | .11060 | .19046 |

Errors on the mean are one sampling standard error. The large-time expression for 60/30/10 at 13 is **4.47**, impossible for a probability. Keep this failure. A limiting expression is unsafe as a finite-deadline prediction.

## The tail theorem

Fix a finite number $m\ge2$ of positive normalized gains $p_i$, the supplied uniform simplex law for $X$, scores $t_i=X_i/p_i$ and pitches $d_i=f(t_i)=t_i/(1+t_i)$. Use the drives satisfying [84S](earlyorder.md), transduction $w_i=\kappa q_i$ with fixed $\kappa>0$, and the noiseless symmetric dynamics of [84T](powered.md) with $\beta>1$. Define $\tau_\eta$ as the first time in growth units with second-to-largest activity divided by largest at most $\eta\in(0,1)$. Let

$$
 b=\frac{\beta}{\beta-1},\qquad L=2b-1,\qquad
 J_\eta=\int_{\eta/(1-\eta)}^\infty \frac{dx}{x^b(1+x)^b}.
$$

For any specified leader $i$ and runner-up $j$,

$$
 \Pr(\tau_\eta>T,\ i\ {\rm first},\ j\ {\rm second})
 \sim e^{-T/L} A_{ij}.
$$

Here is a formula for the finite positive constant. On their exact tie set put $z_l=t_l-t_i\ge0$ for all $l\ne i,j$ and $a=1-\sum_l p_l z_l\ge0$, with sums over these other labels. Set $t_i=t_j=a$ and $t_l=a+z_l$. Compute the common seed $w=w_i=w_j$, deficits $\delta_l=1-w_l/w$, and

$$
 H=-\frac{F'(f(a))f'(a)}{F(f(a))}>0,
$$

where $F$ is the common-history power function from 84S on this tied configuration. Then

$$
 A_{ij}=(m-1)!\left(\prod_r p_r\right)
 \int_{z\ge0,\ \sum_l p_l z_l\le1}
 \frac{1}{H}\left(\frac{J_\eta\prod_l\delta_l^{-b}}{(\beta-1)w}\right)^{1/L}\,dz .
$$

The integral at two ports means evaluation with no remaining variables and $a=1$. Interchanging the leading labels leaves the integrand and domain unchanged. For an unordered pair double the answer. Common transduction gain multiplies every coefficient by $\kappa^{-1/L}$ relative to unit gain. Changing $\eta$ changes all leading coefficients by a common factor too. Neither affects their limiting proportions.

### Proof including multiple ties

1. In the region with $i$ first, use gaps $t_j-t_i=v$ and $t_l-t_i=z_l$ as independent coordinates. Now $t_i=1-p_jv-\sum p_l z_l$ and the region with $j$ second has $v\le z_l$. The simplex density in these coordinates is $(m-1)!\prod p_r$. Indeed delete $X_i$. The derivative matrix is the product of the remaining diagonal gains and the identity minus a rank-one matrix with every row the remaining gains. Its determinant is the product of those gains times $p_i$.
2. Write $\delta=1-w_j/w_i$ and $\delta_l=1-w_l/w_i$ for the actual configurations. For fixed gains every score lies in a compact interval. The positive seed and derivative bounds of 84S give $\delta\asymp v$ and $\delta_l\asymp z_l$ uniformly. At an ordinary pair tie $\delta/v\to H$. This follows by the mean-value theorem **within each run**, followed by continuity of the common history. No differentiability of a winner label is required.
3. For $\delta<1-\eta$ insert the contrast endpoint from 84T, changing the integration variable to $h=1-w_i s$ in its quadrature. With $h_0=\eta\delta/[(1-\eta)(1-\delta)]$,

$$
 e^{\tau_\eta}-1=
 \frac{\int_{h_0}^1 h^{-b}[\delta+(1-\delta)h]^{-b}
 \prod_l[\delta_l+(1-\delta_l)h]^{-b}\,dh}{(\beta-1)w_i}.
$$

   At fixed positive $z_l$ substitute $h=\delta x$. Multiplying by $\delta^L$ gives a limit $J_\eta\prod_l\delta_l^{-b}/[(\beta-1)w]$, evaluated on the tie. Domination after substitution follows from a constant times $x^{-b}(1+x)^{-b}$ away from zero, for these fixed $z_l$. When $\delta\ge1-\eta$ the time is zero.

4. To justify averaging, bound every outside factor by $\delta_l^{-b}$ and the first two together by $h^{-2b}$. Since $h_0$ is at least a fixed positive multiple of $\delta$, the resulting upper bound is $C v^{-L}\prod_l z_l^{-b}$. Put $v=e^{-T/L}y$. For $T\ge1$, the event $\tau_\eta>T$ therefore restricts $0\le y\le C'\prod_l z_l^{-b/L}$. This has finite volume over the bounded gap domain because $b/L=\beta/(\beta+1)<1$. For almost every fixed $z$, the limiting length in $y$ is exactly the integrand in $A_{ij}$. Dominated convergence proves the assertion. This handles approaches to multiple ties at arbitrary relative rates. A positive atom at exact ties would change the result.

All positive polynomial moments are finite. The exponential moment at rate $s>0$ is finite precisely for $s<1/L$, by integrating the survival probability. The local growth rate of the difference at the two-leader equilibrium is $1/L$. That observation alone would miss the coefficient and the other saddles. Compare the [infinite mean](../PhaseRouting/FollowUp/audit.md) for ensuring more than .75 of the **original transfer**. A powered ratio test is a different task.

## Numerical cross-check and proposed instrument

The [limiting integrals](longdecisions-limits.csv) for three ports use $p_l z_l=r^{\beta+1}$ to cancel the endpoint singularity. A derivative average evaluates a divided difference near equality. Changing 48 to 96 nodes changed the limits by less than $2\times10^{-14}$ relatively. This is a stability check, not a certified integration error. For [finite deadlines](longdecisions-trials.csv) the program instead uses the gap from second to third and brackets the first gap by bisection. A 28-point scan checks the single-crossing assumption on every slice. It is a numerical assumption only. The 42- and 72-node estimates differ by about .000089 in total probability at deadline 18 in the 60/30/10 case. At 24 the difference is below .000001. Individual pair errors can cancel.

Independently, 131,072 normalized complex Gaussian draws per design use the full constant matrix and the scalar time integral. Direct wave and activity time stepping on 48 reference draws agreed within $2.83\times10^{-11}$ growth times. The largest absolute standardized count difference for bins with expected count at least 20 was 1.68. Bins overlap and samples at very late times are sparse. The changed control $\beta=3,\eta=.2$ has exponent .5 and a limiting 2–3 share of .23285. [Replay](README.md#replay), seed 8421.

For one proposed comparison, preselect the three-port run at 24. Read all intensities at that time and count launches still below tenfold contrast. A definite bracket comes from assigning all ambiguous or missing launches first to resolved and then to unresolved. Count both labels of each unresolved pair if distinguishable. With 50,000 independent launches the two-sided 95% Hoeffding half-width for the one total fraction is .00608. Expand for independently bounded timing, transduction, pump mismatch and loss errors. Reject the calibrated device model only if its separately validated finite-time prediction interval misses the expanded bracket. With the nominal .07485, the asymptotic .11423 is far enough away to be misleading. Numerical refinement alone supplies no rigorous instrument error interval. Extra deadlines here are exploratory.

**Decision.** The exponent is ordinary metastable amplification. The pair distribution tests the specific encoder and competition. Neither establishes a fundamental clock. In the two-port formula $A_{12}+A_{21}$ is proportional to $p(1-p)$ since both tied pitches are always $1/2$. The labels have the right probabilities, but this extra dependence makes the timestamp suspect as a reading from one unknown quantum state.
