# 40M · A two-scale test for a conserved part of the generator

[Picture](scaled.md) · [Precedents](scaled-protocol.md) · [Readout and checks](scaled-check.md)

## 1. The comparison

Use a calibrated unitary $V$, scale factor $a>1$ and strongly continuous free evolution $U_s=e^{-isH}$ with $H\ge0$ self-adjoint. Durations are measured in units making $sH$ dimensionless. The two arms implement $L_s=U_sV$ and $R_s=VU_{as}$ on the entire tested system. The relative operation is
$$
Z(s)=L_s^\dagger R_s=e^{isH_1}e^{-iasH},\qquad H_1=V^\dagger H V.
$$
With a balanced path tag and ideal recombination the complex fringe is $\operatorname{Tr}(\rho Z(s))$ up to the assigned path phase. This controlled-unitary trace is prior work. The branch histories each use forward time for $s\ge0$. The adjoint enters through the inner product.

Suppose there are strongly commuting nonnegative generators $G,C$ with
$$
H=G+C,\qquad V^\dagger G V=aG,\qquad V^\dagger C V=C.
$$
Then
$$
Z(s)=e^{-i(a-1)s C}.
$$
The part that scales disappears for every state and every correlation. No factorization into independent subsystems is needed. For a wave with $G$ multiplication by $x>0$, $(Vf)(x)=a^{-1/2}f(x/a)$ realizes the relation in measure $dx$. The normalization preserves the wave norm. The accumulated angles $s x$ and $as(x/a)$ are identical. An extra origin or phase offset of $C$ contributes only a global fringe phase. Absolute frequency offsets require a calibrated path phase.

## 2. Operator converse

This converse requires phase-calibrated **operator** identities. A single expectation or a small set of visibilities will not do. Include the comparison with the repeated operation $V^2$, compensated by $a^2$,
$$
Z_2(s)=(V^2)^\dagger e^{isH} V^2 e^{-ia^2sH}.
$$

**Claim.** The decomposition in §1 exists exactly when
$$
Z(s+t)=Z(s)Z(t),\qquad Z_2(s)=Z((a+1)s)
$$
for all real $s,t$. It is unique for the fixed $H,V,a$. It suffices to check all nonnegative times, since commutation of the forward unitaries extends to their inverses and the resulting group extends the forward identities.

Necessity follows by substitution. For sufficiency write $Z(s)=D(s)F(s)$ with $D(s)=e^{isH_1}$ and $F(s)=e^{-iasH}$. Comparing $D(s)F(s)D(t)F(t)$ with $D(s)D(t)F(s)F(t)$ shows $F(s)D(t)=D(t)F(s)$. The generators therefore strongly commute. Joint functional calculus defines
$$
C=(aH-H_1)/(a-1),\qquad G=H-C,\qquad Z(s)=e^{-i(a-1)sC}.
$$
These expressions denote spectral functions, avoiding formal differences on potentially different operator domains. The identity
$$
Z_2(s)=V^\dagger Z(s)V\, Z(as)
$$
holds without any commutation. The two assumed laws give $V^\dagger Z(s)V=Z(s)$. Uniqueness of the group generator gives $V^\dagger C V=C$, so $V^\dagger G V=aG$. For all integers $k$, conjugating the nonnegative $H$ gives $C+a^kG\ge0$. On a full joint spectral set these countably many inequalities hold together. Taking $k\to-\infty$ and then dividing by $a^k$ and taking $k\to+\infty$ proves $C\ge0$ and $G\ge0$. Uniqueness follows from $Z$ and $H$.

No continuous group of dilations is required. Conversely these identities do not imply that $G$ is specifically the electromagnetic field or that $C$ belongs to a separate device. If $H$ is bounded then $G$ is bounded and the scaling identity forces $G=0$. A nontrivial exact simulation needs either an unbounded spectral model or restrictions to tested input ranges. Numerical quadrature below uses the continuum change of variables.

## 3. Failed shortcuts

**Omit the second scale.** On $\ell^2(\mathbb Z)$ let $V|k\rangle=|k+1\rangle$ and $H|k\rangle=h_k|k\rangle$ with $h_k=2+0.05\tanh k$, $a=1.1$. Now $Z$ obeys the group law. Its putative clock rates $c_k=(ah_k-h_{k+1})/(a-1)$ are nonnegative but vary with $k$. Thus $C$ is not fixed by $V$. The square comparison fails already at label zero.

**Use one state.** Take $H=\operatorname{diag}(11,12)$ and $V$ a real balanced Hadamard. For the first label and $a=1.1$,
$$
\langle0|Z(s)|0\rangle=(e^{-1.1is}+e^{-0.1is})/2 .
$$
This is an exact fit to positive clock levels 11 and 1 at difference $(a-1)s$, over the *entire* scan. But $H_1,H$ do not commute, so there is no such decomposition. A residual fringe need not even have a positive spectral interpretation in general.

**Use optical delay alone.** Suppose the clock evolves through the same total duration $D$ on both paths. If it is uncoupled and all switches act only on the traveling sector, then the arms have the form $L_{\rm wave}\otimes e^{-iDC}$ and $R_{\rm wave}\otimes e^{-iDC}$. Their cross operator is $L_{\rm wave}^\dagger R_{\rm wave}\otimes I$. This cancellation applies to any number of such coherent paths with the same total clock duration, including initially entangled inputs. There is no information about the free clock rate in any wave or path reading with the same initial reduced state. A clock that moves along the arms can in principle experience different proper times. That is a distinct physical arrangement requiring a separate calibration.

**Dissipative or uncontrolled paths.** The overlap of environments multiplies the ideal fringe when they are independent of the signal. Even a free beam then has reduced visibility. The same mechanism can be described by classical random phase. A noncommuting interaction, dispersion or an incorrect scale can also spoil cancellation. The control data demonstrate several of these alternatives.

## 4. What the geometry buys

In the calibrated decomposition the result is a characteristic function of $C$ in the tested state. Exact $Z$ expectations on all states determine the spectral law on each state. Even one phase-calibrated real expectation equal to unity at duration difference $2\pi$ implies this particular distribution is supported on integers, since $1-\cos(2\pi C)$ is positive and vanishes only there. Visibility alone equal to one allows an arbitrary common offset. Missing integers are possible. The geometry determines how to cancel the free contribution. It supplies no premise for exact periodicity and gives no probability law for a deposit until a preparation and readout are specified.
