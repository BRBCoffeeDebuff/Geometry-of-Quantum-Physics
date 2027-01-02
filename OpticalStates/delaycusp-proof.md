# One cusp and a translated control

[Reader](delaycusp.md) · [Checks](delaycusp-check.md) · [Literature and protocol](delaycusp-protocol.md)

## 1. Which cost?

Let $t$ be the common principal-axis variance in [58B §1](fouronly-proof.md), in squared units of half the total. Let $q(\theta)$ be the probability of either rotated meter reading two, averaged over the twelve phase-matched ordered choices. Under the **exact** four-mode assumptions of that study,
$$
q(0)=0,\qquad q(\theta)\ge \frac{t}{2\sqrt3}|\sin(2\theta)|.
$$
Exact darkness, conservation, joint consistency and the ideal six initial rates remain inputs. We compare three distinct geometries.

For an angular record $F(\theta)=(\sqrt{P_\theta(x)})_x$ with finitely many possible records, the least squared slope of a filling on a disk divided by $2\pi$ is
$$
B(F)=\sum_{k\in\mathbb Z}|k|\|F_k\|^2
=\int\!\!\int \frac{\|F(\theta)-F(\phi)\|^2}{4\sin^2((\theta-\phi)/2)}
\frac{d\theta\,d\phi}{(2\pi)^2}.
$$
Expand in angular harmonics, extend each as $r^{|k|}$, and use Parseval. For the second equality integrate the squared finite geometric sum for each harmonic. This is a dimensionless half-order Sobolev cost. Normalization of the vector is only imposed on the rim.

Take the two outcomes with probabilities $q(\theta)=t|\sin(2\theta)|/(2\sqrt3)$ and $1-q(\theta)$ with $0<t\le1/4$. Near a zero, the first root is a smooth factor times $\sqrt{|x|}$. On the same side the singular integrand for $\sqrt x$ becomes $1/(\sqrt x+\sqrt y)^2\le1/(x+y)$ for positive $x,y$. Across the zero it is at most $1/(x+y)$ as well. That bound is locally integrable in two variables. The same proof holds for a one-sided square root and the remaining components of the [limited family](fouronly-check.md), extended periodically by the same sine formula. The ordinary integral of squared angular derivative diverges logarithmically. Finite $B$ alone therefore does not enforce sublinear probability at a prescribed setting. This example is a response-curve counterexample and supplies no extension of 58B to all bases.

## 2. A finite-energy timing channel

Take a physical traveling wave of one polarization in a nondispersive channel with signed amplitude $v$ in square-root power units. Use a fixed reference time. With the Fourier convention of [33G](../ActionScale/boundary-proof.md),
$$
E=\int |\widehat v(\omega)|^2\frac{d\omega}{2\pi},\qquad
d^2(h)=\int \frac{|\widehat v(\omega)|^2}{|\omega|}
\,4\sin^2(\omega h/2)\frac{d\omega}{2\pi}.
$$

$d^2(h)$ is the action of the difference between the pulse and its translation by $h$. It is the minimum Dirichlet integral for the difference of the corresponding field primitives. Even if the action of an isolated pulse diverges at zero frequency, the difference is finite for finite $E$. Two useful formulas are
$$
\boxed{d^2(h)=o(|h|),\qquad
\frac{1}{2\pi}\int_{\mathbb R}\frac{d^2(h)}{h^2}\,dh=E.}
$$

For the first, $4\sin^2(x/2)/|x|$ is bounded by $\min(|x|,4/|x|)$ and tends to zero. Apply dominated convergence to the finite spectral energy measure with $x=\omega h$. For the second, Tonelli and $\int_{\mathbb R}4\sin^2(\omega h/2)\,dh/h^2=2\pi|\omega|$ give the identity. The latter integral follows by Parseval on an interval. Summing independent orthogonal physical channels gives the same result. Only a first spectral moment of the action label is needed. The [earlier speed calculation](../ActionScale/height-proof.md) used a finite squared norm of its derivative.

