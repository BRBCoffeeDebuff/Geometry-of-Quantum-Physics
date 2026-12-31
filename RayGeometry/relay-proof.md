# 34T · An invariant obstruction to direct state transfer

[Physical example and test](relay.md) · [Screening and protocol](relay-protocol.md) · [Code](relay.py)

## 1. Same rules on both systems

Use two independent copies of a source with frequencies $1,r$ in low-frequency units, $r\ge1$. In each system add one normalized vector $h$ at energy $1+r$ to ordinary two-mode Fock space. With $\ell,d$ the low and high single states, the lowering maps on the ordinary space are $W_1=a_1,W_2=\sqrt r\,a_2$, and

$$
W_1 h=\sqrt r\,d,\qquad W_2 h=-\ell .
$$

Here and below kets are sometimes written without brackets. As in [34S §4](collect-proof.md#4-why-a-common-depth-is-necessary-for-protection-along-the-path), the combined lowering output of $h$ has squared norm $1+r$ and is orthogonal to that of the entire ordinary subspace. Thus $W^\dagger W=H$ as forms, the lowering covariance is exact, there is one vacuum, and the standard coherent states still saturate every drive minimum. No extra actuator between $h$ and the ordinary pair is included.

Distinguish the source and memory by subscripts $S,M$. The only permitted interaction is

$$
V(t)=g_1(t)X+g_2(t)Y+\mathrm{h.c.},\qquad
X=W_{1,M}^\dagger W_{1,S},\qquad
Y=W_{2,M}^\dagger W_{2,S}/r .
$$

It preserves the sum of the two low occupations and separately the sum of the two high occupations, since $h$ has one of each. This is stronger than energy conservation. Allow arbitrary locally integrable complex amplitudes. The interaction commutes with total free energy, so in the laboratory frame free evolution contributes a common phase on the pair sector. Bare energy is the same before and after disconnected operation. The attaining controls have $|g_j|\le\omega_j$, so the total coupled form is nonnegative by the bound used in [34S](collect-proof.md). External switching, extra controls and reset still use resources.

## 2. A bound that holds at the endpoint

Use $S,H$ to denote the system with the ordinary pair or extra level on the source side and memory empty. Denote the reversed configurations by $M,J$. Write $L$ for low transferred and high left behind, $D$ for high transferred and low left behind. Define

$$
\begin{array}{ll}
 S_L=(S+\sqrt r H)/\sqrt{1+r},&
 M_L=(\sqrt r M-J)/\sqrt{1+r},\\
 S_D=(\sqrt r S-H)/\sqrt{1+r},&
 M_D=(M+\sqrt r J)/\sqrt{1+r}.
\end{array}
$$

The columns here are pairs of orthonormal vectors in the two endpoint planes. Direct application of $X$ and $Y$ gives exactly two disconnected chains, with the coefficients written in the forward direction:

$$
S_L \ \xrightarrow{\sqrt{1+r}\,g_1}\ L\
\xrightarrow{\sqrt{(1+r)/r}\,g_2}\ M_L,\qquad
S_D \ \xrightarrow{\sqrt{(1+r)/r}\,g_2}\ D\
\xrightarrow{\sqrt{1+r}\,g_1}\ M_D .
$$

The adjoints reverse each arrow with conjugate weight. Thus both three-dimensional spans reduce each control separately. The low-first and high-first names refer to coherent basis paths, even when motion goes back and forth many times. The projectors commute with the propagator for arbitrary schedules. In particular there is no assumption of intermediate success or of remaining in the prepared subspace.

Initial squared weights in the two spans are $1/(1+r),r/(1+r)$ and target weights are reversed. The invariant-sector bound of [Eq. 7](https://arxiv.org/pdf/1003.4290#page=4), or Cauchy–Schwarz in each block followed by the triangle inequality, gives

$$
|\langle M,U S\rangle|^2\le
\left(\frac{2\sqrt r}{1+r}\right)^2 .
$$

**Sharpness on this input.** Choose constant $g_1=1,g_2=\sqrt r$. Every link in the two chains has strength $\sqrt{1+r}$. The three-site matrix with these off-diagonals has eigenvalues $0,\pm\sqrt{2(1+r)}$. At $T=\pi/\sqrt{2(1+r)}$ its end vectors swap with a minus sign. Hence

$$
US=-\frac{2\sqrt r}{1+r}M-\frac{r-1}{r+1}J .
$$

The memory receives energy $1+r$ with probability one, even though match failure is $(r-1)^2/(r+1)^2$. At $r=3$ it is one quarter. The bound disappears at equal frequencies. The pulse is optimized for the pair only. It generally fails to transfer a lone excitation with certainty. At the same controls a classical linear oscillator seeded with one action each gives mean stored energy $\sin^2 T+r\sin^2(\sqrt r T)$. Ordinary bosons give that mean and pair probability $\sin^2 T\,\sin^2(\sqrt r T)$. At $r=3$ these are 3.44424 and .70688. Comparing two different models at the same controls is a separate question from comparing two devices with equal final stored energies.

**Coherent inputs.** For an input and intended memory output with identical coherent labels of unit mean in each mode, the identical probability weights over the species totals are products of two unit Poisson laws. The $(1,1)$ weight is $e^{-2}$. Bound the normalized overlap there by $2\sqrt r/(1+r)$ and everywhere else by one. The transition probability between the two full configurations is at most

$$
\left[1-e^{-2}\left(1-\frac{2\sqrt r}{1+r}\right)\right]^2.
$$

This compares to a pure target including vacuum on the emptied side. Known independent phase rotations of the target modes do not evade the absolute-value bound. This is an obstruction for saturated preparations themselves. No claim of optimality is made for that upper bound.

## 3. Restoring the write and reading the distinction

Supply a third system $B$, an ordinary oscillator bank. For each endpoint $j$ use the protected [34S](collect-proof.md) exchange $U_j$ to the empty bank. On the prepared span $U_j$ empties $j$ and applies the same known per-excitation phase $-i$ to the bank copy. Therefore $U_M^\dagger U_S$ writes the state from the source to the memory exactly and restores the bank to vacuum. The inverse requires the time-reversed, sign-reversed interaction in the interaction picture, with free phase compensated. It takes two band transfers, duration $\pi$ here at relative strength one. The extra bank changes the invariant subspaces. The original direct-system theorem remains valid.

To analyze an unknown memory pair with source vacuum, couple it to a fresh bank by $U_M$. Projection onto the bank's ordinary pair with memory vacuum implements the desired projection. By unitarity the extra state has zero amplitude there. If the bank is accessed only after the direct interaction, it supplies no control during the write. This test is sensitive to more than total memory energy. Ideal analyzer access must be justified independently in an experiment.

## 4. Reproduction and limits

The [solver](relay.py) forms both lowering operators on a five-state space per side and integrates the 25-component product system before using the chains. This truncation is exact on the occupied species sectors. A separate calculation exponentiates the two three-site chains at constant rates or integrates them by RK45. The product uses DOP853 with relative tolerance $2\times10^{-12}$. [Refining the maximum step](relay-check.csv) gives discrepancies under $10^{-8}$. [Commutators](relay-invariants.csv) check invariant subspaces for the direct extension to numerical precision. [Bank checks](relay-bank.csv) propagate the three-system state with a computed forward matrix and the inverse acting on the other pair. They also check the analyzer on both ordinary and extra states.

[All settings](relay-data.csv) include each extension separately, both, and neither. The sheet schedule at ratio three gives unit pair match with ordinary memory and arbitrary tested source. With both extended the same rates give .45225. A constant equal-angle drive gives .49925. Complex phase modulation serves as another control. The [single-tone data](relay-single.csv) show why separately testing each transfer with the sheet schedule would miss the effect. The [ratio plot](relay-ratio.csv) evaluates an analytic bound. These are not independent trials.

[175 trials per design](relay-test.csv) follow from $\lceil\log(100)/(2(.125-.01)^2)\rceil$. One preselected directional Hoeffding comparison per law uses the target projection after the direct pair pulse or after the mediated transfer. Test the energy separately as a control. The rates assume a known meter and source. Unknown mixing within degenerate levels or a new link between frequencies invalidates the direct bound. The result applies to these models, with no inference about real photon substructure.

[Reproduction environment](README.md#replay) · [Plot script](relay_plot.py) · [Reader explanation](relay.md)
