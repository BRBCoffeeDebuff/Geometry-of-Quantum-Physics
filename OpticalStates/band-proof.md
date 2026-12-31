# 39A · An integrated transfer bound for the full ladder

[Reader](band.md) · [Prior bounds and assumptions](band-protocol.md) · [Checks](band-check.md)

## Statement

Use [38Z](unwrapped-proof.md) units and one initial photon. For a fixed starting offset $q$ let $p(q)$ be the probability of ending with zero photons and receiver momentum $q+1$. Use one prescribed bounded piecewise smooth complex envelope $v$ on a finite interval $[0,T]$, identical for every $q$. Write $F=\int_0^T|v|^2dt$. With the kinetic law and single-harmonic exchange of 38Z,

$$
\int_{\mathbb R}-\log(1-p(q))\,dq\le\pi F.
$$

The momentum label here is extended to any real value for the calculation. The experiment only needs its chosen band. The measure is in units of the assumed momentum step, with time in $\hbar/E_0$ and $v$ in units of $E_0$ in the dimensionless Hamiltonian. In particular the factor two in the detuning matters.

For a uniform band of width $W>0$, convexity gives

$$
-\log(1-\overline p)\le \frac{\pi F}{W}.
$$

More generally a bounded probability density $f$ gives $-\log(1-\overline p_f)\le\pi F\|f\|_\infty$. No band of positive measure admits perfect transfer at finite $F$. Atoms in the preparation escape this argument. A random pulse drawn independently of the offset obeys the same mean bound with expected $F$ by concavity.

## Step 1. Look at the other initial state

Use photon number $n=1-k\ge0$. After subtracting the energy of $n=0$, the equations are

$$
i\dot z_n=[n(n-1)-2qn]z_n
-v(t)\sqrt{n+1}\,z_{n+1}-\overline{v(t)}\sqrt n\,z_{n-1}.
$$

First cut the ladder at $M\ge1$ and suppress the upper link. On real $q$ the propagator $U(q)$ is unitary. The desired probability $p_M=|U_{01}|^2$ is bounded by $1-|A|^2$, where $A(q)=U_{00}(q)$. This follows from the **row** norm. In a two-state model it is equality. Here the omitted terms are the other incoming channels in the same row.

## Step 2. Continue into the upper half-plane

Allow $q=x+iy$, $y>0$, and keep $v,\bar v$ fixed. The finite-dimensional propagator is entire in $q$ by its time-ordered series. Evolve from $n=0$. Then

$$
\frac{d}{dt}\|z\|^2=-4y\sum_n n|z_n|^2.
$$

Consequently $|A|\le1$ throughout this half-plane. The zero-photon state is at the extreme end of the slopes. An initial state in the middle would not yield this contraction after subtracting its own energy.

At $q=iy$ variation of constants gives, writing $z_2=0$ for $M=1$,

$$
z_1(t)=i\int_0^t e^{-2y(t-s)}
[\bar v(s)z_0(s)+\sqrt2 v(s)z_2(s)]\,ds,\qquad \dot z_0=i v z_1.
$$

Contraction bounds $z_1=O(1/y)$ uniformly in time. The equation for $z_2$ gives $O(1/y)$ as well by its $4y$ damping, even bounding $z_3$ by one. Thus $z_0=1+O(1/y)$. The kernel $2y e^{-2yu}$ on $u\ge0$ is a one-sided approximate identity. At continuity points inside the pulse, $2y z_1(t)\to i\bar v(t)$, uniformly bounded for dominated integration. Hence

$$
2y(A(iy)-1)\to-F,\qquad -2y\log|A(iy)|\to F .
$$

## Step 3. Recover a boundary inequality

For $A(iy)\ne0$ the submean inequality for $\log|A|$ gives

$$
\int_{\mathbb R}\frac{y}{\pi(x^2+y^2)}[-\log |A(x)|]\,dx
\le -\log |A(iy)|.
$$

Indeed map the unit disk by $w\mapsto iy(1+w)/(1-w)$, use the log submean on circles of radius below one and apply Fatou to the nonnegative negative log. The boundary angular measure becomes the displayed kernel. The missing point at infinity has zero measure. Zeros can only make the inequality looser. This argument needs neither a zero-free half-plane nor a reconstruction of the pulse.

Multiply by $2\pi y$ and send $y$ to infinity. Monotone convergence on the left, Step 2 on the right and the row bound give

$$
\int-\log(1-p_M(x))\,dx
\ \le\ \int-\log |A(x)|^2\,dx
\ \le\ \pi F .
$$

## Step 4. Remove the cutoff

At fixed **real** $q$, pass to the diagonal interaction picture. Starting at photon number $j$, the terms of order $r$ in the time-ordered series are bounded in norm, uniformly over cutoffs, by

$$
\frac{(2\int_0^T|v|dt)^r}{r!}
\sqrt{\frac{(j+r)!}{j!}}.
$$

There are at most $2^r$ paths, each step raises the largest possible index by at most one and the diagonal factors have modulus one. The series converges by the ratio test. Each term stabilizes once $M\ge j+r$. This constructs the strong limit on finite sequences, and hence on the whole space by unitarity of the approximants extended with free diagonal evolution. The same argument for the adjoints gives a unitary limit. In particular $p_M(q)\to p(q)$. Fatou transfers the bound to the full ladder. There is no interchange of an infinite-ladder limit with the complex-asymptotic calculation.

## Consequences and controls

For $|v|\le g$ a target $\overline p\ge1-\epsilon$ requires $T\ge W\log(1/\epsilon)/(\pi g^2)$. Holding pulse area $gT$ bounded while sending $g\to0$ therefore fails for a fixed uniform band, whatever the prescribed phase. For any fixed absolutely continuous preparation the success probability also vanishes as $F\to0$. Truncate the density to a bounded function, apply $\int p\le\pi F$ and bound the omitted part by its mass.

There is also a length cost for pure packets. Recenter $\theta=i\partial_q$ by a linear phase so $\|\psi'\|_2=\sigma_\theta$. For a normalized $H^1$ amplitude integrate $(|\psi|^2)'$ to a point from both infinities and average the absolute bounds. Cauchy–Schwarz gives $\||\psi|^2\|_\infty\le\sigma_\theta$. Thus

$$
\pi F\sigma_\theta\ge -\log(1-\overline p).
$$

This general control bound and the sharper rectangular asymptotic in 38Z have different scopes. Neither fixes an absolute action scale.

For $v=a(t)e^{-i\phi(t)}$ with real $a$, set $z_n=e^{in\phi}b_n$. The diagonal becomes $n(n-1)+(\dot\phi-2q)n$ and the real link is $-a\sqrt{n+1}$. Choosing $\dot\phi=2q$ separately on each trial reproduces the response at rest for all offsets. This violates the common-envelope hypothesis. In particular an offset-dependent signal hidden in feedback can invalidate application of the bound. A successful transfer changes total bare energy by $2q$ in these units. For a driven system, integrating $\langle\partial_t H\rangle$ with jumps included accounts for the mean change. The norm $F$ by itself is neither that work nor the incident photon energy.

The analytic method is standard scattering theory. The limited claim here is its concrete application to the one-photon exchange with the opposite incoming column and infinitely many accessible backward steps. The choice of quantum kinematics, the coupling and the recorded event remain external to the boundary argument.
