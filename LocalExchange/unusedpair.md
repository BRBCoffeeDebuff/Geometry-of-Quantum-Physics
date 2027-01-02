# 88V · Two controls on the unused paths

[Index](README.md) · [Prior work and test design](unusedpair-protocol.md) · [Program](unusedpair.py) · [Data](unusedpair-data.csv) · [Tests](unusedpair-trials.csv) · [Settings](unusedpair-settings.csv) · [Replay](README.md#replay)

**The analyzer can change on two paths while looking exactly the same along the third.** A delay changes a wave's phase. A balanced mixer redirects it. Together these let us try every way of arranging the part that misses the assigned direction. If none of these changes can affect the joint rate for the assigned tag, the rate uses just one angle. This is the strongest detector assumption in the [three-path probability argument](threerays.md).

![Two alternative probability tables and two ways to expose them](unusedpair.png)

The two curves are deliberately wrong laws with the usual total count rates. A test of just phase changes misses the blue alternative. Even testing every real rotation misses the orange one. Each dot marks a setting where the missing control can make a difference.

## What is being assumed

Take either of the two frames in 88T. Write $b$ for the unit analyzer in that frame and $j$ for a particular remote tag. A fixed prior local event can be included as in 88T. The quantity tested is the joint probability of this event, that tag and local yes, per launch. Bob need never learn the distant tag in real time. Choose the controls independently and compare logs later.

Assume that the response is a function of the implemented analyzer ray. For every $b$, compare that response before and after either operation on the complementary pair of coordinates.

* A bank of two independently chosen phase delays changes the joint probability by at most $\delta$.
* The real balanced mixer $H=2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$ changes it by at most $\epsilon$.

Use the specified tag in each comparison. The two paths are empty **in the ray assigned to the tag**. This statement makes no claim about hidden fields in those paths. A component acting on the incoming signal acts by its adjoint on the analyzer. The available controls include their inverses.

## Constructive test

Align the phase on coordinate $j$ for two analyzers with the same $t=|b_j|^2$. If it vanishes use any common-phase convention. If $t=1$ the rays are identical. Otherwise normalize the other two components by $\sqrt{1-t}$. One delay bank puts them in the form $(\cos\theta,i\sin\theta)$, even when one component is zero. Then
$$
 H(\cos\theta,i\sin\theta)^T=(e^{i\theta},e^{-i\theta})^T/\sqrt2 .
$$
A second bank removes these phases. Thus any such analyzer is within $2\delta+\epsilon$ in joint rate of a fixed representative at the same $t$. Connect the two analyzers through the representative, combining the adjacent banks. The two rates differ by at most
$$
                  3\delta+2\epsilon .
$$
This bound counts a simultaneous bank as one comparison. If a test compares physical realizations rather than fixed representatives of the two rays, and each realization has additional rate uncertainty at most $\gamma$ relative to its representative, add at most $10\gamma$ for the five comparisons. Without that control the telescope can fail. At zero discrepancy we recover exactly the symmetry used in 88T. The converse is immediate since the two operations leave $t$ unchanged.

Two mixers are necessary in the worst case with this hardware. Starting at complementary powers $(1,0)$, zero mixers preserve them and one produces $(1/2,1/2)$. Neither reaches $(.9,.1)$. This counts mixers only.

**Alternative with a programmable path.** For aligned distinct vectors $u,v$ let $h=(v-u)/\|v-u\|$. It is orthogonal to the tag. The projections onto $h^\perp$ agree, hence $|\langle h,v\rangle|=|\langle h,u\rangle|\ne0$. A phase $\langle h,v\rangle/\langle h,u\rangle$ on $h$ maps $u$ directly to $v$. This is the known generalized Householder construction cited in the protocol. Selecting an arbitrary superposition as a path already requires more control than selecting a fixed input port.

## Removing either premise

Use the whole earlier event and weights $1/3$. Keep ordinary Fourier probabilities. In the path frame start with the joint masses $x_j/3$, $x_j=|b_j|^2$.

1. Add $x_0x_1/3$ to tag zero and subtract it from tag one. All phase tests pass. Starting at $b=(1,1,0)/\sqrt2$, mixing paths one and two changes tag zero's mass from $1/4$ to $5/24$.
2. Instead add $\operatorname{Im}(\bar b_j^2\sum_k b_k^2)/3$ to each tag. Every real orthogonal transformation on the other two coordinates preserves both factors. A phase $\pi/4$ on path one changes tag zero's mass from $1/6$ to $1/4$ at the same start.
3. Let a hidden electronics flag reverse the correction in case 1 when two nominally identical settings are reached by different programs. The two joint rates differ by $1/6$ with no change of ray. Compare independently compiled copies as a control.

All corrections sum to zero and have magnitude bounded at each tag by $x_j(1-x_j)/3$. Both no-signalling marginals, positivity, ray phase equivalence and sharp endpoints hold in each program. The third example violates implementation independence. These are probability tables, with no claim of a dynamical realization.

## Calibration and checks

The shortest ordinary prediction for the shared three-path pair is $|\langle u_j,b\rangle|^2/3$ where $u_j$ is the assigned direction in laboratory coordinates. Unused paths do not enter. A classical field launched in that direction has the same invariance in its monitored intensity. Observing invariance does not show which mechanism is operating.

Use a heralded source, a fixed gate, separate random programs and full loss and coincidence logs. On the two primary comparisons, an independently calibrated constant joint registration efficiency .60 with negligible backgrounds gives absolute rate differences .025 and .050 for the alternatives. For 50,000 independent trials per setting, reject invariance if either absolute change exceeds $\sqrt{\log(80)/50000}=.00937$ plus a separate worst-case bound on drift, multipair, accidental, dead-time and imbalance contributions. This uses two-sample Hoeffding and a union bound at .05. Include confidence costs separately if that bound is estimated. Treat the duplicate program as a calibration check. A null here only probes the selected settings. No finite list guarantees invariance for every ray.

Run **python3 -B LocalExchange/unusedpair.py**. Seed 88305. A signal-side matrix calculation checked 6,174 pairs in the two frames including zero and unit projections. Maximum ray error was below $1.6\times10^{-15}$. The separate one-delay implementation and both countermodels passed $10^{-10}$. The initial run passed a list to a complex phase routine and stopped before the selected controls. Explicit array conversion fixed it. The plot is a deterministic scan.

**Decision.** We can replace an abstract symmetry by two concrete operations and identify what each excludes. The argument has exactly the same force as the original symmetry when all settings are trusted. It does not explain why a physical receiver would ignore those controls.
