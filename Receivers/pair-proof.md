# 32A · Subdivision, random addressing and the price of a path label

[Reader's explanation](pair.md) · [Sources and protocol](pair-protocol.md) · [Implementation](pair.py)

## Subdivision of a classical dose

At fixed classical exposure $x\ge0$ in units of a reference energy let $S(x)$ be silence probability, $S(0)=1$. Assume (i) the same response function for each cell, depending only on its total local dose, (ii) independence conditional on those doses, (iii) dividing any dose among any cells and taking the logical OR preserves the full-device response. Then $S(x+y)=S(x)S(y)$. If $S$ vanishes anywhere positive, repeated subdivision and monotonicity imply it vanishes everywhere positive. Otherwise $-\log S$ is nonnegative and additive. Monotonicity extends the rational solution to real inputs, giving $S(x)=\exp(-\gamma x)$ with $\gamma\ge0$. This familiar result includes a blind device. At one fixed finite dose no nontrivial finite $\gamma$ gives a certain report. Independent clusters triggered at Poisson times with two marks per cluster have this same silence. The count law is undetermined.

Even all equal binary splits alone allow $S(x)=\exp[-x(1+.05\sin(2\pi\log_2 x))]$ for $x>0$. It decreases because the derivative of the exponent's magnitude is bounded below by $1-.05(1+2\pi/\log 2)>0$. Its exponent doubles under $x\mapsto 2x$, but the ratio to $x$ varies. A derivative at zero would remove this freedom. A shared random threshold at integrated exposure has $S(x)=(1-x)_+$ and preserves every way of adding exposure before the comparison. Independent threshold cells give $(1-x/m)_+^m$ at $m$ equal pieces, tending to exponential silence. [Checks](pair-split.csv). We therefore test a different, directly stated premise.

## Random pairs

For each launch with $m\ge2$ receivers, sample an ordered pair $i\ne j$ uniformly and independently of all potential responses. Write $a_i$ for receiver $i$'s bit in the first role, $b_i$ for its bit in the second. The observed pair is $(a_i,b_j)$. No dependence on the other address is permitted. All classical random seeds, past records or common noise can enter the table before assignment. Equal effective inputs with no path clue mean $a_i=b_i$. Distinct roles allow a change. Its cost is

$$
e=E[h/m],\qquad h=\sum_i {\bf1}_{a_i\ne b_i}.
$$

Only $Z=\Pr(00)$, $C=\Pr(11)$ and $S=1-Z-C$ for exactly one report are needed. Here $S$ has a new meaning confined to the pair test. All three are unconditional. A hidden change is a property of the model's coupling of potential answers. If only those two observable probabilities are specified, the minimum over such models is

$$
\boxed{e_{\min}=\max\left(\{0\}\cup
 \left\{1-m\left(\frac Cj+\frac Z{m-1-j}\right):1\le j\le m-2\right\}\right).}
$$

The minimum also applies to the symmetric target with either orientation of one report equally likely and the same distribution at each ordered address pair. Extra asymmetric constraints can raise the minimum. For two stations the displayed index set is empty. In the large-array limit the discrete minimum of $m(C/j+Z/(m-1-j))$ tends to $(\sqrt C+\sqrt Z)^2$ by minimizing over $j/(m-1)$ and taking endpoint limits when necessary.

### No changes

For a table with $k$ ones, direct pair sampling gives

$$
(Z_k,C_k)=\frac{((m-k)(m-k-1),k(k-1))}{m(m-1)}.
$$

The possible observations are exactly the convex hull of these points, by choosing $k$ and a random permutation. This is finite exchangeability as in the [earlier bounds](pair-protocol.md). Within $Z,C\ge0$, $Z+C\le1$, the additional sides are
$$
m[(m-1-j)C+j Z]\ge j(m-1-j),\qquad 1\le j\le m-2.
$$
Subtracting right from left at vertex $k$ gives $(k-j)(k-j-1)\ge0$. Equality joins consecutive vertices, with the two axes and the top edge completing the polygon. Also $S_k=2k(m-k)/(m(m-1))$ peaks at
$B=2\lfloor m/2\rfloor\lceil m/2\rceil/[m(m-1)]$.

### Can a few changes in each table be cheaper?

Fix a two-role table. Let $x,y$ count stations giving 11 and 00 in the two potential roles, $l,t$ count 10 and 01, $h=l+t$, $r=x+y=m-h$. In the following calculation $C,Z$ refer to this table's route average. Counting distinct pairs gives
$$
m(m-1)C=x(x+h-1)+lt,\quad m(m-1)Z=y(y+h-1)+lt .
$$
For $r>0$ put $u=mx/r$. Direct substitution gives
$$
m[(m-1-j)C+jZ]-\frac rm j(m-1-j)
=\frac rm (u-j)(u-j-1)+\frac{hxy}{r}+lt .
$$
If $h=0$, $x=0$ or $y=0$, $u$ is an integer and the right side is nonnegative. Otherwise the quadratic term is at worst $-1/4$, while $hxy/r\ge(r-1)/r\ge1/2$. If $r=0$ the desired inequality is automatic. Averaging proves every lower bound in the box.

Conversely set $e$ to that maximum. Each lower bound is at most $1-C-Z=S$, so if $e<1$ the point $(Z,C)/(1-e)$ satisfies the polygon's top constraint as well as all its sides. Use an unchanged table for this rescaled point with probability $1-e$. On the remaining fraction use a fair mixture of two tables where every station fires in exactly the same one of the two roles. These have $h=m$ and give $(0,0)$ in the $(Z,C)$ plane. For $e=1$ only the latter is needed. This proves sharpness. The same construction gives the sharp score-only bound $e\ge[(S-B)/(1-B)]_+$ for $m>2$ by maximizing $S$ on the rescaled polygon. For $m=2$, $B=1$ gives no constraint.

The interval $0\le e\le1$ is dimensionless. A statement about $e$ requires a hidden model, and observed equal marginals do not provide an upper bound. Even a fully classical wave can carry a label. The results neither require nor establish superluminal signalling.

## How to run and interpret the test

Use an event-ready optical source in one input of a balanced splitter, vacuum in the other. Route the outputs through equalized channels to distinct stations. Use a fixed common 10 ns gate per herald as an illustrative unit, wide enough for calibrated transit and jitter. Both bits in that gate constitute a coincidence without adjusting a window afterward. Record local timestamps, unused stations, missed heralded trials, dark events and readiness. Predetermine the repetition period from measured recovery and afterpulsing. An unready trial remains in the denominator. Measure the herald-conditioned input number distribution, including higher tails, independently of this array. Calibrate optical losses, active switching, detector efficiencies, dark probability per gate, time, phase, spectrum and polarization for every route. Check that unused ports neither leak light nor announce the partner. Supply no address signal to the station. A local phase or a distinguishable empty input can defeat the equal-field assumption. Equality of finite calibration data cannot certify it against arbitrary hidden responses.

For the specified quantum mixture write $F(s)=.02+.97s+.01s^2$. Each photon goes into one arm with probability one half and is sensed there with probability $\eta=.80$ including transmission. Dark probability $r_d=.0001$ is independent per ready gate. With standard vacuum splitting and on/off detection,

$$
Z=(1-r_d)^2 F(1-\eta),\quad V=(1-r_d)F(1-\eta/2),\quad
P_{10}=P_{01}=V-Z,\quad C=1-2V+Z .
$$

$V$ is the probability either specified station is quiet. The unused stations see only background under these assumptions. $F(s)=\exp(.99(s-1))$ instead gives the same-mean coherent comparator. The unlabelled table test needs neither $F$ nor a detector response curve. The source prediction uses both. No choice of receiver changes the ideal partner's marginal. Test dependence of the full local records on the other address including dark, missed and early records before interpreting coincidences. A dependence can signal path leakage or a change of preparation. There are no simulated timestamp distributions or spacelike-separation claims in this study.

Under the reference, $Z=.214357122144$, $C=.003278242144$, $S=.782364635712$. For four stations the active facet has $j=1$. Thus $e_{\min}=1-4C-2Z=.558172787136$. The optimal label-free part uses two active receivers with conditional probability $6C/(1-e)=.0445184$ and one otherwise. With just three stations the same bound from singles and from all records is .34709. Four stations buy information from separating misses and doubles even though their maximum disagreement stays at two thirds.

**One confirmatory score.** For 16,384 independent trials reject the no-change table at $\widehat S>.70$. With combined bias .010, Hoeffding gives false rejection at most $\exp[-2n(.70-.010-2/3)^2]=1.79\,10^{-8}$ rounded up. The miss bound under the specified source is $\exp[-2n(.782364635712-.70-.010)^2]<3.01\,10^{-75}$. Monitor routing frequencies and independence. Total variation error in route probabilities at fixed table adds at most that error to $S$. A fraction of arm-sensitive launches, cross-talk, source dependence or timing losses need separate bounds or inclusion in the bias. If those bounds are unavailable the physical inference is conditional. The labelled imitation is an explicit alternative that also exceeds the cutoff. All values of $e_{\min}$ quoted above concern exact population probabilities. For inference use simultaneous upper confidence bounds on $Z,C$ including calibration errors in the boxed formula, before maximizing across its sides.

**Cross-checks.** [Tables](pair-data.csv) enumerate every ordered pair on each of $4^m$ hidden two-role tables up to $m=6$. A linear program minimizes the cost over mixtures without using the polygon. The [large-array limit](pair-models.csv) is checked through 1,024 stations. [Raw simulated counts](pair-test.csv) use photon routing and loss, or explicit random binary tables. The [ordered pair records](pair-routes.csv) and [local partner checks](pair-local.csv) keep all gates. The 16 aggregate cell counts and 96 local counts conditional on route sizes all fell within Bonferroni 99% simultaneous binomial prediction ranges. Only the primary source and score enter the decision. [Precision](pair-design.csv) · [Plot values](pair-curves.csv).

**What changed.** Three detector premises dropped out of the classical ceiling. A common table and a choice of addresses independent of it took their place. There are $m$ latent bits per launch with no tag and $2m$ with one. The shortest quantum prediction is the generating function above. The table geometry organizes the failure of a local account of identical waves, leaving photon preparation and individual payment unresolved.
