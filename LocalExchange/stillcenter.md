# 74P · A fixed center orders every branch in one time unit

[Index](README.md) · [Prior work and test design](stillcenter-protocol.md) · [Program](stillcenter.py) · [Data](stillcenter-data.csv) · [Solver checks](stillcenter-checks.csv) · [Controls](stillcenter-controls.csv) · [Margins](stillcenter-resolution.csv) · [Moving cases](stillcenter-sweep.csv) · [Integer proof](checks/stillcenter_sign.py) · [Trials](stillcenter-trials.csv) · [Replay](README.md#replay)

**For the label alone we can remove the sweep.** Hold the center at its starting frequency, connect it equally to the branches for one unit of time and compare the amounts at the end. The branch with the lowest frequency gets the largest amount. This works for any finite number of branches and includes the effect they have on the center.

Here is the cost. In the 70/30 example about **85% stays at the center**. The two deposits are often nearly equal. A device that writes down the larger one needs a separate physical comparison. It still needs a source if it is to deliver a whole unit.

![For the short moving sweep the sign can be wrong on both sides of the tie. With the center held fixed the sign changes exactly at the tie. The vertical scales differ.](stillcenter.png)

**Worked example.** With $p=.70$ and $x=.35$ the two detunings are $1/3$ and $13/19$. The first port gets .074046 of incident action and the second .070956. Their difference of .003090 has the correct sign. At $x=.70$ they agree exactly. On a 65,536-point grid, an uncertainty of .0001 on each reading makes 3.85% of input comparisons unresolved. An uncertainty of .001 makes 38.7% unresolved. The uncertainty is relative to the incident action.

## Why the simpler pulse works

A branch adds up contributions emitted by the center at different times. The farther apart the two frequencies, the more those contributions point in different directions. We need two conditions for that argument. The center must stay on the same side of every branch frequency even while it exchanges action with them. And none of the relative angles may wrap far enough to reverse the comparison. A short static interaction gives both conditions.

Use the original frequency unit for time, so the numbers below are dimensionless. For $m\ge2$, set $a=-.2$, $b=.4/\sqrt m$ and $0\le d_j\le1$. Start with unit amplitude at the center and zero elsewhere. Until time 1 evolve
$$
 i\dot u=a u+b\sum_j v_j,\qquad i\dot v_j=d_j v_j+b u .
$$
Constant phases on the links can be removed by rephasing the branches. This is the [known one-excitation star](stillcenter-protocol.md). With the original rotor force on the forward leg, the [torque identity](../PhaseRouting/FollowUp/audit.md#what-the-hamiltonian-actually-conserves) again gives the normalized changes $q_j=|v_j(1)|^2$. No phase-dependent inverse is applied. Turning the links on and off is an external control with a possible energy cost. Energy conservation below applies only between the switches.

**Exact result.** For every $d_i<d_j$,
$$
 \frac{.84 b^2}{6}\big(\cos(.2+d_i)-\cos(.2+d_j)\big)
 \ \le q_i-q_j\ \le
 \frac{b^2}{6}(d_j-d_i)\left(\frac{d_i+d_j}{2}+\frac{11}{35}\right).
 \tag{1}
$$
The left side is positive. At equality the two amplitudes agree. The ordering holds at every intermediate positive time up to 1 as well, with both bounds multiplied by the fourth power of the stop time. Nothing in this inequality uses a probability distribution, an adiabatic approximation or an assumed undepleted center.

**Proof.** The norm is one. Integrating the branch equations gives $|v_j(t)|\le bt$, so $|u(t)|^2\ge1-.16t^2\ge.84$. Write $u=\rho e^{i\phi}$ with continuous phase and $\phi(0)=0$. The conserved expectation of the constant Hamiltonian is its initial value $a$. Hence
$$
 2\operatorname{Re}\left(\bar u b\sum_j v_j\right)=-\sum_j(d_j-a)|v_j|^2,
 \qquad
 \dot\phi=-a+\frac{\sum_j(d_j-a)|v_j|^2}{2|u|^2}.
$$
In particular $.2\le\dot\phi\le .2+1.2(.16)/(2\cdot.84)=11/35$. This step controls feedback. A common upward shift of the frequency origin rotates $u$ the other way by the same additional phase as the branch detuning shift, leaving the comparison unchanged.

For a fixed realized center history, define
$$
 f(d)=b^2\left|\int_0^1 u(t)e^{idt}dt\right|^2 .
$$
Every branch is a sample $q_j=f(d_j)$ of **this one function**. We never differentiate the coupled solution as the actual frequencies change. Expanding the square gives
$$
 -f'(d)=2b^2\int_{0<r<t<1}\rho(t)\rho(r)(t-r)
 \sin\big(\phi(t)-\phi(r)+d(t-r)\big)\,dr\,dt .
$$
For $\ell=t-r$ the sine argument lies between $(.2+d)\ell$ and $(11/35+d)\ell<\pi/2$. The sine is therefore between $\ell\sin(.2+d)$ by concavity and $\ell(11/35+d)$ by its linear upper bound. The amplitude product lies in $[.84,1]$. Integrate using $2\int_{0<r<t<1}(t-r)^2dr\,dt=1/6$, then integrate in $d$ to get (1). Replacing the upper time limit in both integrals gives the earlier stopping result.

## What the sign does and does not explain

For the prescribed $d_i=X_i/(X_i+p_i)$ the smallest frequency is the [known score minimum](stillcenter-protocol.md). Its established probability is $p_i$ under the uniform simplex law. Reading only the largest deposit thus reproduces those label frequencies *conditionally on an exact comparison*. In ordinary quantum mechanics a measurement in the $i$ basis directly gives $p_i=|g_i|^2$. That calculation does not need a residual draw, a frequency encoder or a comparator. In a programmed wave emulator one could also just compare the original scores. The value of (1) is explaining one physical ordering with a constant Hamiltonian, not reducing the assumptions of the Born rule.

Near a binary equality, $d_1-d_2=(x-p)/((x+p)(2-x-p))$ has derivative $1/(4p(1-p))$ at $x=p$. Equation (1) sandwiches the contrast magnitude between positive multiples of $|x-p|$ locally. Away from the tie the margin is bounded below on compact subsets. Thus for fixed interior $p$ the uniform-input fraction unresolved by a per-meter tolerance $\epsilon$ is of order $\epsilon$ as $\epsilon$ tends to zero. It never vanishes at positive tolerance. This counts launches on which errors **could** reverse or erase the comparison, without assigning a noise law. See the [resolution table](stillcenter-resolution.csv). An exact sign is discontinuous at equality. It is a new readout, and cannot turn both continuous deposits into one exclusive amount. The original gain information problem in [74O](localcopies.md) remains.

**Break the assumptions.**

* The original moving sweep at duration 1 and .70 has contrast $-4.89566\times10^{-5}$ at $x=.10$ and $+3.71247\times10^{-5}$ at $x=.90$. Both signs are wrong. On the 8,192-point grid 58.51% of signs are wrong although 70.13% of labels go left. The aggregate masks opposite errors. Duration 8 still has 8.85% wrong. The 2,048-point sweeps at 16, 32 and 128 showed none at this gain. These are not proofs of universal success at those durations.
* [Static controls](stillcenter-controls.csv) at .70 give no contrast with zero coupling. Moving the fixed center up to 1.2 reverses every tested comparison. Increasing the left link by 1% gives 12.84% wrong. Extending the fixed-tone duration to 16 gives 65.58% wrong. The sine can leave the monotone range.
* A projective count on one excitation returns one of the modes, including the center. It does not perform a comparison of simultaneous analog intensities. An externally driven classical oscillator or many identically prepared quantum runs can report the mean contrast.

## Reproduction and instrument

Run `python3 -B LocalExchange/stillcenter.py` in a disposable copy with seed 74016. Exact matrix exponentiation by real symmetric eigendecomposition is checked against direct adaptive complex integration. The [held-out tests](stillcenter-checks.csv) include 2,048 frequency vectors at each of 2, 3, 4, 8 and 16 modes, exact ties, near ties and band edges. The maximum discrepancy on the paired subset is below $10^{-8}$. [Moving-sweep checks](stillcenter-sweep.csv) refine time tolerances independently of the input grid. Run `python3 -B LocalExchange/checks/stillcenter_sign.py` without optimization to check the wrong signs by integer enclosures. The first attempt at degree 18 failed the earlier residual assertion at duration 1. The script retains that failure, clears the mesh cache and raises the polynomial degree to 32. It uses the same [coefficient accounting](../PhaseRouting/FollowUp/deposits.md#computer-assisted-proof-for-the-specified-pulse) with the new degree. The contrast errors are then below $2.3\times10^{-15}$.

For the single proposed contrast at $p=.70,x=.35$ the lower bound is .002544829. Calibrate the two links, branch detunings, switch times, action normalization and empty-port offsets independently. Treat .0001 as a bound on the total mean contrast bias, including missed readings scored as zero. With independent signed readings in $[-1,1]$, take 10,050,891 launches. A mean below .0012724145 rejects the lower bound, a mean above it rejects nonpositive contrast, each with one-sided Hoeffding error at most .001 relative to its own hypothesis using the unrounded midpoint. The large number is a worst-case cost. The [simulations](stillcenter-trials.csv) use the endpoints of the allowed readout range and include shorter designs. One of 20,000 null experiments exceeded the cut and one of 20,000 least-favorable positive experiments fell below. Actual analog precision could make the experiment much smaller. A test of one fixed mean does not validate one-shot sign discrimination.

**Decision.** Keep the energy and phase argument. It removes the frequency sweep, adiabatic time and reset from the *ordering* problem. It retains the separately programmed detunings and introduces an ideal comparison. The simpler question now is whether an actual rotation of the original inputs can remove that detuning encoder, and which parts of the resulting record are compatible with a single unknown excitation.
