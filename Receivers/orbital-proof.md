# 32Q · Two optima for one temporal mode

[Reader's example](orbital.md) · [Originality screen](orbital-protocol.md) · [Density operators](ripples-proof.md)

## Map the allowed inputs

Let $|n\rangle_e=c_n^\dagger|F_0\rangle$, $n\ge0$, and let $|1_m\rangle=b_m^\dagger|F_1\rangle$ for $m\ge1$. No holes in the original sea are allowed in the electron input. In the sum defining $b_m^\dagger$ exactly $m$ occupied levels, $1-m,\ldots,0$, can move up $m$ rungs on $F_1$. The $m$ final determinants are orthogonal. Only moving level zero leaves the original sea full. Thus

$$
\langle 1_m|n\rangle_e = \delta_{mn}/\sqrt m.
$$

The orbital $\psi$ is normalized on $n\ge0$. Its projection onto exactly one neutral density quantum is $D\psi$ with $(D\psi)_m=\psi_m/\sqrt m$. Hence $P_1=\sum_{m\ge1}|\psi_m|^2/m$. The reciprocal counts the fraction of the possible shifts that preserve the filled sea. It is also the one-part coefficient squared of Schneider et al. Eq. (3). The full law from that formula, or by taking the grade-$n$ part of [32P](ripples-proof.md) for $0<r<1$, is

$$
\Pr(k_1,k_2,\ldots)=\frac{|\psi_n|^2}{\prod_m m^{k_m}k_m!},
\qquad n=\sum m k_m.
$$

The denominator counts relabelings of a permutation with these cycle lengths, allowing each cycle to rotate and equal lengths to interchange. Dividing $n!$ by it counts such permutations. At fixed grade the law therefore sums to one and equals the cycle distribution for a uniform permutation. Grade zero means vacuum in the wave sector.

The only unit-yield orbital up to global phase is $|1\rangle_e$. More quantitatively $1-P_1\ge(1-|\psi_1|^2)/2$, tight for support on 1 and 2. Mixed inputs follow by linearity. Removing the no-hole restriction permits $|1_m\rangle$ itself, with a vacancy in the original sea with probability $1-1/m$. A superposition of such states realizes any normalized mode with certainty. The wire-to-field interaction is the assumed full swap of [32P](ripples-proof.md), not the emission rate into one leaky cavity.

## Two different experiments

Write $|1_f\rangle=\sum_{m\ge1} f_m|1_m\rangle$, $\sum|f_m|^2=1$. The time density relative to uniform measure in an ideal covariant time readout is $|\sum f_m e^{-im\theta}|^2$. This defines the reading rule. It presupposes a common phase origin and flat detection per quantum. Frequency-resolved counting by itself cannot see relative phases. A real electric-field probe may have frequency weights.

**Best target projection.** Cauchy–Schwarz gives

$$
\max_{\|\psi\|=1}|\langle f,D\psi\rangle|^2=\|D^\dagger f\|^2=\sum_{m\ge1}|f_m|^2/m.
$$

Use $\psi_m\propto f_m/\sqrt m$, $\psi_0=0$. This optimizes a projection onto the complete target state with vacuum in orthogonal modes. The input mean energy is $\hbar\Omega(1/2+1/\|D^\dagger f\|^2)$, including the charge.

**Exact shape whenever single.** Require $D\psi=c f$. This forces $\psi_m=c\sqrt m f_m$, giving

$$
P_{\rm exact}=\max |c|^2=\frac{1}{\sum m|f_m|^2}.
$$

Again $\psi_0=0$ is optimal. If the denominator diverges there is no nonzero exact solution. Finite mean input energy further requires $\sum m^2|f_m|^2<\infty$ and costs $\hbar\Omega(1/2+\sum m^2|f_m|^2/\sum m|f_m|^2)$. Allowing a mixture cannot increase this probability since every occupied pure component must have the same projected direction or zero. Both maxima agree only for a single frequency by the equality condition for Cauchy–Schwarz.

For flat $f_m=1/\sqrt M$ on $1,\ldots,M$ the exact yield is $2/(M+1)$ and the target projection is $H_M/M$ with $H_M=\sum_{1\le m\le M}1/m$. A translation in time only adds a linear phase to both preparations. A naive copy $\psi=f$ has target probability $(\sum |f_m|^2/\sqrt m)^2$ and distorts the conditional shape for every multifrequency target.

## Checks and scope

[Explicit hops](orbital.py) construct all the boson vectors in a fermion basis through grade ten. The sea includes every occupied rung that can contribute at that grade. [Cycle checks](orbital-cycles.csv) enumerate every permutation up to grade eight independently. [Constrained numerical optimization](orbital-target.csv) maximizes the real amplitude after fixing overall phase with or without a zero orthogonal component. An initial finite-difference line search failed. Exact linear constraint gradients and a smaller starting vector resolved that error. Both optima agree within $10^{-8}$, including the unequal complex case. The [curves](orbital-data.csv) beyond grade ten use the formulas. No data fit or pulse timing calibration was used.

At grade two the fundamental population is an equal mixture of zero and two after tracing out the other harmonic. For independent background $d$ and efficiency $\eta$, a two-input gate has probability $e^{-d}[(1+d)(1-\eta)^2+2\eta(1-\eta)]$ of **fewer** than two counts. Average with the zero-input expression $e^{-d}(1+d)$. A single quantum maximizes the chance of two counts if entirely in the fundamental. Its probability is $1-e^{-d}[1+d(1-\eta)]$. These are the [fixed test](orbital-protocol.md) predictions. An ordinary wave with a freely chosen noisy counter has no such bound without further calibration. An oscillator prepared directly in $|1_f\rangle$ has unit yield in standard quantum theory. The comparison concerns the restricted electron preparation.
