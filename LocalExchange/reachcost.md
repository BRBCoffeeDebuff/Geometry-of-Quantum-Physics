# 85K · How travel time changes the reference budget

[Index](README.md) · [Prior work and test design](reachcost-protocol.md) · [Program](reachcost.py) · [Data](reachcost-data.csv) · [Checks](reachcost-checks.csv) · [Combiner](reachcost-control.csv) · [Nonlocal](reachcost-broken.csv) · [Replay](README.md#replay)

There are two ways to recognize a wave spread over a long line of receivers. Let neighboring signals mix for a while, or supply a reference beam at many places and compare local reports later. A simple estimate tells us how those resources trade against each other.

**At fixed positive background per site, doubling the available mixing time can roughly halve the number of reference photons needed for an appreciable contrast**, in the regime of many remaining groups. This is a scaling statement. The constants depend on the background and the desired performance. The line and couplings are physical assumptions. No path taken by an individual photon was inferred.

![Longer mixing helps a count-only apparatus and cuts the reference requirement at roughly fixed phase comparison performance](reachcost.png)

## Precise statement

Take the three preparations, uniform thermal loss and site spacing of [85J](depthrows.md). The returned signal evolves passively for time at most $t$ by a possibly time-dependent one-particle Hamiltonian $H$ in angular-frequency units. It is Hermitian tridiagonal, with $|H_{j,j+1}|\le g$. Onsite terms may be arbitrary integrable real functions. Mixing adds no noise or loss. Afterward use local measurements with an independent reference of total mean photon number at most $B$, respecting each local total number as in [85H](occupiedrefs.md). Allow later classical comparison. The propagation period is separate from reference preparation and communication.

Let $\tau=gt$, $h=\min(1,(1+\tau)/n)$ for $n\ge2$. For $0<\mu\le L$ and $\tau\ge\pi$ the optimal alarm difference between a known uniform wave and either a uniform random site or a blank has order

$$
 \boxed{\quad D^*\asymp_L \eta\min\left(1,\sqrt{h/\mu}+B h/\mu\right).\quad}
$$

The two comparisons may choose different decisions. The symbol means upper and lower factors depending only on the fixed upper noise limit $L$. The lower estimate uses controllable neighbor links. The upper estimate works for every allowed generator, even if fixed. The restriction $\tau\ge\pi$ allows at least one full parallel mixing step in the construction. The upper estimate still holds for shorter times, and [85I](threemessages.md) covers no travel. At zero background direct counting after at least one step already gives contrast of order $\eta$.

## Why small tails cannot replace a long journey

Write $X=\operatorname{diag}(1,\dots,n)$ in site spacings. The Hermitian velocity $i[H,X]$ has norm at most $2g$ by its row and column sums. Integrating the Heisenberg derivative gives $\|[X,U]\|\le2\tau$. Thus the normalized row $a_l=U_{jl}$ of any output satisfies

$$
 \sum_l(l-j)^2|a_l|^2\le(2\tau)^2 .
$$

Unlike finite circuit layers this allows arbitrarily small amplitudes at distant sites. For $s=2\tau>0$, weighted Cauchy–Schwarz gives

$$
 \left(\sum_l |a_l|\right)^2
 \le\left(\sum_l(1+(l-j)^2/s^2)|a_l|^2\right)
 \sum_l\frac1{1+(l-j)^2/s^2}
 \le 2(1+\pi s).
$$

Bound each one-sided tail of the last sum by the integral from zero. This is a loose discrete [Carlson-type estimate](reachcost-protocol.md). Every output intensity weight of a uniform incident wave is consequently at most
$A=\min(1,2(1+2\pi\tau)/n)$. At $\tau=0$ the exact value is $1/n$.

Dephase the wave after propagation as a comparison state. Its probability weights $p_j$ have $\max p_j\le A$. Its count likelihood relative to a blank is linear in $p$ by [85F](warmfront.md). Against either a blank or a uniform lottery the count contrast is at most $\eta\sqrt{A/(\mu(1+\mu))}/2$ since $\sum p_j^2\le A$ and $\sum (p_j-1/n)^2\le A$. Both comparison states are diagonal so a reference does not improve their discrimination. By [85H](occupiedrefs.md) restoring the coherences changes an allowed event by at most $\eta AB/\mu$. The common thermal part also bounds any contrast by $\eta/(1+\mu)$. Combining proves the upper estimate.

## Attainability

Choose $b=\min(n,2\lfloor\tau/\pi\rfloor)$, $k=\lfloor n/b\rfloor$, $f=kb/n\ge1/2$. Here $b/n$ is within absolute factors of $h$. Concentrate each complete group by [85J](depthrows.md), ignoring the last incomplete group. Each parallel rotation through angle $\theta\le\pi/2$ can use an off-diagonal imaginary coupling of magnitude
$2g\theta\sin^2(gu)/\pi$ for $0\le u\le\pi/g$. The area is $\theta$ and the maximum is at most $g$. A full group of odd size greater than one occurs here only when the whole line fits. It too fits in the available number of layers. Keep one bright mode per complete group.

**Counts.** In the retained $k$ modes the incident wave component has weight $f$ and a random site has weight $k/n=f/b$. Conditioned on retention, their counts agree because both give uniform diagonals. Signals outside look like blanks in this marginal. The best count contrast here is $f(1-1/b)D_k$ against the lottery and $fD_k$ against a blank, where $D_k$ is the uniform $k$-mode contrast of 85F. If $k\mu\le1$, the silence event gives $\eta/(1+\mu)^{k+1}\ge e^{-2}\eta$. Otherwise the same fourth-moment argument with $k$ equal weights gives

$$
 D_k\ge\frac{\eta}{2\sqrt{k v}}\left(3+\frac6k+\frac1{kv}\right)^{-1/2},
 \qquad v=\mu(1+\mu).
$$

This supplies the square-root term including saturation.

**Reference light.** For $k\ge2$ use [85I](threemessages.md) on the retained modes. Flip a fair coin. On one branch use the aligned sign rule, on the other randomize relative phases and complement that decision. Any diagonal input then produces alarm probability exactly one half. On the uniform wave the increase is $f/2$ times the contrast of 85I for $k$ modes. This gives order $\eta\min(1,B/(1+k\mu))$. When $k=1$ or $k\mu\le1$ the counts already give order $\eta$. Otherwise taking the better of the two simple strategies gives the claimed combined order. This argument charges all reference light, including trials using randomized phases.

## Checks and attempted failure

Run **reachcost.py** per the index. [Direct propagation](reachcost-checks.csv) compares a high-accuracy adaptive eighth-order solver on the full unitary with midpoint exponentials. In the held-out 31-site time-dependent case at $\tau=4$ the matrix discrepancy fell from .04491 at 16 steps to .0006985 at 128, consistent with second order. This is a convergence check, not eight-digit agreement on this time-varying control. Constant generators agree to $10^{-8}$. The [smooth combining pulses](reachcost-control.csv) have integrated rotation angles known independently and pass the $10^{-8}$ checks through 32 sites. Small signed residuals represent numerical error. [Nonlocal control](reachcost-broken.csv) connects a central site to all others with individually weak couplings. On 128 sites it collects the whole wave by $\tau=1.4823$, above the .16115 local bound. The velocity norm assumption fails for these long links.

The [finite table](reachcost-data.csv) reports **achieved** contrasts against the lottery and the conservative ceiling. With 8,192 sites grouped by eight, $\eta=.6,\mu=.25,\tau=4\pi$, counting the retained ports gives .01170 and comparing signs with 257 mean reference photons gives .03217. The ceiling .48 is loose. At the same time on 64 sites, count only the eight bright modes. The event of at least three photons has probability .46716 on the wave and .34032 on the lottery. This restricted decision sacrifices some information relative to keeping all counts.

Use the 64-site setting as one primary comparison. With 50,000 independent shots per arm the two-sided .001 Hoeffding margin is .01233 on the predicted .12684 difference. Independently measure the full transfer matrix including stray links, arrival phases, cumulative loss, thermal covariance and counter errors. Use the resulting probability interval plus this margin for rejection. Keep silent and delayed trials. The comparison tests a specific linear apparatus. It cannot show that the time to produce a common record is $4\pi/g$. Even after the pulses, the readings still have to meet.
