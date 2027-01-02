# 66S · What the third lamp changes

[Index](README.md) · [Prior work and test design](threepowers-protocol.md) · [Program](threepowers.py) · [Data](threepowers-data.csv) · [Bounds](threepowers-bounds.csv) · [Scan](threepowers-scan.csv) · [Trials](threepowers-trials.csv) · [Replay](README.md#replay)

The [two-lamp trick](onebrightness.md) used the fact that adding power to one lamp takes exactly that much away from its partner. A third lamp can take up the slack. This makes **one total brightness enough** if we can scan the division three ways.

Even a single 1:2:3 setting works mathematically for identical, independent, phase-insensitive receivers that are quiet in vacuum and light on at least 99% of one-photon inputs. The difficulty is precision. We can prove a discrepancy yet still miss it with twenty million trials.

![Adjusting only the blank probability at two photons brings both scores inside the shaded experimental tolerance](threepowers.png)

## The open-set proof

Use a coherent input, two unused inputs in vacuum, and a passive three-way splitter. Output means $x,y,z$ sum to the fixed total. Define $F(x)=1/B(x)-1$ for the common blank response of [66Q](splitodds.md). With useful receivers, all three blank probabilities are strictly positive at positive powers. The three sole-mark probabilities are the product of these blanks times $F(x),F(y),F(z)$ respectively. For the fractions among sole marks to equal the power shares, $F(x)/x=F(y)/y$ must hold. Hold $y$ fixed inside the proposed open set and vary $x$ while $z$ compensates. Then $(1+kx)B(x)=1$ on an interval, impossible for any $k>0$ by the same entire-function argument as in 66Q. No efficiency assumption is needed for this part.

## A fixed setting with separate calibration

Now take $h=.25$ and means $h,2h,3h$. Write $B_j=B(jh)$, $H=B_1B_2B_3$, $P_j$ for the chance that port $j$ alone lights, $a=1/B_1-1$ and $D_j=P_j/j-P_1$ for $j=2,3$. These scores use all launches. Set $t=e^h$. The Poisson transform

$$
 G(x)=e^x B(x)=\sum b_n x^n/n!
$$

has nonnegative third derivative at nonnegative $x$. Integrating three times over increments in $[0,h]$ shows

$$
 t^3 B_3-3t^2 B_2+3tB_1-1\ge0
$$

since $b_0=1$. The calibration $1-b_1\ge .99$ implies $B_1\le1-.99h/t$, hence $a>.238$. If both scores vanished, we would have $B_j=1/(1+ja)$ and the left side would be

$$
 M(a)=\frac{t^3}{1+3a}-\frac{3t^2}{1+2a}+\frac{3t}{1+a}-1.
$$

This is decreasing for $a>0$. Indeed $-M'(a)/(3t)$ is a sum of $t^2/(1+3a)^2$ and $1/(1+a)^2$ minus $2t/(1+2a)^2$. The sum is at least twice the geometric mean, and $(1+a)(1+3a)<(1+2a)^2$. Exact rational bounds give $M(.238)<-.0044$.

For the quantitative version use $B_j-1/(1+ja)=-jB_j D_j/[(1+ja)H]$ and the vacuum lower bounds $B_j\ge t^{-j}$. Writing $\delta=\max(|D_2|,|D_3|)$ gives

$$
 0\le M(a)+t^6\left(\frac6{1+2a}+\frac3{1+3a}\right)\delta .
$$

The [rational check](threepowers-bounds.csv) encloses $t$ by its degree-15 series and twice the first omitted term. It proves **$\delta>.000169$** with no assumption on higher response probabilities beyond their range.

**If extra photons never reduce the chance of a mark**, $B_3\le w=1-.99(1-t^{-3})$. The direct expression $D_3=B_2[B_1(1-B_3)/3-(1-B_1)B_3]$ gives $D_3\ge t^{-2}[t^{-1}(1-w)/3-(1-t^{-1})w]>.01816$. This much stronger statement needs independent support for monotonicity.

## How the small bound can matter

Take $b_0=1,b_1=.01,b_2=.70$ and all higher blanks zero. This is a valid number-dependent bit. Its two scores are only +.000328 and −.000266. This counterexample was selected after varying the two-photon response to stress the bound. It is not a fitted prediction for a real detector.

| Response | $D_2$ | $D_3$ |
|---|---:|---:|
| Lights on any positive number | .009000 | .019704 |
| Lights on exactly one | −.008746 | −.021337 |
| Near match above | .000328 | −.000266 |
| Independent per-photon efficiency .5 | .004187 | .008746 |
| 66R at its own total of one | .000290 | .000388 |

The last two cases are outside the efficiency calibration. The balanced control has zero scores when compared to **equal** weights. During checking, applying 1:2:3 weights even at balance gave spurious offsets of −.07237 and −.09650. The script now computes the comparison from the actual means and asserts balance.

## Read all eight patterns

Record which of three latches lit, with the leftmost bit in each column name denoting port 1. Do not postselect. The sample scores are $1/j$ for port $j$ alone, −1 for port 1 alone and zero otherwise. The product law was checked against local photon-number sums through 27 in each arm to $10^{-10}$. Seeded trials are synthetic. At the primary setting, either absolute score above .0016 rejects proportionality. With 20 million independent launches and adverse error at most .0003 per score, the family false rejection probability is at most $4\exp[-2(20\,000\,000)(.0013)^2/1.5^2]$ by Hoeffding. The monotone lower bound gives miss probability below $\exp[-2(20\,000\,000)(.01816-.0019)^2/1.5^2]$. Both seeded scores of the near match remain below threshold. No such power follows for the unrestricted case.

Calibrate the input mode, power ratios, no-light baseline and one-photon response separately, and audit shared drift, recovery and missing launches. A dark event process would change $b_0$ and needs an explicit uncertainty budget or a new bound. These are tests of when one may read a splitter's weights from multiple receivers. No new single-photon mechanism follows.
