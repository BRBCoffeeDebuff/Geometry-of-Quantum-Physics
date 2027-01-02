# 63H · The shortest returning pulse solves a clamped beam problem

[Index](README.md) · [Prior work and test design](beam-protocol.md) · [Program](beam.py) · [Data](beam-data.csv) · [Independent polynomial solver](beam-ritz.csv) · [Inputs](beam-series.csv) · [Replay](README.md#replay)

If one fixed resonance must empty exactly for either gap and send back two perpendicular waves, **how quickly can it finish?** In the lossless envelope model the shortest duration times the angular frequency difference is about **8.29458**. The [squared-sine construction](scatter.md) needed 8.47966. It was already within 2.3% of the optimum.

Imagine a strip fixed flat at both ends. Bending it sharply costs something. So does tilting it away from horizontal. Minimizing both costs leads to the lowest vibration mode of a taut beam. Here the horizontal coordinate is **time**. A helper waveform plays the part of the strip. It must start and finish flat because both possible resonators have to empty. Its derivatives produce the pulse actually sent.

![Three incident pulses and the time needed to empty the contact with two orthogonal outputs. The smooth-edge design nearly reaches the ideal lower limit](beam.png)

The model allows an ideal pulse to turn on abruptly. Requiring the incident wave to join continuously to zero prevents attainment. The same lower limit can still be approached with **exactly** empty final resonators and orthogonal outgoing envelopes. One example takes 8.32212. Shorter transitions demand more bandwidth.

## Every candidate is included

Keep exactly [63G](scatter.md). Write $a=\Delta/2>0$ and let $\kappa>0$ be an adjustable amplitude decay rate. One normalized complex input $f\in L^2[0,T]$, no bypass or separate reference mode, one fixed lossless pole, both stored amplitudes initially and finally zero. The two reflected modes must have zero inner product on this interval. Perfect discrimination of two pure states by a common measurement is equivalent to orthogonality. Arbitrary phase-sensitive measurement of the completed modes is allowed. Neither the source preparation time nor receiver processing time is optimized.

For any such input define
$$
u=\frac{z_- -z_+}{2ia\sqrt{2\kappa}} .
$$
By the two evolution equations $(\partial_t+\kappa)u=(z_-+z_+)/(2\sqrt{2\kappa})$. Thus $u,u'$ vanish at both ends and $u''\in L^2$. Conversely any nonzero such function gives the [standard derivative input](scatter-protocol.md)
$$
f=[(\partial_t+\kappa)^2+a^2]u,\qquad
y_\pm=u''+(a^2-\kappa^2)u\pm 2i\kappa a u
$$
after a common normalization. No input satisfying both resets was excluded.

These identities allow **complex** $u$. Integration by parts still gives $\langle u,u''\rangle=-\|u'\|^2$ real. Taking the real and imaginary parts of $\langle y_+,y_-\rangle=0$ therefore gives exactly
$$
\frac{\|u'\|^2}{\|u\|^2}=a^2-\kappa^2,\qquad
\frac{\|u''\|^2}{\|u\|^2}=(a^2+\kappa^2)^2.
$$
Real $u$ also gives identical instantaneous intensities. That extra condition is not imposed in the minimization.

On $-1/2\le x\le1/2$ set $v(x)=u(T(x+1/2))$ and define $A=\|v'\|^2/\|v\|^2,\ B=\|v''\|^2/\|v\|^2$. The two design equations are
$$
\boxed{(\Delta T)^2=2(A+\sqrt B),\qquad
(\kappa T)^2=(\sqrt B-A)/2.}
$$
The second expression is strictly positive by Cauchy–Schwarz. Equality would make $v''$ proportional to $v$ with zero initial value and slope, forcing the zero solution. Every nonzero clamped shape thus specifies a valid tuning. Minimizing the first expression solves the full duration problem.

## Reduction to a beam and a scalar minimum

Use $2\sqrt B=\min_{\rho>0}(B/\rho+\rho)$. The infimum over shape and $\rho$ can be taken in either order. At fixed $\rho$ minimize
$$
\frac{\|v''\|^2+2\rho\|v'\|^2+\rho^2\|v\|^2}{\rho\|v\|^2}.
$$
This is the [clamped beam Rayleigh quotient](beam-protocol.md) with a constant shift and rescaling. A normalized minimizing sequence is bounded in $H^2$ and has a weakly converging subsequence converging strongly in $L^2$ on the finite interval. The clamped conditions persist. Weak lower semicontinuity yields a minimizer. By variation it solves $(\partial_x^2-\rho)^2 v=\mu v$, with $\mu>\rho^2$. Real and imaginary parts carry the same operator. A complex phase variation cannot lower the minimum.

Put $p^2=\sqrt\mu-\rho$, $q^2=\sqrt\mu+\rho$. Reflection splits the solutions into even and odd ones. Even solutions require
$$
-p\tan(p/2)=q\tanh(q/2),\qquad q=\sqrt{p^2+2\rho}.
$$
The first even root lies uniquely in $(\pi,2\pi)$. The left side is strictly decreasing there from infinity to zero and the right side increases. Below $\pi$ the signs exclude a root. An odd solution would require $p\cot(p/2)=q\coth(q/2)$, impossible below $2\pi$ because the left side is at most 2 and the right side greater than 2. Checking the undivided boundary equations at the poles gives no extra root. Thus the first mode is simple with
$$
v(x)=\cos(px)-\frac{\cos(p/2)}{\cosh(q/2)}\cosh(qx).
$$

### Why there is only one best tension

Let $A_0(p)=-p\tan(p/2)$ and $B_0(q)=q\tanh(q/2)$. Parameterize the first branch by $q$ starting at the zero-tension point $q=p$ and increasing to infinity. The objective for $\Delta T$ is
$$
S(q)=\frac{p^2+q^2}{\sqrt{2(q^2-p^2)}}.
$$
It diverges at both extremes. Here $p'=B_0'/A_0'<0$ and $p''>0$. In fact $A_0''=\sec^2(p/2)(A_0/2-1)>0$ and $B_0''=\mathrm{sech}^2(q/2)(1-B_0/2)<0$ since $q>\pi$ gives $B_0>2$. Differentiate the implicit equation twice.

With $s=q/p>1$, the sign of $S'(q)$ is the sign of
$$
\frac{s(s^2-3)}{3s^2-1}+p'(q).
$$
The rational term has derivative $3(s^2+1)^2/(3s^2-1)^2>0$ and $s$ increases. The sum starts negative and eventually becomes positive. The unique zero fixes the global minimum. One may select the root by bisection alone. This proof of uniqueness does not depend on numerical optimization.

## Edges and a worked example

The root gives $p\simeq4.10266658$, $q\simeq7.87614465$, $\rho\simeq22.60089075$ and
$$
\Delta T\simeq8.29458075,\qquad \kappa/\Delta\simeq0.28018027 .
$$
The helper is real up to one constant phase. Identical direct time histograms are therefore possible at the optimum. At an endpoint $v''=-(p^2+q^2)\cos(p/2)\ne0$. The optimal incident envelope has a jump when extended by zero. Simplicity of the minimizing eigenmode rules out a continuous incident waveform attaining this time.

To approach it, multiply the helper by $1-\max(0,1-d/\epsilon)^3$ with $d=1/2-|x|$. Near either endpoint $v=O(d^2)$ and $v'=O(d)$. Thus the second derivative changes by a bounded amount only in layers of width $\epsilon$. The modified helper converges in $H^2$ and has zero second derivative at each endpoint. Retune $T,\kappa$ by the boxed equations. For each positive small width the incident waveform is continuous with square-integrable first derivative, hence finite second frequency moment. The construction gives no common bandwidth bound as $\epsilon$ shrinks. Compactly supported infinitely differentiable trial functions can also approximate the clamped shape in $H^2$.

At $\Delta=1$ and $\epsilon=0.02$, take $T=8.32211558$ and $\kappa=0.28217356$ to the precision shown. The peak down probability is about 0.428 and the integrated absence 1.772 in these units. A fourth power of sine that failed at [63G's original tuning](scatter-data.csv) succeeds after retuning to $T=10.98250,\kappa=0.25093$. Exact return by itself had left the duration and linewidth unresolved.

## Independent checks and risk

Run **python3 -B beam.py** here. A separate [Rayleigh–Ritz calculation](beam-ritz.csv) uses clamped polynomials $(1-4x^2)^2$ times Legendre polynomials, Gaussian quadrature and a generalized eigenvalue solver. Nine basis functions give agreement better than $10^{-8}$ in duration. Slightly negative differences near $10^{-12}$ for larger bases reflect floating-point error. The displayed numerical roots are estimates. [Direct propagation](beam-data.csv) starts both resonators empty and computes output overlap and storage from the incident waveform by DOP853. Doubling both detunings and the linewidth halves the time. A complex tilt $e^{2ix}$ raises the optimized duration for that shape to 9.40843. A 0.03 linewidth error on the shortest design leaves overlap 0.08248 on the measured interval. A 0.05 carrier offset leaves final absence as high as 0.00346. Peak estimates use a grid and are not certified maxima.

Preselect the continuous $\epsilon=0.02$ design. Test final absence and projection onto the designed low-gap output for each of two known alternatives. Ideal rates are $(0,1)$ and $(0,0)$. Independently calibrate envelope, gap, linewidth, clock, direct reflection, stored fraction, coherent template conversion and failed-read bias. Use 10,000 independent trials per rate. At absolute bias below 0.005 reject this tuned pulse model if any absolute discrepancy exceeds $0.005+\sqrt{\log(8000)/20000}$, about 0.0262, giving a family sampling risk of at most 0.001. Retain missed events by a predetermined rule. The proposed precision cannot resolve some of the small control errors. A finite set of accurate rates does not establish *exact* orthogonality or emptying, so it cannot by itself refute the exact-time theorem.

This is a geometric minimum for an engineered pulse in a single-pole envelope model. A classical mode projection gives the same normalized intensity. We still supply a probe and a coherent receiver. The analogy with a beam concerns a variational equation on the time interval. It introduces no physical beam inside the detector, extra spacetime dimension or law selecting a single event.
