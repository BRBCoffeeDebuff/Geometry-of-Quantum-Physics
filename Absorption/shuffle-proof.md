# 30O · Four lamps after independent local optical mixing

[Worked example](shuffle.md) · [Literature and frozen design](shuffle-protocol.md) · [Original four-site score](locality-proof.md)

## Setup and cost of the assumptions

Choose a uniform unordered pair of four stations, independently of a hidden variable $\lambda$ containing all prior information and common randomness. Each active station i receives a vector $v_{ij}(\lambda)\ne0$ in a specified finite-dimensional complex optical mode space, where j is the partner. Include all preexisting private randomness in $\lambda$. Write $s_{ij}=\log(\|v_{ij}\|^2/E_*)$ using an arbitrary common energy unit $E_*$. For almost every $\lambda$ and every i assume

$$
\max_{j\ne i}s_{ij}-\min_{j\ne i}s_{ij}\le\delta .
$$

This bounds differences over partners within a launch model. It is stronger than a bound on ensemble mean power. Directions can differ arbitrarily. The local field competitor may lose some of the original pulse upstream. The only energy restriction for the bound is the one displayed.

An independent controller at each station sends the field

$$
z_i=e^{-Z_i/2}U_i v_{ij}
$$

to the downstream detector, with $U_i$ Haar distributed in the full unitary group of the admitted space and $Z_i$ uniform on $[0,L]$. These controls are fresh, mutually independent and independent of $\lambda$ and the setting. No settings, environment, rejected beam, controller readouts or bypass tags reach the detector. It can use $z_i$, its own identity and $\lambda$, and may respond discontinuously. No communication after the randomization. This is a single field vector hypothesis, not a general quantum description of a detector or a guarantee for multiple copies under one common rotation.

Assume equal energy modes and mode-independent threshold detection for the quantum comparison. Then passive mixing conserves total number at each station. Mixing arbitrary distinct optical energies without work is not assumed. A time shift that creates orthogonal components beyond the controlled subspace is a bypass. These premises require independent justification.

## First bound from overlap

Conditional on $\lambda$ and the chosen pair, the normalized output direction is uniform on the complex unit sphere by unitary invariance. Full $U(d)$ includes a phase for a one-mode input. The output log energy is uniform on $[s_{ij}-L,s_{ij}]$. The intervals for the three possible partners at i share mass at least $1-a$ with

$$
a=\min(1,\delta/L).
$$

