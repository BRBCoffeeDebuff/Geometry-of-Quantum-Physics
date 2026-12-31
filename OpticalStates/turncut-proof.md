# A finite inequality for the early classical weight

[Reader](turncut.md) · [Protocol](turncut-protocol.md) · [Checks](turncut-check.md)

Use the [50E conditional model](separatecut-proof.md) and denote the early classical weight by $c$. On each launch one of the following input and local measurement combinations is selected. All probabilities are unconditional on detection and on the hidden branch.

## Events for a given origin

Use three directions $\theta_i=a+2\pi i/3$ for $i=0,1,2$. For each $i$ put $j=i+1$ and $k=i+2$ modulo three. Settings refer to the ordered list assigned to the three sites.

| Settings | Change from $D=(0,1,2)$ | Scored signs | Coefficient |
|---|---|---|---|
| $D$ | none | all six nonunanimous | $1$ in $U_a$ |
| $T_i$ | swap entries $i,j$ | four with $s_i\ne s_k$ | $2/3$ in $U_a$ |
| $M_i$ | replace entry $i$ by $j$ | two unanimous | $1/3$ in $L_a$ |

For each scored sign use the input pointing opposite its ideal [effect vector](allcuts-proof.md). Each row contributes a sum of rates at these separately specified inputs. The first two rows have six possible effect directions $n$, a hexagon at $a+\ell\pi/3$, and zero ideal scored rates. In the third row the unanimous all-plus effect for $i=0$ has scalar $16/128$ and planar coefficient $e^{ia}(-15+2\sqrt3\,\mathrm i)/128$ in complex notation. Cycle the sites to rotate it by $120^\circ$ per step and reverse it for all-minus. Each ideal mixed rate is $P=(16-\sqrt{237})/128$. No observed rate is set to zero by definition.

## A conditional inequality

For fixed $\lambda$ let $d_s$ be the probability of unanimity with sign $s$ at $D$, $e=1-d_+-d_-$ and $f_{i,s}$ the corresponding unanimity probability at $M_i$. Put $b_{i,s}=\Pr_{T_i}(s_i=-s,s_k=s)$, $b_i=\sum_s b_{i,s}$. Then
$$f_{i,s}\ge d_s-b_{i,s}.$$
Indeed at $M_i$ the unchanged $j,k$ pair has probability at least $d_s$ of both giving $s$, by its marginal at $D$. Its intersection with $s_i=-s$ costs at most the $i,k$ marginal at $T_i$. Each comparison uses the very same question at each of the two retained sites.

Write $u_{i,s}$ for the tested input at $M_i$. Since $\sum_i u_{i,s}=0$ and $0\le 1+h\cdot u_{i,s}\le2$, the conditional contribution per unit $\mu$ to $L_a$ obeys
$$\ell_a=\tfrac13\sum_{i,s}(1+h\cdot u_{i,s})f_{i,s}
\ge 1-e-\tfrac23\sum_i b_i.$$
With $\kappa_a=1-\max_n h\cdot n$ over the hexagon at this origin, the corresponding contribution to $U_a$ satisfies
$$v_a\ge \kappa_a\left(e+\tfrac23\sum_i b_i\right).$$

## Cover the disk

Choose $a=0,\pi/6$ and put $K=2(1-\cos(\pi/12))$. Then $\kappa_0+\kappa_{\pi/6}\ge K$. Indeed the two maximizing vertices are at least $30^\circ$ apart, so the norm of their sum is at most $2\cos(\pi/12)$. Thus $\sum_a\alpha_a\ge1$ with $\alpha_a=\min(1,\kappa_a/K)$. This is also true for $h=0$.

Multiply the conditional inequality by $\alpha_a$. Since $\ell_a\ge0$ we have $\alpha_a\le \ell_a+v_a/K$. Add both orientations, integrate and include the remaining nonnegative contributions to obtain
$$\boxed{c\le W=\sum_{a=0,\pi/6}(L_a+U_a/K)}.$$
The ideal value is $4P=(16-\sqrt{237})/32=0.0189123651\ldots$, strictly below the feasible [central value](trinecut-proof.md) of $1/16$. This is an upper bound for the finite test. Optimality and zero classical weight for this **finite** list have not been proved. The [continuum theorem](separatecut-proof.md) uses more settings.

Changing a dial calibration at one reader in a manner depending on another reader's setting can spoil conditional marginal consistency. Fixed local response errors are covered by the inequality. Preparation errors in the trusted inputs require separate control.
