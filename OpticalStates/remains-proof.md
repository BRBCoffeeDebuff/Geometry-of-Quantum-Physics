# 39V · A conditional number identity and a separate energy balance

[Reader](remains.md) · [Prior work](remains-protocol.md) · [Localization screen](remains-method.md) · [Vacuum probabilities](remains-empty.md) · [Numerics](remains-check.md)

## 1. Preserve the outgoing wave

Use the [39U modes](recognize-proof.md). $v$ carries the incident photon, $u$ is the normalized mode of the quadrature coupled to the pointer. Choose phases so $v=a u+c r$, with $a=\sqrt b$, $c=\sqrt j$, $j=1-b$, $b=96\pi^2/1225$. The mode $r$ is unit and orthogonal to $u$. We use $c$ for a scalar here, with the cubic profile already fixed. The mode orthogonal to $v$ in this plane is $s=c u-a r$. All other modes remain in vacuum. The free wave simply passes into the output in the absence of coupling. There is no absorption channel or subsequent feedback.

In normalized quadrature $z=a_u+a_u^\dagger$ let $d\gamma$ be the unit Gaussian measure. Divide wave functions by the vacuum wave function. The vacuum is 1, the one-excitation wave is $z$, and $a_u$ acts as $\partial_z$ by the Hermite recurrence. For the unitary $\exp(-i\sqrt V P z)$ and any pointer effect $0\le F\le I$ define the vector
$$
g(z)=F^{1/2}e^{-i\sqrt V zP}\psi,\qquad V=35/(2\pi).
$$
Here $\psi$ is the original pure pointer of position variance 1 and momentum variance $1/4$. A purification can be included. Only the effect matters for outgoing field measurements, since the final pointer measurement acts on a separate subsystem. The vector is bounded by 1 and $\|g'\|\le\sqrt{V}/2$ for this preparation. These bounds justify the integrals below.

On vacuum the unnormalized joint branch is $|0_r\rangle g(z)$. On the photon it is
$$
\Psi(z)=R(z)g(z),\qquad R(z)=az|0_r\rangle+c|1_r\rangle,\qquad m(z)=\|R(z)\|^2=j+bz^2 .
$$
Tensor symbols are suppressed. Write
$$
d=\int\|g\|^2d\gamma,\quad t=\int z^2\|g\|^2d\gamma,\quad p=jd+bt,\qquad
I_0=\int\|g'\|^2d\gamma,\quad I_1=\int m\|g'\|^2d\gamma.
$$
$d$ is the vacuum yes probability and $p$ the photon yes probability. Use $p>0$ for photon conditioning. Gaussian integration by parts gives
$$
2\operatorname{Re}\int z\langle g,g'\rangle d\gamma=t-d.
$$

## 2. An independent count in the incident mode

Apply an annihilator to the branch. Keeping the mode index as a vector, the result is
$$
v\,|0_r\rangle g+u\,R g'.
$$
Its squared norm gives the joint first moment of total occupation and yes. Projecting its mode index on $v$ and $s$ gives the respective occupations. The cross term in the total is $b(t-d)$ so $d+b(t-d)=p$. The result is
$$
\boxed{\quad
\mathbb E[N_v\mid1,\mathrm{yes}]=1+bI_1/p,\quad
\mathbb E[N_s\mid1,\mathrm{yes}]=j I_1/p,\quad
\mathbb E[N\mid1,\mathrm{yes}]=1+I_1/p .
\quad}
$$
On vacuum omit the 1 and use $I_0/d$ in place of $I_1/p$. The incoming-mode lower bound is sharp with the coupling off. A probability advantage $p>d$ forces $g$ nonconstant and hence a strict increase here. A large conditional count does not itself bound the probability of seeing zero. [The next proof](remains-empty.md) resolves that question.

This calculation is a localization identity for a multiplier acting on an eigenstate. It works with arbitrary complex pointer components. The special feature is a single field coordinate and the resulting real pair of wave functions. Any isolated photon has such a decomposition relative to a single measured quadrature, up to the choice of phase. At zero overlap the probabilities coincide and the original mode still contains exactly one photon. For perfect overlap the entire excess is in the original mode.

## 3. Energy has a frequency weight

Time is in pulse durations $\tau$. The normal-ordered free energy in units $\hbar/\tau$ is the second quantization of $W=|\omega|$ on one-particle labels. Write $A=35/(48\pi)$, $D=42$. The [matching geometry](matched-proof.md) implies $u=\sqrt{A/V}\,Wv$ and
$$
H_v=\langle v,Wv\rangle=1/A,\quad H_u=\langle u,Wu\rangle=D/V,\quad
\langle v,Wu\rangle=\sqrt{V/A}.
$$
In particular $a\langle v,Wu\rangle=H_v$. Weighting the annihilated vector above with this quadratic form gives
$$
\mathbb E[H\mid1,\mathrm{yes}]=\frac{H_v t+H_u I_1}{p},
\qquad
\mathbb E[H\mid0,\mathrm{yes}]=H_u I_0/d.
$$
For a useful record with $p>d$, $t>p$ since $0<b<1$, so even the conditional mean line energy exceeds $H_v$. For a record biased toward vacuum this implication need not hold. The cross term matters because neither the $u,r$ pair nor the $v,s$ pair consists of energy eigenmodes. A frequency-weighted measurement requires its own ensemble if it does not commute with the chosen mode count.

Forgetting the bit corresponds to $F=I$, with $p=t=d=1$ and $I_0=I_1=V/4$. The extra occupation is $V/4$ and the extra energy is $D/4=10.5$ on **either** input. With both reports retained, the numerator integrals of yes and no add to these same totals by $F+(I-F)=I$. At zero coupling $g$ is constant and no excess remains. With a coupling multiplier $\lambda$ the unconditional additions scale as $\lambda^2$.

This balance accounts for mean energy delivered to the line by the prescribed interaction, as in [38K](meter-cost.md). It excludes preparation of the pointer, suspending its free dynamics, the clock, switching losses, readout and reset. A conditional energy difference between two selected ensembles does not measure work on an individual trajectory. There is no derived irreversible deposit here.
