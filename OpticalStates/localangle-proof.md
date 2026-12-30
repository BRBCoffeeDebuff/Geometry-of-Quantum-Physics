# 44B · Rigidity by exhausting the distance to an opposite setting

[Explanation](localangle.md) · [Screen](localangle-protocol.md) · [Numerical checks](localangle-check.md)

## Assumptions and result

Let $P(n,t)$ be the unconditional probability of a binary match between settings on $S^2$. Write $\theta(n,t)=\arccos(n\cdot t)$, $K=2P-1$, and $d=\arccos K=2\arcsin\sqrt{1-P}$. These are dimensionless. Assume

1. $P(n,n)=1$ and reciprocity. For any three settings the three distances $d$ obey the triangle inequalities. A positive semidefinite contrast matrix on each triple suffices, since the distances are then angles between three unit vectors. Only the inequalities are used.
2. $d(n,-n)\ge\pi-a$, $0\le a\le\pi$. For an antipodal yes rate at most $b$ take $a=2\arcsin\sqrt b$.
3. For each point $n$ and each unit tangent direction on a great circle $\gamma$ starting there,
$$
 \limsup_{h\downarrow0}\frac{4[1-P(n,\gamma(h))]}{h^2}\le L^2 .
$$
There is no uniform remainder or global differentiability assumption. We use $L\ge0$.

Then, for every pair separated by $\theta$,

$$
 \max(0,\pi-a-L(\pi-\theta))\le d(n,t)\le \min(\pi,L\theta). \tag{1}
$$

In particular $L\ge1-a/\pi$. At $a=0,L=1$ we get $d=\theta$, or $P(n,t)=(1+n\cdot t)/2$. With calibrated complex input pairs $g,h$ these are the usual pure qubit probabilities $|g^\dagger h|^2$ by expansion of the Bloch coordinates. No covariance is imposed. The formula implies a global positive contrast representation afterward.

## Proof

The local condition is equivalent to the corresponding upper bound $L$ on $d(n,\gamma(h))/h$ since $\arcsin u/u\to1$. Parametrize the great semicircle from $n$ through $t$ to $-n$ at unit speed. By the two directional bounds and the reverse triangle inequality, $F(s)=d(n,\gamma(s))$ is continuous with upper right derivative at most $L$ everywhere before the end. Hence $F(v)-F(u)\le L(v-u)$ for $v\ge u$. To see it, subtract $(L+\epsilon)s$. If the resulting function were larger at $v$ than at $u$, it would attain a minimum on $[u,v]$ at some point before $v$, contradicting its strictly negative upper right derivative. Let $\epsilon$ decrease to zero. Apply the estimate on $[0,\theta]$ and $[\theta,\pi]$. This proves (1) without an unjustified interchange of a pointwise limit with a growing partition.

For a finite chain replace each bound $L\Delta s$ by a certified upper bound on that edge's measured angle. For example an actual miss bound $L^2h^2/4\le1$ gives $2\arcsin(Lh/2)$ per edge. This extra finite-step inequality need not follow at a chosen resolution from a limsup with an unknown remainder.

## Attempts to remove premises

* **Allow more sensitivity.** The continuous [plateau](threepoints-proof.md) passes all triple tests and doubles the small angular slope. The common Gram law $K=(n\cdot t)^3$ has slope $\sqrt3$. Both map antipodes correctly. Neither gives the qubit rule.
* **Drop the triangle property.** For $x=n\cdot t$ put $K=x+0.4x(1-x^2)^2$. It is odd, stays in $[-1,1]$ since $x(1-x)(1+x)^2\le1$ on $[0,1]$, and has $K'(1)=1$. Thus the cap is exact. However two equal $\pi/4$ steps have total measured length less than $\pi/2$, the measured separation of the endpoints. At $x=2/5$ the match is 0.756448.
* **Remove opposite calibration.** A constant unit vector has zero speed and passes all Gram tests. Even injective $u(n)=(\sqrt{1-q},\sqrt q\,n)$ for $0<q<1$ gives an admissible speed below one with opposite match probability $1-q$.
* **Check only a finite list of settings.** Write a point in height and longitude as $(z,\phi)$. The sphere map $(z,\phi)\mapsto(z,\phi+c\prod_i(z^2-z_i^2)^2)$ is a smooth longitude twist using the heights in the list. It commutes with antipodes and fixes the tested points and their local first derivatives. Use its output dot product for $K$. For a generic $c$ it changes other pairs. This concerns finite absolute settings. An average over a continuum of starting positions is a different experiment.
* **Check the cap almost everywhere.** Let $C$ be the Cantor staircase. For $0\le\phi\le\pi$ set $H(\phi)=\phi/2+\pi C(\phi/\pi)/2$ and extend by $H(\phi+\pi)=H(\phi)+\pi$. Replace longitude by $H(\phi)$ at unchanged height. This continuous homeomorphism respects antipodes. The metric in latitude $\lambda$ and longitude is $d\lambda^2+\cos^2\lambda\,d\phi^2$. At almost every point $H'=1/2$ so the maximum local speed is one. The output dot product gives a global positive contrast. But along the equator $0$ to $\pi/3$ maps to $0$ to $5\pi/12$, giving 0.62941 instead of 0.75. A singular increase invisible to almost-everywhere differentiation invalidates the proof. Absolute continuity along each tested arc would exclude this example.

## Relation to standard physics

For one fixed analyzer the Bernoulli Fisher information away from the endpoints is $(P')^2/[P(1-P)]$, the square of the derivative of the measured angle where it exists. The calibration here probes only the matched end of each **different** analyzer. Bounding the Fisher information along the entire curve for one analyzer is another, established sufficient route using [statistical distance](localangle-protocol.md). A standard unitary qubit rotation through $h$ acts on amplitudes at half-angle. Projection gives power loss $\sin^2(h/2)$. Using it as the probability of a missed binary match already assumes a readout law. A quantum speed bound with a specified generator, Hilbert norm and Born readout does not independently explain that law.
