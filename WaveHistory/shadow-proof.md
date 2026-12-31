# 27L · Exact distance to the nearest planar projection

[Reader first](shadow.md) · [Originality screen](shadow-protocol.md) · [Reproduction and measurement](shadow-test.md)

## Statements and domains

Let $\varphi$ be the standard normal density. With vacuum RMS one, the oscillator vacuum has wavefunction $\sqrt{\varphi(x)}$ and its first excitation has $x\sqrt{\varphi(x)}$ up to phase. Each is a number state, so rotation leaves the distribution unchanged. Pure loss with survival $\eta$ maps one to the mixture with projection density

$$
p_\eta(x)=\varphi(x)(1-\eta+\eta x^2),\qquad 0\le\eta\le 1.
$$

Classical competitors are **all** probability measures for $(u,v)=2(\Re Z,\Im Z)$, independent of the subsequent uniform angle $\theta\in[0,2\pi)$. The recorded $X=u\cos\theta+v\sin\theta$ uses the opposite sign convention for phase from $2\Re(Ze^{i\theta})$, immaterial on a uniform circle. Conditioning on any earlier tag is allowed. The measure may have atoms, arbitrarily long tails and no finite moments. Given $t=u^2+v^2>0$ the projection has density

$$
K_t(x)=\frac{\mathbf 1_{\{|x|<\sqrt t\}}}{\pi\sqrt{t-x^2}}
$$

on its support, by a change of angle. $K_0$ is a point mass at zero. Every mixture is attainable by uniform directions at the desired radii.

**Result.** In total variation, defined as $\sup_E |P(E)-Q(E)|$, the minimum distance to these projections is zero through $\eta=1/2$. Above $1/2$ it is

$$
\Delta_\eta=2\int_a^b d(x)\,dx>0
$$

with the two scalar roots and $d$ given below. The closest law of squared radii is unique. Keeping the angle with the signed reading gives the same minimum distance. This is an optimum over classical planar distributions. No quantum positivity restriction is imposed on them.

## Construct a matching competitor

Integrating the following signed density over $v$ gives exactly the target. Its integral in the plane is one.

$$
F(u,v)=\varphi(u)\varphi(v)[1-2\eta+\eta(u^2+v^2)],\qquad
w(t)=\tfrac12 e^{-t/2}(1-2\eta+\eta t).
$$

Here $w$ is the corresponding density in squared radius, including the polar Jacobian. When $\eta\le1/2$, $F$ itself works, including the Gaussian vacuum at zero efficiency.

Otherwise $w$ is negative up to $t_0=2-1/\eta$ and positive thereafter. Its tail integral is $(1+\eta t)e^{-t/2}$. This increases from one up to $t_0$ and then decreases to zero. Hence there is exactly one $B>0$ with

$$
(1+\eta B)e^{-B/2}=1,\qquad b=\sqrt B,\qquad B>t_0.
$$

**Remove the whole disk** $t<B$. Its total signed mass is zero. Keeping the exterior gives a positive probability law with no rescaling. Write $q$ for its projection and $d=p_\eta-q$. For $|x|\ge b$, $d(x)=0$. For $|x|<b$, integrate over $|v|<h=\sqrt{B-x^2}$ to obtain

$$
d(x)=\int_{x^2}^{B} \frac{w(t)}{\pi\sqrt{t-x^2}}\,dt
=p_\eta(x)\operatorname{erf}(h/\sqrt2)-2\eta h\varphi(0)\varphi(b).
$$

There is a unique sign change on $[0,b)$. To see this, put $y=x^2$, $\ell(u)=e^{-u/2}/\sqrt u$ for $u>0$ and let $m(T)$ be the mean of $u$ under $\ell$ restricted and normalized on $(0,T)$. The integral has the sign of $y-t_0+m(B-y)$. Since $\ell$ strictly decreases,

$$
m'(T)=\frac{\ell(T)[T-m(T)]}{\int_0^T\ell(u)\,du}<1.
$$

The expression determining the sign therefore strictly increases in $y$. It is positive at $t_0$ and must be negative at zero because $\int d=0$. Set $a$ equal to the unique root $d(a)=0$ in $(0,\sqrt{t_0})$. Exactly the two bands $a<|x|<b$ have surplus density. This proves the proposed distance is **attained by this competitor**. To exclude a closer one requires a further step.

