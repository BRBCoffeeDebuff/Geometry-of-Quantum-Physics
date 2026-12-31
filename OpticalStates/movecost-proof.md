# A sharp comparison of two event probabilities after Gaussian smoothing

[Reader](movecost.md) · [Checks](movecost-check.md) · [Literature and protocol](movecost-protocol.md)

## Experiment

Let $P_0,P_1$ be the blank and pulse input distributions in arbitrary finite dimension. An attenuator with intensity transmission $0<t<1$ gives the reader $\sqrt t\,X+\sqrt{1-t}\,G$ for $G$ independent standard Gaussian. Use the same positive response $w\in[0,1]$ on both trials. All information passes through this transformation. Input laws need not be translations or Gaussian, and can be singular. Set
$$
 B=\inf_\pi E_\pi\|X_1-X_0\|^2,\qquad U=tB/(1-t)
$$
over couplings of the two input laws. The argument only needs a finite-cost coupling. It also applies to countably many standard normal coordinates when coupled differences are square summable almost surely, using the Gaussian translation formula along each such difference. One may equivalently first restrict the test to finitely many coordinates and approximate any event using conditional expectations under the average of the two output laws.

## A weighted test and its best envelope

For $k>1$ let $b=\log k$. Define
$$
 H(r)=\Phi(r/2-b/r)-k\Phi(-r/2-b/r),\quad H(0)=0.
$$
For a fixed pair of inputs normalized by output noise, the largest excess of pulse probability over $k$ times blank probability is $H(r)$, where $r$ is their separation. Threshold the normal component along the shift at $r/2+b/r$. This is the [standard Gaussian testing identity](movecost-protocol.md). For any coupling,
$$
 y-kx\le E H\left(\sqrt{t/(1-t)}\|X_1-X_0\|\right).
$$

Put $P(u)=H(\sqrt u)$. Its least concave majorant is the straight line from the origin tangent at $u_*=r_*^2$, followed by $P$ itself, where $r_*H'(r_*)=2H(r_*)$. Indeed $H'(r)=\phi(r/2-b/r)$ by cancellation. Up to a positive constant
$$
 P'(u)=u^{-1/2}e^{-u/8-b^2/(2u)}.
$$
Its derivative changes from positive to negative at $u=2(\sqrt{1+b^2}-1)$. Consequently $uP'(u)-P(u)$ increases from zero and then decreases to $-1$, crossing once. This proves the tangent description. Jensen and an infimizing sequence of couplings give $y-kx\le\widehat P(U)$, with $\widehat P$ that majorant. A simpler global upper bound is $k x+B t H(r_*)/((1-t)r_*^2)$ for $y$.

At $k=5$, the [rational calculation](movecost.py) brackets $r_*$ between 1.96845 and 1.96846. Monotonicity of $H$ gives
$$
 0.09993 < H(r_*)/r_*^2 < 0.1 .
$$
The check uses the positive series for $2\operatorname{atanh}(2/3)=\log 5$ with geometric remainder and alternating exponential and Gaussian integral series. Thus the rounded rule in the reader's note errs conservatively.

## Sharpness over arbitrary input laws

Work on a single line in output noise units, with $U>0$. Set $r=\max(\sqrt U,r_*)$, $a=U/r^2$. For the blank take mass $a$ at zero and $1-a$ at $-L$. For the pulse move the zero mass to $r$, keeping the other mass fixed. Before attenuation multiply these coordinates by $\sqrt{(1-t)/t}$. This monotone coupling is optimal in one dimension by uncrossing, so the transport budget is exact. Threshold after noise at $r/2+b/r$. As $L\to\infty$ the shared component stops firing and the excess tends to $a H(r)=\widehat P(U)$. For $a=1$ no limiting step is necessary. The remote atom allows an arbitrarily large common background. This construction need not describe a Gaussian optical blank.

For a specified small blank rate $0<x<\Phi(-\sqrt U/2)$, choose $k$ so that
$$
 a\Phi(-r/2-\log(k)/r)=x.
$$
The left side is continuous for $k>1$, tends to zero at infinity and tends to $\Phi(-\sqrt U/2)$ as $k\downarrow1$. For the latter, $r_*\to0$ because at $k=1$ the derivative of $P$ is strictly decreasing and the tangent equation has no positive solution. More explicitly, for each fixed $u>0$, $uP'(u)-P(u)$ is negative for $k$ close enough to 1. Existence follows. If needed, independently thin the event for finite $L$ to restore blank rate exactly. Its power approaches $kx+\widehat P(U)$, giving the sharp supremum when the input distributions are arbitrary. At $x=0.01,U=8/7$ this gives $k\simeq5.13002$, $a\simeq0.28871$, pulse supremum 0.164178. The choice $k=5$ and rounded slope suffices to discriminate.

## Which geometric cost does this test?

For a [harmonic mean displacement](extralight-proof.md) with input $u=A/a_{\rm phys}$, the squared whitened norm is $4u$. Coupling by the same noise attains this, and the difference of the means gives a matching lower bound. If signal-specific writing with random zero-edge profiles is allowed on the same blank and their mean Dirichlet cost is $D$, the same coupling gives $B\le4u+2D/a_{\rm phys}$ by orthogonality. The bound is available only if that budget or an equivalent one is independently established. Even an arbitrary noise-dependent change can be used in the coupling if its mean squared norm is controlled and the unused port is fresh.

At $t=1/8$, $x=0.01$, $y=1-0.99e^{-0.2}$ the simple test requires $B\ge9.76195$. For $u=2$ the corresponding excess $D/a_{\rm phys}$ must be at least 0.88097 under that coupling. These are costs of changing a distribution. They do not impose an action spacing. Letting the source write a larger change, using side information or manipulating the unused port can evade the test.
