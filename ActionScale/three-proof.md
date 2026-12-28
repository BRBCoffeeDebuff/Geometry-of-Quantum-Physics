# 33P · A triangle of coherent states bounds two retained readings

[Physical explanation](three.md) · [Literature and protocol](three-protocol.md) · [Waveform and finite meters](onepeak-proof.md)

## A third preparation at no laboratory cost

Use real action coordinates and the positive-frequency convention of [33K](overlap-proof.md), with $\hbar=1$. Write $P$ for restriction to times before 0 by zero extension. Take the unit peak $b(t)=\sqrt{3/2}(1-|t|)_+$. Coherent states have
$$
\langle p|q\rangle=
\exp\left(-\|p-q\|^2/2+i(Jp,q)\right),
$$
in the phase convention where the vacuum overlap is positive. The actual inputs are $O=|0\rangle$ and $B=|h b\rangle$, with $h=.5$. Introduce a comparison state $A=|h P b\rangle$.

The actual measurement is one common positive operator valued measure $E_{xy}$ giving a retained early bin $x$ at time 0 and a later bin $y$ at time 1. The receiver may retain a quantum memory. Only the **early marginal** is required to be causal for arbitrary finite-energy coherent inputs. Every launch is kept. No register supplies the preparation label. In particular the early distribution of $A$ must be that of $B$.

The last conclusion needs care since the discontinuous label $Pb$ has infinite mean frequency. Approximate $Pb$ by waveforms that agree with $b$ through zero and ramp linearly to zero just afterward. Each inverse half derivative is a finite-energy field with unchanged past. Each normalized coherent ket tends in norm to the comparison ket by the overlap formula. Probabilities of bounded effects converge. Thus the equality extends to the **virtual** state without demanding it be played. This uses causality on a rich set of inputs, outside the two actual settings. A model imposing only two-state calibration or exact finite bandwidth cannot use this inference without additional justification.

Use the Gram matrix in the order $O,A,B$,
$$
G=\begin{pmatrix}1&r&s\\ r&1&z\\s&\bar z&1\end{pmatrix},
\quad r=e^{-h^2/4},\quad s=e^{-h^2/2},\quad
z=r e^{i h^2 d/2},\qquad d=(4\log2-1)/\pi .
$$
The real exponent follows from the two half norms being $1/2$. For the phase use $(JPb,b)=d/2$ from [33N](onepeak-proof.md). Equivalently the phase is the argument of the invariant product $\langle O|A\rangle\langle A|B\rangle\langle B|O\rangle$. It cannot be changed by rephasing the three kets. The normalized coherent-state overlap and quantum measurement law are assumed. This construction does not derive them from classical geometry.

## A finite inequality

Let $f(x),g(y)>0$ and $L$ be real with $f(x)g(y)>L^2$ for every bin. Define two scores
$$
S_0(x,y)=\frac{(1+L^2)(f+g)-4L^2}{fg-L^2},\qquad
S_1(x,y)=f+g .
$$
Every experiment just specified satisfies
$$
\boxed{\mathbb E_O S_0+\mathbb E_B S_1\ \ge\
C=2(r+s)+2L\,\operatorname{Im}z.}
$$
The receiver response can be discontinuous or nonlinear. No estimate of its derivative or variance is involved.

**Proof.** For each cell let $H_{xy,ij}=\langle i|E_{xy}|j\rangle$ for the three kets. Each $H_{xy}$ is positive and their sum is $G$, an instance of [Chefles et al. Theorem 3](three-protocol.md). Put
$$
D=\begin{pmatrix}f&-iL\\iL&g\end{pmatrix},\quad
u=\binom{1-iL}{1+iL},\quad
M_{xy}=\begin{pmatrix}S_0&-u^\dagger\\-u&D\end{pmatrix}.
$$
$D$ is positive definite. The identity $S_0=u^\dagger D^{-1}u$ proves positivity of $M_{xy}$ by completing the square. Sum the nonnegative quantities $\operatorname{tr}(M_{xy}H_{xy})$. The off-diagonal terms have constant coefficients and sum to $-C$. The diagonal terms sum to $\mathbb E_O S_0+\mathbb E_A f(x)+\mathbb E_B g(y)$. Causality replaces $\mathbb E_A f(x)$ by $\mathbb E_B f(x)$ to finish. The inequality is a sufficient test of incompatibility. Passing it says nothing about existence of a causal instrument.

At $L=0$ these are two weighted pairwise overlap bounds. In that case minimizing $\mathbb E_O(1/f)+\mathbb E_B f$ over positive functions of the early bin gives twice the early classical root affinity. The continuous optimal Gaussian weight is the square root of the vacuum-to-pulse likelihood ratio. Use that simple function evaluated at the two grid scores, including the saturated endpoints,
$$
f(x)=\exp(-m_1x/2+m_1^2/4),\quad
g(y)=\exp(-m_2y/2+m_2^2/4).
$$
Here $(m_1,m_2)=(\sqrt2 h R_1,2h R_2)$, with $R_1=.995808740164$, $R_2=.997030543748$ from [finite meters](onepeak-meter.csv). These are predetermined score parameters. Their choice does not assume any quantum probability density for the measured values.

## What the phase adds