## The ruler score

Put $c=(2/\pi)\arccos(a/b)$ and $r=|x|$. For $\eta>1/2$ define

$$
g(x)=
\begin{cases}
0 & r\le a,\\
1 & a<r\le b,\\
\displaystyle\frac{2}{\pi}\arctan\!\left(\frac r a\sqrt{\frac{b^2-a^2}{r^2-b^2}}\right) & r>b.
\end{cases}
$$

Thus $0\le g\le1$. It drops continuously from one toward $c$ beyond $b$. The mean for a fixed squared radius is exactly

$$
L(t)=\begin{cases}
0&t\le a^2,\\
(2/\pi)\arccos(a/\sqrt t)&a^2<t<B,\\
c&t\ge B.
\end{cases}
$$

Here is how to find and verify the tail of the score. A simple threshold at $a$ gives the middle line. Freeze this angular mean when it reaches $c$. Invert that desired mean by taking

$$
g(\sqrt y)=\sqrt y\int_0^y \frac{L'(s)}{\sqrt{y-s}}\,ds.
$$

Only $a^2<s<B$ contributes, with $L'(s)=a/(\pi s\sqrt{s-a^2})$. Substitution $s=a^2+(y-a^2)\sin^2\alpha$ gives the expression above, with the upper endpoint clipped at $B$. Conversely, substitute into the angular mean

$$
\int g\,dK_t=\frac1\pi\int_0^t\frac{g(\sqrt y)}{\sqrt{y(t-y)}}\,dy=L(t).
$$

Interchanging nonnegative integrals leaves $\int_s^t [(t-y)(y-s)]^{-1/2}dy=\pi$ and $L(0)=0$. At $t=0$ check the atom directly.

Consequently **every** classical mixture scores at most $c$. The proposed exterior mixture attains it. Also $\int g(p_\eta-q)=\int d_+=\Delta_\eta$ because $g$ is exactly one on the surplus and zero on the deficit. A score in $[0,1]$ has mean difference at most total variation, as follows by integrating its level sets. So no competitor is closer and no other bounded score has a greater gap against all competitors. This need not maximize statistical power at a specified number of trials.

## What is unique?

Every minimizing competitor must saturate the cap, hence must have $t\ge B$ almost surely. On $|x|>b$ the score is strictly between zero and one. Equality of score difference with total variation requires exact agreement with $p_\eta$ there, hence with $q$. For a radius mixture with projected density $f$, Tonelli's theorem and the same integral identity give

$$
\int_y^\infty\frac{f(\sqrt x)}{\sqrt{x-y}}\,dx=\Pr(t>y),\qquad y>0.
$$

Taking $y\ge B$ recovers the entire exterior tail, including its mass one at $y=B$ for the optimum. This proves uniqueness of the radial law. The same inversion at all positive $y$ works for the zero-distance case, with any atom at zero fixed by normalization. Unobserved orientations are free when the angle is averaged away. Keeping the angle can only increase the minimum by data processing. The isotropic competitor has the same conditional projection at every angle, attaining equality.

## Attempts to break it

* A simple interval $l<|x|<h$ scores at most $(2/\pi)\arccos(l/h)$ for classical arrows. The angular fraction increases up to radius $h$ and then decreases because $\arccos(l/r)-\arccos(h/r)$ decreases for $r>h$. With $l=0.5,h=3.5$ its excess is only 0.03653 at 95% survival and negative at 80%. A threshold alone fails since any sufficiently long arrow can nearly always exceed it.
* As noted by [Semenov and Klimov, §5.3](https://arxiv.org/pdf/2009.05843#page=11), two axes can always be simulated. For two distinct axes, take independent target readings and solve the two linear equations for $(u,v)$ before the choice. Both marginals are then exact. This is a direct failure of a finite-angle extrapolation. If the angle is leaked, even infinitely many axes are helpless. A source can draw the target scalar and align its arrow.
* Changing units rescales $a,b$ with the data. A single common unknown gain does not invalidate the classical score cap for any fixed positive $a<b$. The quantum gap requires a known gain, loss and state. Nonlinear response, setting-dependent disturbance, and changing the scoring rule after inspecting the data require a separate comparison.
