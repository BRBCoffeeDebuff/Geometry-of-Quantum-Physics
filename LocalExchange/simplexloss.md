# 66U · A second role for the simplex

[Index](README.md) · [Prior work and test design](simplexloss-protocol.md) · [Program](simplexloss.py) · [Data](simplexloss-data.csv) · [Checks](simplexloss-check.csv) · [Scan](simplexloss-scan.csv) · [Trials](simplexloss-trials.csv) · [Replay](README.md#replay)

Here is a different use for the triangle in the original proposal. Take three detector efficiencies that add to one. Draw a point uniformly inside the triangle of possible divisions. The three shares now specify **how sensitive the lamps are on this launch**. The lamps count a coherent pulse independently once these settings have been made.

Among launches with just one mark, the proportions come out **exactly equal to the power shares**, at every brightness and every division. This works for two lamps, three or more. Within a specific model of random losses we can prove the converse. The equal fractions force a uniform simplex once we specify the total efficiency.

![For two ports the sole-mark fractions agree with the single photon line while the coincidence rates separate them](simplexloss.png)

There is a price. At 70/30 with a coherent pulse of mean one, **61.06%** of launches give no marks and **2.75%** light both lamps. One actual photon through the same splitter and attenuators gives 50% and zero respectively. Both assign 70% of sole marks to A. Looking only at those marks would hide the source difference.

## Two lamps in one line

Set the efficiencies to $U,1-U$ with $U$ uniform from zero to one. At local means $x,y$ the blank probabilities conditional on $U$ are $e^{-Ux},e^{-(1-U)y}$. Integrate over $U$. The chance of A alone divided by $x$ is

$$
 \int_0^1\!\!\int_0^U e^{-vx-(1-U)y}\,dv\,dU
 =\int_{v,w\ge0,\ v+w\le1} e^{-vx-wy}\,dv\,dw.
$$

Doing the same for B alone divided by $y$ fills exactly the same triangle. This is geometry in probability space. No minimization, clock, synchronized phase or extra spatial direction is used. The efficiencies are different within most trials, so [66T](samegain.md) does not apply.

## Characterization for any number of ports

Assume $m\ge2$, a coherent input distributed into independent local coherent modes with means $x_i$, and conditional blank probabilities $e^{-\eta_i x_i}$. The vector $\eta$ is drawn independently of the settings in $[0,1]^m$. Given it, the readouts are independent. Vacuum is quiet. Let $P_i$ denote an unconditional probability of a sole mark. Then

$$
 P_i/x_i=\mathbb E\left[\int_0^{\eta_i} e^{-v x_i}\,dv\prod_{j\ne i}e^{-\eta_jx_j}\right].
$$

**Claim.** The functions $P_i/x_i$ agree on an open set of positive means exactly when $\eta$ has the distribution of $S U$, with $0\le S\le1$ independent of the uniform simplex vector $U$ with $\sum U_i=1$. The degenerate all-zero case gives no sole marks. Otherwise $\Pr(i\mid\text{one mark})=x_i/\sum_j x_j$ for every positive input.

**Forward construction.** At fixed $S=s>0$ choose the other $m-1$ efficiency coordinates with density $(m-1)!/s^{m-1}$ on their simplex. The remaining coordinate equals $s$ minus their sum. Integrating $v$ fills the entire solid $\{u\ge0:\sum u_j\le s\}$ with this same density, for every choice of $i$. Mixing over $s$ preserves the identity, including $s=0$ by continuity.

**Converse.** Compact support makes the displayed integrals entire in all means. Equality on an open set implies equality of every power coefficient by successive one-variable continuation. For any nonnegative multi-index $k$ the quantities

$$
 \frac{\mathbb E\eta^{k+e_i}}{k_i+1}
$$

are independent of $i$ (the common signed factor is $(-1)^{|k|}/\prod k_j!$). Moving one degree between coordinates connects all indices of fixed degree $n$. Therefore $\mathbb E\eta^\alpha/\alpha!$ is one constant $c_n$ for $|\alpha|=n$, with $\alpha!=\prod\alpha_i!$. For $S=\sum\eta_i$ the multinomial expansion gives

$$
 \mathbb ES^n=n!\binom{n+m-1}{m-1}c_n,\quad
 \mathbb E\eta^\alpha=\mathbb ES^n\,\frac{(m-1)!\,\alpha!}{(n+m-1)!}.
$$

The last factor is the uniform simplex moment, by repeated integration. Thus the random vector has all the moments of an independent uniform division of its total. Both laws live in $[0,m]^m$, where polynomial approximation determines the probability measure. If $S>1$ had positive probability, a uniform division would put a coordinate above one with positive probability. This proves the cap, without assuming any sum constraint in advance.

The geometry of a uniform division with random radius is [established probability theory](simplexloss-protocol.md). The implication from the optical identity is conditional on exponential blanks, stability under setting changes and the freedom to change the **total** input too. The original minimum race uses a uniform simplex in a different way and always names one candidate. No priority or new fundamental law is claimed.

## Consequences that the label fractions miss

Every port has mean efficiency $\mathbb E S/m\le1/m$. A higher independently measured efficiency already rules out exact agreement in this model. Two active ports $i,j$ have strictly positive coincidence probability when there is any sensitivity. Indeed, including events with other marks too,

$$
 \Pr(i,j\text{ lit})\ge x_ix_j e^{-x_i-x_j}\frac{\mathbb ES^2}{m(m+1)}.
$$

Use $1-e^{-a}\ge ae^{-a}$ and the second mixed moment. The radius can fluctuate, so one should not infer a negative correlation from the theorem alone.

| 70/30 coherent pulse, mean one | Neither | A alone | B alone | Both | A among singles |
|---|---:|---:|---:|---:|---:|
| Uniform complementary efficiencies | .61058 | .25336 | .10858 | .02748 | .70000 |
| Separate uniform efficiencies | .62131 | .24263 | .09785 | .03821 | .71261 |
| Both set to .5 | .60653 | .25418 | .09816 | .04113 | .72141 |
| Swap .2 and .8 at random | .61090 | .25329 | .10938 | .02642 | .69840 |
| One photon instead, complementary | .50000 | .35000 | .15000 | 0 | .70000 |

Changing the total coherent mean to four gives **23.25%** coincidences with the same 70/30 fraction. For three means .2, .3 and .5 the sole probabilities are .05209, .07813 and .13022. Mixing radii .25 and 1 keeps the same ratios.

## Independent checks and an instrument

[Quadrature](simplexloss-check.csv) uses 2 through 32 Gauss nodes per axis. The triangle change of variables is $(a,(1-a)b,(1-a)(1-b))$ with weight $2(1-a)$. An independent rational moment expansion of the probability of blanks on a subset uses the formula above through degree 35, followed by inclusion-exclusion. Since $\eta\cdot x\le2.8$ in these tests, the exponential remainder is at most $2.8^{36}/36!$ per term before inclusion-exclusion. The methods agree within $10^{-10}$. Grid evaluations are separate from the sampled launches.

Program complementary attenuators from an independent uniform draw before the setting is chosen. Keep both click bits, pulse number, attenuation records, timing and missing events. Independently measure power, background, recovery between gates, multiphoton impurity of the number source and effective transmission including counter efficiency. Ordinary common losses reduce the radius, requiring a recomputation. A shutter fault or detector memory can violate conditional independence. Use the preregistered comparison only when adverse coincidence bias is bounded by .002.

Two million simulated launches per source give .027612 and 0 coincidences. The high cutoff .006 for the one-photon benchmark and low cutoff .021479… for the coherent prediction have combined false rejection at most $2e^{-64}$. For either specified alternative the miss bound is $\exp[-4\,000\,000(.027479-.008)^2]$. These are engineered optical predictions. Existing anticorrelation experiments already test exclusivity. A violation would constrain the calibrated model of the source and receiver.

The calculation uses standard Poisson detection, also available in semiclassical optics. It explains a ratio and derives which sensitivity distributions would suffice, while leaving the individual marks and their energetic cost as inputs. Next remove the parametric attenuation law and test what the records alone force.
