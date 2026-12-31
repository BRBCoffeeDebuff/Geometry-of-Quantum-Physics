# 63W · How a 40% error can escape a precise delay test

[Index](README.md) · [Prior work and test design](limitsplit-protocol.md) · [Program](limitsplit.py) · [Data](limitsplit-data.csv) · [Refinement](limitsplit-steps.csv) · [Counterexample](limitsplit-pairs.csv) · [Replay](README.md#replay)

There is a large gap between an exact proof and a finite precision test. A proposed meter can agree with conservation through one fixed delay to **arbitrarily high precision per unit energy for every input**, yet assign two close colors together 40% more cost than their separate sum. It can even respect the observer symmetry exactly.

The simpler experimental question is to compare the two colors separately and together. The catch is the ability to prepare those closely spaced inputs reliably.

![The best guaranteed error occurs at a finite depth. A neighboring-color coupling can vanish from a fixed-delay comparison but persist in a direct test](limitsplit.png)

## A finite guarantee

Use [63V's assumptions and units](onepath.md) with one change. At a specified delay the absolute error in conservation of cost on any tested input $f$ is at most $\epsilon\|f\|^2$, including every relevant descendant. Let $u,v$ have disjoint bands with plus-arm fractions $p\ge P>Q\ge q$ respectively, and define $E=\|u\|^2+\|v\|^2$. Set
$$
 \rho=\sqrt{PQ}+\sqrt{(1-P)(1-Q)}<1.
$$
For every available depth $n$,
$$
 |C(u+v)-C(u)-C(v)|
 \le 2n\epsilon E+4L_K\|u\|\|v\|\rho^n. \tag{1}
$$
The units of $L_K,\epsilon$ are cost per energy. The bound concerns additivity on those two bands only.

**Proof.** Summed energy is preserved at each level by the field algebra. On each of the three trees the accumulated absolute error is bounded by $n\epsilon$ times the corresponding initial energy. Disjoint support gives $\|u+v\|^2=E$, hence the first term. The [leaf estimate](onepath.md) gives the second with $\sum_j\sqrt{U_j V_j}$ in place of $\rho^n$.

For a path with $k$ plus signs use the positive weight
$$
 h_j=(Q/P)^{k/2}[(1-Q)/(1-P)]^{(n-k)/2}.
$$
For a single frequency with plus fraction $p\ge P$, its weighted sum over paths is
$[p\sqrt{Q/P}+(1-p)\sqrt{(1-Q)/(1-P)}]^n\le\rho^n$
because the bracket decreases with $p$. Integrate over the first input. The reciprocal weights give the same upper bound for the second input by the opposite monotonicity. Cauchy–Schwarz on $\sqrt{U_j h_j}$ and $\sqrt{V_j/h_j}$ proves the claim. Endpoints follow by moving $P,Q$ into the interior with a smaller gap and taking limits. Single-frequency distributions at $P,Q$ attain the affinity bound as an ideal limit. The whole inequality (1) need not be sharp.

For fixed $\rho<1$ and decreasing $\epsilon$ in fixed units the optimum depth grows logarithmically. At fixed error the guarantee eventually deteriorates. This concerns the bound, not a claim that deeper devices always perform worse. Rescaling the delay using boost symmetry changes the allowance. Deriving a delay $a\tau$ from the original one gives $a\epsilon$ per unit energy since $\|D_a f\|^2=a\|f\|^2$.

| Two bands, unit energy split equally | Best depth through 4,096 | Bound at that depth |
|---|---:|---:|
| Wide separation | 12 | 0.00261 |
| 63V separated | 70 | 0.01577 |
| 63V close | 4,096 | 1.57425 |

Here $L_K=2$ and $\epsilon=10^{-4}$ are illustrative assumptions on the proposed meter. The close case gives little assurance. Even the wide case uses a premise on faint descendants. A depth $n$ network with all exits resolved can require $2^n$ paths.

## A uniform inference fails

In units of action take $r>1$ and $\lambda=0.8$. Write
$$
 A(f)=\int |f|^2d\log\omega,\qquad
 C_r(f)=A(f)+\lambda\int |f(\omega)f(r\omega)|d\log\omega .
$$
The cross term before multiplying by $\lambda$ is bounded by $A(f)$ by Cauchy–Schwarz and invariance of log measure under dilation. The costs share exact time-shift and boost invariance. Expanding a difference of products and bounding the two terms in the same way gives 63V's stability estimate with $(1+\lambda)/\min K$, independently of $r$.

For a delay $\tau$ the split replaces the cross integrand by itself times
$$
 h(\omega)=|\cos x\cos(rx)|+|\sin x\sin(rx)|,\qquad x=\omega\tau/2.
$$
This is an inner product of two unit vectors in the first quadrant. Taking absolute values componentwise contracts distance. Thus $0\le1-h\le\min(1,(r-1)^2 x^2/2)\le (r-1)x$. By Cauchy–Schwarz in **ordinary** frequency the single-stage deficit is bounded by
$$
 0\le C_r(f)-\sum_\pm C_r(m_\pm f)
 \le \frac{\lambda(r-1)\tau}{2\sqrt r}\|f\|^2. \tag{2}
$$
For every chosen precision at fixed delay, some $r>1$ passes universally. In particular $r=1.0001,\tau=1$ gives an upper bound below $4\times10^{-5}$ per unit energy.

Now take a nonzero rectangle $u$ narrower in log frequency than $\log r$ and its translate $v=D_r u$. They have equal action. Each alone has zero cross term. Together the cross integral equals $A(u)$. Therefore
$$
 C_r(u+v)/A(u+v)=1.4,\qquad C_r(u)/A(u)=1 .
$$
No multiple of action can approximate both to better than 0.2 per unit action. These rectangles can stay near unit frequency, so conversion from energy to action units on **those inputs** is benign. As $r\downarrow1$ the example requires narrower inputs. For each fixed $f$, continuity of translations in log-frequency $L^2$ actually gives $C_r(f)\to1.8 A(f)$. This is a failure of uniform recovery. Equation (2) gives no such counterexample for error controlled per action on the entire half-line or for an unlimited set of delays with a common energy tolerance.

## Independent checks and apparatus

Run **python3 -B limitsplit.py**. The [depth table](limitsplit-data.csv) samples the full search. [Binomial quadrature](limitsplit-steps.csv) checks interval mixtures and the endpoint equality to the stated tolerances. [Paired rectangles](limitsplit-pairs.csv) compare individual complex paths through eight stages at 64 mesh cells with the integrated factor $h^n$. Refinement to 4,096 cells passes $10^{-8}$. The systematic model difference dominates that tolerance for the direct test. At $r=1.0001$ the unit-delay deficit of about $5\times10^{-10}$ is tiny and is computed by subtraction. An alternative delay $2\pi\times5000$ increases it to 0.32246. It sweeps the centers nearly to opposite exits.

Measure costs on the two calibrated rectangular pulses separately and together, holding the component amplitudes fixed. Use the [planned bandwidths](limitsplit-protocol.md), independently verify spectral leakage and source power, and control drift, simultaneous illumination response and sensor saturation. Normalize to the combined incident action. Ordinary optics gives discrepancy zero, the alternative 0.40. Even three bounded errors of 0.01 each cannot move the ordinary result across the 0.05 cutoff. This is a precision requirement on totals. It presumes an independently specified cost readout. The narrowest width is about $2.5\times10^{-5}$ in these frequency units, requiring preparation and observation times of order its reciprocal or longer. A test at one spacing does not exclude coupling at much closer spacings.

The exact explanation survives, but finite tests at one delay have a genuine blind spot. The extra cross term was a diagnostic, with no reason to add it to the physical model.
