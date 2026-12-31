# 37E · A local energy-meter test on the reconstructed optical domain

[Explanation](steps.md) · [Prior results and plan](steps-protocol.md) · [Simulations and experiment](steps-check.md)

## Premises

The input is the positive-transmission optical representation **before** the effective readout loss, from [36V](latent-proof.md) with the appropriate calibration. We use the [36X](mixing-proof.md) instrument assumptions for every binary event of a fixed reported real variable $Y$. Thus its law is $\operatorname{Tr}\rho E(dy)$ for a positive normalized operator measure, with no assumption of a discrete scale, diagonality, sharpness or nondemolition. One may take this representation directly from ordinary quantum mechanics. To pass from binary effects to a measure, finite additivity follows by equality on dense preparations. For disjoint events the increasing sums of positive effects bounded by identity have a weak limit, which agrees with the union on each prepared state by countable additivity of its probabilities. Density fixes the effect. Missing outcomes need a declared coding or a separate flag. The theorem applies to the reported variable with that coding.

Fix a finite number of modes with angular frequencies $\omega_j>0$. Prepare ordinary coherent waves of independently calibrated mean occupations $\lambda_j>0$ with independent uniform phases. If amplitudes are specified after the common transmission $a$, then $\lambda_j=|\alpha_{j,\mathrm{meas}}|^2/a$. Vary the preparation by the [harmonic filling](../ActionScale/boundary.md), multiplying each amplitude by $e^{-\omega_j u}$ at depth $u$ in seconds. The meter and reference frame stay fixed. No side information about the preparation or $u$ reaches the meter. Energy is measured relative to blank. Choose a candidate action $b>0$ in joule seconds independently of the comparison.

## One scalar residual

Independent phase averaging in the reconstructed coherent expansion gives the diagonal law

$$
p_u(n)=\prod_j e^{-\lambda_j(u)}\frac{\lambda_j(u)^{n_j}}{n_j!},
\qquad\lambda_j(u)=\lambda_j e^{-2\omega_j u}.
$$

Write $K_n=\sum_j\omega_j n_j$, $\mu=\sum_j\omega_j\lambda_j$, $V=\sum_j\omega_j^2\lambda_j$. These have units of inverse time and, for $V$, inverse time squared. Define $\nu_n(dy)=\langle n|E(dy)|n\rangle$. For these diagonal inputs the observed distribution is the mixture $p_u(n)\nu_n(dy)$ marginalized over $n$. This joint distribution is a mathematical coupling. It does not posit a hidden value in a coherent superposition.

Let $m(u)$ be the observed mean and $v$ the variance at zero, with finite second moment there. Use the right derivative $m'(0)$. Then

$$
\boxed{\Delta_b=v+b\,m'(0)+b^2V+[m(0)-b\mu]^2
=\sum_n p_0(n)\int(y-bK_n)^2\nu_n(dy)\ \ge0 .} \tag{1}
$$

**Proof.** The likelihood ratio $L_u(n)=p_u(n)/p_0(n)$ equals
$\exp(\sum_j\lambda_j(1-e^{-2\omega_j u})-2uK_n)$. It has right derivative $-2(K_n-\mu)$ at zero in $L^2(p_0)$, since on a bounded depth interval its derivative is bounded by a constant times $1+K_n$. Thus $m'(0)=-2\operatorname{Cov}_0(Y,K)$ by Cauchy–Schwarz. Expand the square and use $\operatorname{Var}_0 K=V$. All terms have units of energy squared. This is the familiar score identity applied to the **known input**, rather than estimating the Fisher information of the unknown meter.

A calibrated local mean $m(0)=b\mu$, $m'(0)=-2bV$ reduces the criterion to $v\ge b^2 V$. If the action is not given, the unique least-squares fit is $[\mu m(0)-m'(0)/2]/(V+\mu^2)$ when positive. A fit is not an independent scale prediction.

## What equality forces

If $\Delta_b=0$ every diagonal measure must be concentrated on $bK_n$, because every $p_0(n)$ is positive. For any Borel event $A$, $0\le E(A)\le I$ and each number vector has expectation zero or one. Positivity of $E(A)$ or $I-E(A)$ makes the vector an eigenvector of that effect with that eigenvalue. Hence on the full space

$$
E(A)=\sum_{n:\ bK_n\in A}|n\rangle\langle n|.
$$

Conversely this measurement gives equality. The argument holds for an unbounded reading and for repeated frequencies. Degenerate energies share an effect. Nothing decides which mode contributed within a repeated eigenspace or what state remains after readout. The conclusion on coherent superpositions used positivity of the effects, without assuming any phase blindness of the meter.

Compared with [35P](../OutcomeGeometry/meter-proof.md) only local data about the mean and a single variance are used. Compared with [35S](../OutcomeGeometry/order-proof.md) no ordered quiet response or indefinite subdivision is needed. The price is the optical state and effect representation, a full-support diagonal probe and calibrated occupation coordinates. Ordinary quantum mechanics predicts the same spectral law immediately for an ideal energy measurement. The test determines whether a meter with unknown effects must implement that law. It does not derive energy conservation or a physical collapse.

## Finite precision

For a finite occupation set $T$, let $p_*=\min_{n\in T}p_0(n)>0$. Round readings to the corresponding distinct energies in disjoint windows of half-width $d$ with an outside flag. For each $n\in T$ let $\epsilon_n$ be the probability of a mistake. Equation (1) gives $\sum_{n\in T}\epsilon_n\le\Delta_b/(p_*d^2)$. For any union of output bins with effect $C$ and ideal projector $P$,

$$
\|(C-P)|n\rangle\|^2\le\epsilon_n,
$$

because $C^2\le C$ and $(I-C)^2\le I-C$. Bound the norm of $(C-P)$ restricted to this input subspace by the square root of the sum of these column norms squared. The total variation error of the **binned** law on any superposition or mixture supported there is at most $\min(1,\sqrt{\Delta_b/p_*}/d)$. There is no uniform full-space bound when arbitrarily rare levels are allowed, and no total variation bound for an unrounded point mass shifted by a tiny amount.

## A derivative measured with finite spacing

Simply substituting a difference quotient can make a perfect meter look noisy. For $h>0$ put $r_j=e^{-2\omega_j h}-1$ and $Z=(L_h-1)/(2h)$. Compute

$$
C_h=\mathbb E Z^2=\frac{\exp(\sum_j\lambda_j r_j^2)-1}{4h^2},\quad
R_h^2=\|Z+K-\mu\|_2^2= C_h+V+\frac{\sum_j\lambda_j\omega_j r_j}{h}.
$$

These follow from the Poisson generating function and $\mathbb E(K L_h)=\sum_j\omega_j\lambda_j(h)$. The observable surrogate

$$
D_h^2=\|Y-b\mu+bZ\|_2^2
=v+[m(0)-b\mu]^2+b[m(h)-m(0)]/h+b^2 C_h
$$

gives $\max(0,D_h-bR_h)\le\sqrt{\Delta_b}\le D_h+bR_h$ by the triangle inequality. This controls deterministic depth bias. Noise in two measured means is amplified by division by $h$. The variance itself requires tail control. A small spacing alone does not provide a practical certificate.