For the alternative recorder use the full bivariate normal of 33N with means $(0,0)$ or $(m_1,m_2)$, unit marginal variances and correlation $\rho=.7061742528672$. Round to the nearest .25 on $[-3,3]$, clamp the tails, assign ties upward. The selected weight $L=1/8$ was taken from the [design scan](three-data.csv) before any physical observations. Minimum $fg$ is .11312, well above $L^2$. The [cell probabilities and scores](three-cells.csv) give
$$
\mu_0=1.82921614674,\quad \mu_1=1.82533553939,\quad
C=3.66037018279,\quad
\Delta=C-\mu_0-\mu_1=.00581849666 .
$$
Removing the phase while keeping every modulus unchanged gives slack $+.0107318$, so the test no longer separates the predictions. With $L=0$ the slack is $+.0043960$. At $L=.25$ the full phase still does not suffice with these weights. On the 13-level variant at $L=1/8$ the gap shrinks to .000435, and the sign variant loses it. At the held-out displacement .25 the 25-level gap is .0016965.

**A constructive check of the zero-phase control.** Replace the two half directions by two independent real modes $e_1,e_2$. Let $B$ have displacement $h b'$ with $b'=(e_1+e_2)/\sqrt2$ and $A$ have $h e_1/\sqrt2$. All three absolute overlaps are unchanged and the triangular phase vanishes. With further independent vacuum directions $n_1,n_2$ use
$$
u=R_1 e_1+\sqrt{1-R_1^2}\,n_1,\quad
v=R_2 b'+\beta\frac{u-(u,b')b'}{\sqrt{1-(u,b')^2}}
+\sqrt{1-R_2^2-\beta^2}\,n_2,\quad
\beta=\frac{\rho-R_2(u,b')}{\sqrt{1-(u,b')^2}}.
$$
Here $\beta=.00580525$ and the final radicand is positive. Both real quadratures commute. They have exactly the stated means, unit variances and correlation. The first uses only the early mode and private noise. This is a different field representation, with commuting half modes. It demonstrates that pairwise distances alone are insufficient in this comparison. It is not a rephasing of the original states.

**Broken controls.** Two independent copies allow each sharp meter on its own. Factorizing the two marginals then gives a gap .007008 against the one-copy inequality, which is inapplicable to those inputs. Repeating an early measurement later on the same copy or erasing both records respects the bound. [Control table](three-controls.csv). These controls also show why two sets of separate experimental shots cannot replace the joint table.

## Statistical cost and calibration

The two observed score means estimate opposite sides of a *lower* bound. For a fully specified prospective test, randomize each launch independently with equal probabilities of vacuum and pulse. Fix all bin definitions, missing-output assignments, weights and stopping rules first. Define the single-launch statistic
$$
Y=2(S_j-\mu_j)
$$
when setting $j$ was sent. Here $\mu_j$ are the fixed design means above, not estimates. The ideal classical mean is zero. The quantum mean is at least $\Delta$.

Allow a total variation distance at most $\eta=.1\Delta/(\operatorname{range}S_0+\operatorname{range}S_1)=4.0800\times10^{-5}$ per conditional table from its modeled distribution. This suffices for an absolute .00058185 mean allowance. All preparation and calibration errors together must fit the assumption. For coherent-label error alone, a displacement error of norm at most $\sqrt{-\log(1-\eta^2)}$ suffices by pure-state trace distance. This is a conservative condition in square-root $\hbar$ units. It does not handle arbitrary setting leakage or detector drift automatically.

**Two designs, no observed data.** A fixed midpoint comparison of the average $Y$ to $\Delta/2$ needs 122,638,943 launches by the one-sided Hoeffding bound using width 16.986 and margin $.4\Delta$ (unrounded values in the [table](three-test.csv)). A more efficient product test uses
$$
F=1+.001(.9\Delta-Y).
$$
All factors exceed .985. Under the quantum model their expectation is at most one, including the allowance. For independent shots the product therefore has expectation at most one. Reject the causal quantum model if $\sum\log F\ge\log100$. Its false-rejection probability is at most .01 by Markov's inequality. A conditional expectation bound on every shot would also suffice.

For the classical alternative, the average reciprocal factor is at most
$$
U=\tfrac12\sum_{j=0,1}
\left[\sum_{x,y}p_j(x,y)F_j(x,y)^{-1}
+\eta\operatorname{range}(F_j^{-1})\right].
$$
The total-variation allowance here controls the complete table. A bound on just its mean cannot be substituted. For independent trials the probability of missing the rejection threshold is at most $100 U^N$. The modeled $U=.9999975968131$ gives $N=3,832,549$ by this calculation. Round up to **3,840,000** launches. At that fixed horizon a result below threshold rejects the specified classical recorder at at most .01 risk under its assumptions. Both hypotheses might fail. These finite-sample bounds are elementary instances of [betting methods](three-protocol.md). The factor size was chosen in a six-value theoretical scan. The .003 case loses this power guarantee. Use one fixed design prospectively. Do not multiply evidence from variant tests on the same data.

These are conditional sufficient counts. The change from 33O combines a different score, different systematic allowances and a different concentration argument. No efficiency ratio for an actual instrument is inferred. The earlier pair of linear Gaussian readings has a lower sampling cost with stronger assumptions.

## Independent checks

[Solver](three.py) integrates conditional normals by fixed Legendre quadrature and in reverse order with adaptive integration including infinite tails. The first method cuts one standard normal variable at raw values ±12, losing less than $10^{-26}$ for these inputs. Final absolute table errors are below $10^{-6}$, and reproduced 25-level marginals agree with [33O](bins-distributions.csv). The 8-node approximations fail on some cells. [Resolution](three-grid.csv). Positivity is analytic. Direct diagonalization checks every cell to $10^{-9}$. The [random dilation check](three-random.csv) uses seed 3316001 and preserves the three different diagonal laws when early causality is not imposed. The direct sum of cell traces agrees with the three-input formula. This tests the signs and normalization, not the causal inference. The conditional power calculation uses floating-point probabilities. The rounded-up design has slack relative to numerical precision, without interval certification.