Use $a=0$ for zero spread of input log energy, and $a=1$ at positive spread with no random attenuation. The common uniform subdensity of mass $1-a$ is independent of the partner for fixed $\lambda$. This is the [common part construction](shuffle-protocol.md). Decompose each active law into this part and a residual. On simultaneous common draws at the pair, the [30N bound](locality-proof.md#when-doubles-are-possible) of .5 applies. Use independent mixture coins of the same probability at every site so the conditional pair stays uniform. Any other draw scores at most one. Thus

$$
\mathbb E Y\le1-\tfrac12(1-a)^2.
$$

The overlap need not be inferred from outputs of the physical detector. It is a property of the calibrated *input distribution* conditional on the hidden variables. No smoothness is required of the downstream detector.

## Sharp bound from the four-site geometry

Write $p_{ij}$ for i's conditional click probability at fixed $\lambda$ and partner j after averaging its private controls. The overlap implies that the three values for a given i lie in an interval $[b_i,b_i+a]$ with $0\le b_i\le1-a$. Given the hidden variables the two responses are independent because the fresh controllers are independent. The expectation of +1 for one active click, zero for neither and −1 for both is

$$
F(p_{ij},p_{ji})=p_{ij}+p_{ji}-3p_{ij}p_{ji}.
$$

Ignoring any further penalty for inactive flags gives an upper bound. Maximize the average of F over six pairs. For fixed intervals each probability can be moved to an endpoint by linearity in that variable. With these choices fixed, every interval start enters separately and affinely. Thus it suffices to take each $b_i$ equal to 0 or $1-a$. Call these two types low and high. For each cross-type edge the maximal value is 1, obtained at 0 and 1. Low-low and high-high edges achieve respectively

$$
f=\max\{a,2a-3a^2\},\qquad
g=\max\{2a-1,-1+4a-3a^2\}.
$$

This follows by evaluating the four corners. With t high sites the bound is
$[\binom{4-t}{2}f+t(4-t)+\binom t2g]/6$.
Here $g\le f\le1$ and $2f-g\le1$ by substitution on the three intervals below. Hence two high sites attain the maximum among $t=0,\ldots,4$. Substitution gives

$$
\boxed{
\mathbb E Y\le
\begin{cases}
1/2+a-a^2 & 0\le a\le1/3,\\
1/2+5a/6-a^2/2 & 1/3\le a\le2/3,\\
(1+a)/2 & 2/3\le a\le1 .
\end{cases}}
$$

The result is uniform in $\lambda$ and so survives averaging. For attainability divide the stations into two high and two low sites. Use energy $E_*$ at each active site for a cross-type pair, $E_*e^{-\delta}$ for either same-type pair. Choose $E_*$ as half the original energy and allow the excess in the latter case to be lost at the source. At cross energy a low site never clicks and a high site always clicks. At the lower energy an exclusive part of the log interval of mass a reveals a same-type pair. Each site can independently choose whether to reverse its answer on that part. For each same-type pair select the two choices attaining its corner maximum above. No other information is needed. Inactive sites stay silent. The construction respects the stated conditional log range and attains the bound. It does not prove tightness if the source must deliver every joule to the two active ports.

## Conventional prediction under the same optical operation

Use the [30N source and gates](locality-proof.md#conventional-predictions-and-where-the-hypothesis-fails). Let $T=e^{-Z}$ and $m_j=\mathbb E T^j=(1-e^{-jL})/(jL)$ with value one at $L=0$. Use $h=1-.0001$ and $\eta=.75$ before attenuation. For the number mixture $(.03,.96,.01)$ the probability generating function obeys $G(1-u)=1-.98u+.01u^2$. The sole-active and silent probabilities are

$$
A=1-.98\eta m_1/2+.01\eta^2m_2/4,\qquad
B=1-.98\eta m_1+.01\eta^2(m_2+m_1^2)/2,
$$

$$
P_0=h^4 B,\qquad P_+=2(h^3 A-P_0),\qquad
\mathbb E Y=2P_++P_0-1 .
$$

Here A averages the probability of no signal detection in one specified arm, B in both. The two photons in the same arm see the same transmission on that launch, hence the second moment. The $m_1^2$ term describes distinct arms. A model that allocates a definite route to each incident particle before the controls gives the same prediction. The benchmark tests what is available to a local classical wave detector, not a discrepancy with conventional quantum mechanics.

## Limits of finite or known controls

For any fixed finite menu of unitaries, an input direction v has a finite orbit. Choose another unit vector w outside the finite set of $U_j^\dagger U_i v$. Their output directions then have disjoint supports even if w is arbitrarily close to v. A positive scalar attenuation leaves directions unchanged. With three partners one can choose three disjoint orbits successively. This alone allows the 30N hidden-tag failure at equal energies. In one dimension take a grid of N phase rotations and an offset strictly between zero and one grid step. Moments of orders 1 to $N-1$ are zero for both distributions, despite perfect discrimination. Similarly, a finite attenuation menu generally gives disjoint radii for a suitable arbitrarily small change in log energy.

Leaking the random setting allows exact inversion since the attenuation factor is nonzero. A bypass wave of arbitrarily small amplitude can carry a separate phase label. Also, a second coherent input copy or a reference acted on by the **same** unknown unitary preserves the inner product with the first. None of these resources is covered by the one-vector calculation.

## Independent checks

* [Count and interval table](shuffle-data.csv) uses endpoint partitions of the two possible energy intervals for each station. It enumerates all local binary decisions on those intervals, independently of the analytic maximization. A second relaxation enumerates the local probability boxes. Both recover the ceiling including the held-out width .137. [Additional range checks](shuffle-range.csv) test 100 overlap fractions after deriving the three pieces. They are exploratory.
* A separate calculation routes all possible one- and two-particle histories, averages their count distributions over two independently attenuated arms and enumerates all sixteen output strings. With 8 versus 20 Gauss points per arm the maximum change is below $2\times10^{-15}$. The analytic and integrated means agree within $10^{-9}$.
* [Direction tests](shuffle-angular.csv) use 20,000 Gaussian QR samples per input, three input directions and four dimensions, seed 3001501. They check uniform phase of one coordinate and its squared magnitude against the $\operatorname{Beta}(1,d-1)$ law for $d>1$. The largest CDF distance is .009663 or less. The simultaneous 99% DKW bound is .014442 over 21 tests. The largest unitarity error is below $2\times10^{-15}$. These diagnostics of the sampler cannot certify ideal Haar measure in hardware.
* [Broken cases](shuffle-break.csv) test finite phase grids from two to 256 phases, leaked controls and a mode outside the controlled space. The moment-error column for the latter two reports reconstruction error, with seed 3001502. Distinguishability in the mathematical limit is established by disjointness, not by extrapolating floating-point resolution.

## Prospective rejection and withdrawal

At $L=.08$ and $\delta=.004$ the sharp local mean is at most .5475. For the ordinary count model $P_+=.69842443$, $P_0=.29870860$, mean .69555746. Allow .02 adverse score uncertainty per side. For $N=4096$ independent launches and $k=2560$ use $p=.5675$ and $q=.67555746$. Hoeffding yields size $\le\exp(-(k-Np)^2/(2N))<.00115$ and miss probability $\le\exp(-(Nq-k+1)^2/(2N))<.00507$. [Power table](shuffle-cost.csv) includes illustrative endpoint simulations with seed 3001503. Only this design was predeclared.

A fraction b of arbitrarily corrupted launches can cost $2b$ in expected score. Independently test source purity, pair isolation, admitted mode set, common acceptance, gate shape, reset, clock synchrony and any information leaking from controller electronics or optical dumps. Measure all unconditional records and flag dependence on the partner before censoring anything. The conditional power bound and the absence of every uncontrolled mode cannot be inferred from mean transmission and a few field moments. **Withdraw this as a hardware-ready test without additional premises.** To justify finite precision one would need a quantitative limit on detector resolution, or an independently established continuous noise mechanism that the detector cannot undo.
