# 66C · Can the final mark reveal a coherent blank?

[Index](README.md) · [Prior work and test design](secondport-protocol.md) · [Program](secondport.py) · [Data](secondport-data.csv) · [Profiles](secondport-check.csv) · [Trials](secondport-trials.csv) · [Replay](README.md#replay)

A detector has a blank display and three possible marks. On each run choose one of three pairs of buttons at random, 1 then 2, 2 then 3, or 3 then 1. Press both. Read the detector **once**, at the end. Give one point if it shows the second button. A blank scores zero.

With a thermal blank made of ordinary hidden states and the protected, reversible wiring described below, the mean score cannot exceed **one third**. A coherent model with two ways to be blank gives **.35902**. Erase the relative phase between the two ways before the second button, and the prediction falls to **.24904**.

![A finite heat supply changes the score. Phase erasure or alignment removes the excess.](secondport.png)

The triangle behind this effect is [known from tests of temporal correlations](secondport-protocol.md). The useful feature here is the readout. Each raised symbol has a specified energy. No observer has to watch what happened halfway through. This is a comparison between particular receiver models within standard physics.

## The classical comparison

Use [66B](sharedblank.md) with three controls. Each acts on the blank and its own mark. It protects the other marks. Use the equilibrium reverse of the first control and the forward second control. Start in equilibrium conditional on blank. Choose the pair independently of that preparation. If $h_i(x)$ is the chance of writing $i$ from ready state $x$, the probability of the second mark for ordered pair $i,j$ is $E[(1-h_i)h_j]$.

At each $x$ the cyclic sum is
$$
 (1-h_1)h_2+(1-h_2)h_3+(1-h_3)h_1\le1.
$$
It is affine in each variable separately. At any zero-one corner of the cube it counts the number of transitions from zero to one around a circle with three places. There is room for at most one. Averaging proves the ceiling, independent of the number of hidden states. It requires no hidden noninvasiveness assumption during a pulse. The physical constraints on the reverse and the protected groups do essential work.

## Coherent version of the comparison

Take a degenerate $d$-dimensional blank $R$ with initial state $I_R/d$. Each mark is orthogonal to $R$ and has positive gap $\epsilon$. Let $\Phi_i$ be a quantum channel preserving the full Gibbs state $\Gamma$, acting only within the block of $R$ and mark $i$ and fixing the other marks. Denote the probability operator for writing $i$ from a blank input by
$$
 E_i=P_R\Phi_i^\dagger(P_i)P_R,\qquad 0\le E_i\le I_R .
$$
Use the equilibrium reverse $\Phi_i^\sharp(X)=\Gamma^{1/2}\Phi_i^\dagger(\Gamma^{-1/2}X\Gamma^{-1/2})\Gamma^{1/2}$. Its remaining blank block after the first contact is $(I_R-E_i)/d$ because $\Gamma$ is scalar there and $\Phi_i^\dagger$ is unital on the active block. Components on the protected mark cannot contribute to the second label. Therefore
$$
 p_{ij}=\frac1d\operatorname{Tr}[(I_R-E_i)E_j],\qquad
 S=(p_{12}+p_{23}+p_{31})/3.
$$
Commuting effects give the previous classical bound by simultaneous diagonalization. Noncommuting effects can do better. Put $M=\sum E_i$. The squared length identity
$$
 \frac38-S=\frac1{6d}\left[
 \operatorname{Tr}(M-\tfrac32 I_R)^2+
 \sum_i\operatorname{Tr}(E_i-E_i^2)\right]
$$
follows by expanding the square. Equality requires projections adding to $3I_R/2$. This is the familiar three-setting maximum written in terms of final probabilities. In the sharp qubit case, writing $2E_i-I$ as a Pauli direction reduces the sum to the [Leggett–Garg expression](secondport-protocol.md) after a sign change of one direction. We do not claim a new universal correlation inequality.

## A finite energy-conserving realization

Choose three normalized rays
$$
 v_j=(1,e^{2\pi i(j-1)/3})/\sqrt{2},\qquad j=1,2,3.
$$
Their Bloch vectors form an equilateral triangle, their projectors sum to $3I/2$ and any two have squared overlap $1/4$. Take one orthogonal mark $|j\rangle$ per label. At each step bring a fresh ladder of $n$ levels $0,\epsilon,\ldots,(n-1)\epsilon$, in its Gibbs state with adjacent ratio $z=e^{-\epsilon/(k_BT)}$. Swap
$$
 |v_j,k\rangle\ \longleftrightarrow\ |j,k-1\rangle
 \quad (1\le k<n)
$$
and fix the orthogonal complement. Every pair has equal total energy. The construction is self-inverse with a fresh bath supplying the equilibrium reverse. The first bath is discarded before the second interaction. The interaction is an ideal stipulated unitary, with no assumption that a short resonant drive would produce the same angle at every level.

The selected ready direction rises unless the ladder starts empty. An addressed mark drops unless the ladder starts full. Hence
$$
 E_j=\eta|v_j\rangle\langle v_j|,\qquad
 \eta=1-\frac{1-z}{1-z^n},\qquad
 \Pr(\text{drop}\mid j)=\eta/z,\qquad
 S=\frac\eta2-\frac{\eta^2}{8}.
$$
The score exceeds one third for $\eta>2-2/\sqrt3$. At $n=32,z=.95$ the upward and downward probabilities on the coupled states are .937987 and .987355. The predicted first, second and blank frequencies are .468994, .359016 and .171990. Each charged outcome lowers one ladder by $\epsilon$ and the record keeps that energy. No photon input was needed. At the previous example's ratio $1/3$ this design fails the comparison. A larger charge makes excitation harder with these resources.

Both the bath and the blank have ordinary thermal weights on their permitted states, but preparing the blank excludes all marked states. The gap, control axes, fresh baths, final observation rule and reset are independent inputs. The same enlarged unitary on complex classical modes with the same incoherent mixture gives the same normalized output powers. This test does not rule out classical waves, arbitrary circuits with memory or all hidden-variable accounts.

## Reproduction and calibration

Run **python3 -B secondport.py**, seed 66003. The program constructs the full unitary by reflecting each difference vector, propagates the joint density matrix and traces the bath. It checks unitarity, energy, equilibrium, reverse transitions, final probabilities and the analytic score to $10^{-10}$. The ladder and temperature scan covers 50 designs. The [classical checks](secondport-check.csv) include the eight corners and 193 random profiles. No fit uses measured outcomes.

Choose the orders uniformly on 200,000 independent launches. Score invalid, late, extra or missing symbols zero and retain every trigger. Require combined adverse bias below .003 in mean score. Reject the protected stochastic model for $\widehat S>1/3+.011$. The sampling bound is $e^{-25.6}$ and the missed rejection bound at the target is below $e^{-54.5}$, plus calibration risks. [Simulated scores](secondport-trials.csv) were .358825 for the trine and .24714 with dephasing. The other settings are diagnostic.

Independently check the conditional blank, command independence, inverse pulse, bath replacement, gap, spontaneous marks with controls disabled, phase drift, protection of every other label and readout. The deliberately broken control swaps **earlier and later labels** at the end. It scores .46928, even above the quantum ceiling derived for the protected wiring. Unverified label protection invalidates the inference. This is a proposed test of a controlled apparatus. A verified signal would establish a failure of the stochastic model under its assumptions and still leave the first physical selection and action scale open.