Require that the only change in what the reader receives is this translation, with $h=\kappa\theta$ and a calibrated $0<\kappa<\infty$ in units of time per radian. Require a local sensitivity bound
$$
q(\theta)\le\Gamma d^2(\kappa\theta)
$$
for one finite, angle-independent $\Gamma$ of inverse action units. It suffices that the squared Hellinger distance between the accessible record laws is so bounded, since an event dark at zero contributes its changed probability to that distance. These assumptions imply $t=0$ by the first formula. The [58B criterion](fouronly-proof.md) then forces the complete occupation law.

If the bound holds only on a finite angular interval $0<a<b\le\pi/4$ the second formula gives
$$
E\ge\frac{t}{2\pi\sqrt3\,\Gamma\kappa}
\int_a^b \frac{\sin(2\theta)}{\theta^2}\,d\theta
\ge\frac{2t}{\pi^2\sqrt3\,\Gamma\kappa}\log(b/a).
$$
Evenness of $d^2$ suffices, and the last bound uses the chord of sine on $[0,\pi/2]$. Energy has units of action divided by time. A finite angular test does not require extrapolating a power law to zero.

## 3. Why translation helps, and an alternative formulation

A single angular curve can be rough at one point. Translation gives the same distance between histories separated by $h$ at **every** starting time, which is why integrating over the boundary still detects the onset.

More generally, suppose normalized controls $z(\alpha)$ in a real Hilbert space have finite disk cost $B(z)$. For each starting angle $\alpha$ allow a fixed compensating setting, held constant while comparing $z(\alpha)$ with $z(\alpha+\theta)$. Suppose this realizes the same reference and shifted double probabilities with
$$
q(\theta)\le C\|z(\alpha+\theta)-z(\alpha)\|^2
$$
uniformly for all starts and for small positive $\theta$. Substitution in the double integral for $B$ forces a logarithmic divergence for $t>0$. The compensation and uniform sensitivity are genuine composition conditions. One need not suppose that the vector itself is the output probability amplitude or that the detector is unitary. Without the common-start condition the example in §1 survives.

## 4. Standard readers and failures

For a coherent control pulse with finite individual action in a fixed channel, the squared overlap with its delayed copy is $\exp(-d^2/\hbar)$ in the usual normalization. A fixed effect $0\le M\le I$ dark on the original pure state annihilates it. The delayed state's component perpendicular to that state has squared norm $1-\exp(-d^2/\hbar)$, an upper bound on the event probability. This gives $\Gamma=1/\hbar$ using ordinary coherent states, their vacuum normalization and the Born rule. A fixed ancillary preparation or fixed downstream dynamics can be folded into the effect. There is no assertion that nonorthogonal program states implement arbitrary exact unitaries on every input.

Here are two independent failures. Write $w(\omega)d\omega$ for the one-sided spectral action measure with total one in the chosen units.

* $w=u e^{-u\omega}$ for $\omega>0$ gives $E=1/u$ and $d^2(h)=2h^2/(u^2+h^2)$. A classical device comparing the waveform to a stored template and firing when $d(h)$ exceeds a random threshold uniform on $[0,1]$ has probability $\min(1,d(h))$. It has a linear onset and violates the quadratic sensitivity premise. The distance is normalized by the square root of the chosen action unit. This construction concerns a binary response only.
* $w=2u/[\pi(1+u^2\omega^2)]$ gives $d^2(h)=2(1-e^{-|h|/u})$ by the cosine transform. The pulse has finite action but infinite energy. Its squared difference already has a linear onset. A finite high-frequency cutoff restores the small-delay result while changing the smallest relevant delay.

Neither pulse model supplies a readout law for all four-mode measurements. The new connection is a conditional incompatibility between the sharp onset and a constrained control channel. It does not derive the sensitivity, calibration or unit of action from the surface.
