# 27C · A free clock at a fixed destination

[Physical picture](arrival.md) · [Prior results and protocol](arrival-protocol.md) · [Data and experimental design](arrival-test.md)

## Which endpoint is free?

Take a guide with position $z\in[0,D]$ and require strictly positive forward progress. A laboratory clock is $t$, and $y$ denotes all remaining dynamical coordinates retained in the proposed theory. The entrance event and internal state are fixed. At the exit fix $z=D$ only. The exit clock and $y$ are free. Choose reference units for length and time before combining them. In this section coordinates are dimensionless and primes denote derivatives with respect to position. The intended physical clock rate is elapsed seconds per meter.

Consider a cost $\int F(q,\dot q)\,d\lambda$ for $q=(z,t,y)$, positive, smooth and homogeneous of degree one in the tangent for positive rescalings. Require a positive definite fiber Hessian of $F^2/2$ on the allowed open cone. Assume admissible histories have $dz/d\lambda>0$, $dt/d\lambda>0$ and a smooth interior minimizing velocity as needed below. This is a regular **positive** length. Lorentzian null curves are a different class.

By homogeneity the identical cost in the coordinate $z$ is
$\int_0^D L(z,t,y,t',y')\,dz$ where $L=F((z,t,y),(1,t',y'))$. The velocity Hessian of $L$ is positive definite. Indeed, for $v=(1,t',y')$, write a nonzero variation $w=(0,\eta,\xi)$ as $\alpha v+u$ with $d_vF(u)=0$, using $d_vF(v)=F(v)>0$. The vector $u$ is nonzero. Homogeneity kills the radial component of the Hessian. On $u$,

$$
 d_v^2 F(w,w)=d_v^2 F(u,u)
 =\frac{d_v^2(F^2/2)(u,u)}{F(v)}>0 .
$$

Thus regular lengths lose the radial degeneracy when the forward coordinate parametrizes the path. Take convex velocity slices to infer strict convexity. There can still be a boundary infimum, so this calculation alone does not guarantee attainment.

Write $X=(t,y)$. The natural terminal conditions are $L_{t'}=0,\ L_{y'}=0$. To see the usual free-time condition explicitly, if the original lab-time integrand is $\ell(t,z,y,\dot z,\dot y)$ then $L=t'\ell(t,z,y,1/t',y'/t')$. Consequently $L_{t'}=\ell-\dot z\,\ell_{\dot z}-\dot y\cdot\ell_{\dot y}=-H$ and $L_{y'}=\ell_{\dot y}$. This is the standard free-terminal-time transversality relation under interior variations. A fixed final internal state removes its corresponding condition. No artificial endpoint signal is implied.

## Conditional result and failure cases

Assume smooth attained paths and unique free outputs for every input and subsegment, consistent use of one cost, injectivity of downstream maps on complete states, and composition of those maps at every cut. Assume the local velocity minimizer is interior and smooth. Then [27B](cuts-proof.md#complete-states-at-every-cut) applied to $X$ implies

$$
 X'=b(z,X)=\arg\min_{v} L(z,X,v),\qquad
 L(z,X,b(z,X))=c(z)
$$

on each connected state domain. Equivalently, every suffix must be optimal from its actual starting point. Injectivity identifies that point with the observed exit of the isolated prefix. Free-end transversality now holds at each cut, hence the preferred velocity law and, by the Euler–Lagrange equation, the constant minimized cost. For a static apparatus with translation-invariant clock, free maps take the form $(t,y)\mapsto(t+\tau(y),U(y))$. Composition requires $\tau_{21}(y)=\tau_1(y)+\tau_2(U_1(y))$. The delay can depend on the state. No measured delay distribution follows from this identity.

**How much was put in?** Given any complete smooth drift $b$ with positive clock component, choose a positive quadratic metric $g$ on the joint clock and internal coordinates. The regular length element

$$
 \sqrt{dz^2+g(dX-b\,dz,dX-b\,dz)}
$$

is at least $dz$ on a forward path and has equality exactly for $X'=b$. Every such clock law can be embedded. A drift with nontrivial variation in internal state and a constant positive clock works as well as one with a variable clock. This is the length version of the [known residual construction](cuts-protocol.md). Merely specifying the existence of a regular minimizing geometry does not derive $b$. The simple Euclidean length with no drift has an infimum at $t'=0$ for free times, unattained if strict positive passage of time is imposed.

**Fix an internal destination.** On $0\le z\le1$ use the length element with square
$dz^2+(dt-dz-\kappa\,dy)^2+dy^2$ and initial $(t,y)=(0,0)$. With both final coordinates free the solution has $(t(1),y(1))=(1,0)$. Prescribe $y(1)=\alpha$ instead. The first square involving $dt$ can be set to zero while $y'=\alpha$ minimizes the remaining integral by strict convexity. The clock now reads $1+\kappa\alpha$ provided this is positive. This example changes the endpoint condition. It supplies no distribution over $\alpha$ and does not identify $\alpha$ with a detector at fixed spatial position.

**Earliest arrival.** If a medium imposes $t'\ge n(z)/c_{\rm vac}$ in physical units and equality is admissible along the guide, minimizing elapsed time gives $\int n(z)\,dz/c_{\rm vac}$. The optimum is at a constraint and $L=t'$ has zero Hessian. The regular interior theorem does not apply. This is a one-way nondispersive speed assumption. Null rays ending on a worldline in [Perlick's Theorem 4.2](arrival-protocol.md#prior-work-and-limits) concern stationary arrival and may have multiple extrema. Rays that can turn back in $z$, a fixed transverse coordinate on a detector in open space, and a constraint coupling terminal time to internal state cannot be silently treated as the full free slice.

## What even the mean clock requires

Use an ideal pair of coherent complex envelopes in a single spatial mode. The dimensionless local time is $x=(t-t_{\rm ref})/\sigma$ with $\sigma>0$ the RMS width of input intensity about its center. A zero first moment fixes the reference. Let $g=(2\pi)^{-1/4}\exp(-x^2/4)$ and

$$
 E_h(x)=\frac{g(x)}{\sqrt2}\exp(i h c x^2/2)
 \begin{pmatrix} e^{i u x}\\ e^{-i u x} \end{pmatrix},
 \qquad h\in\{-1,1\}.
$$

Here $c$ is a chirp parameter, unrelated to vacuum speed. $u/\sigma$ is the magnitude of the component angular-frequency offset. The two-component envelopes are normalized to unit energy in this model. A single photon in the two modes uses the same normalized amplitude in the standard narrowband, flat-response photodetection approximation.

**Input equality.** At every $x$ the entire two-by-two matrix $E_h(x)E_h(x)^\dagger$ is independent of $h$. It gives every instantaneous polarization intensity, including the total time law. Write the Fourier transform as $\widehat E(\omega)=\int E(x)e^{i\omega x}dx/\sqrt{2\pi}$. The transform $f_h$ of $g(x)\exp(ihcx^2/2)$ is even with $f_{-}=\overline{f_{+}}$. The two spectral components are $f_h(\omega\pm u)/\sqrt2$. Hence their individual power spectra are identical for the two signs and the spectral polarization at $\omega=0$ is the same. In general the complex off-diagonal spectrum differs. Shifting a constant global phase could never produce this effect. A common **time-dependent** phase is physically observable in an experiment mixing different times.

**Apparatus.** Center each pair of delays about its mean travel time for the calculation. Add a common time at least $(|a|+|b|)\sigma/2$ plus the underlying guide transit in an apparatus. There is no physical negative delay line. Set

$$
 H(x)=E_{h,1}(x-a/2),\quad V(x)=E_{h,2}(x+a/2),\qquad
 B_s(x)=(H(x)+s e^{i\phi}V(x))/\sqrt2,\quad s=\pm1.
$$

The actual output in branch $s$ is $B_s(x-sb/2)$. This preserves energy. Before the second delay, the total first moment is zero because the first section displaces two equal weights oppositely and the mixer is unitary. Shifting a density translates its first moment by the delay times the integrated weight. Thus

$$
 P_+-P_-=2\operatorname{Re}\int H^*(x)e^{i\phi}V(x)\,dx
 =\cos\phi\,\exp[-a^2/8-(2u-hca)^2/2],
 \qquad \bar x_h=\frac{b}{2}(P_+-P_-).
$$

The overlap uses $g(x-a/2)g(x+a/2)=g(x)^2 e^{-a^2/8}$. The residual phase in $H^*V$ is $(hca-2u)x$. Integration is the characteristic function of a standard normal. These dimensionless expressions use the full waveform, with no approximation in $a,b$ within the envelope model.

For $(a,b,c,u,\phi)=(1,2,1,1/2,0)$ the means are 0.88249690 and 0.11943297. Their difference is $e^{-1/8}(1-e^{-2})=0.76306393$. The dimensional shift is that number times $\sigma$. Exchanging the delays in the first section reverses the contrast. Setting $a,b,c$ or $u$ to zero individually erases the contrast, as does a relative phase error of $\pi/2$. These cancellations refer to the **means**. For example with $b=0$ the fractions $P_s$ still distinguish the preparations.

**Information bound.** Any predictor of mean time using only the matched input quantities and identical device data returns the same value $m$ for both signs. Therefore $\max_h|m-\bar x_h|\ge|\bar x_+-\bar x_-|/2=0.38153197$ in RMS units, attained for this pair by the midpoint. Randomized histories with the same law conditional on those quantities have the same obstruction for their conditional mean. The proof does not apply if the device is supplied the chirp label or extra correlations. Instantaneous polarization includes more information than the state of an unpolarized scalar clock. It still falls short.

**Interpretation.** Neither pulse test assumes that the entire dispersed wave can be represented as one arrival variable satisfying the reversible composition premise above. They are separate claims. The first concerns deterministic variational maps in a specified class. The second refutes a proposed compression of the optical input even for predicting one statistic. Pulse reshaping, group delay, a first signal and an individual event remain distinct.
