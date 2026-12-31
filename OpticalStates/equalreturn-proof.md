# 44G · Rigidity from equal phase returns

[Read first](equalreturn.md) · [Literature and design](equalreturn-protocol.md) · [Verification](equalreturn-check.md)

## Two different physical premises

Fix the incident action $s>0$ and an independently calibrated phase conversion $a>0$, both in action units. Split into two arms with normalized wave amplitudes $(\sqrt p,\sqrt{1-p})$. A phase change $\phi$ on the first and inverse mixing leave the input wave with complex coefficient $1-p+p e^{i\phi}$. The **displaced fraction** is
$$
 d=1-|1-p+p e^{i\phi}|^2=4p(1-p)\sin^2(\phi/2).
$$
This is the squared sine of the angle between rays in the two-mode wave space, using the normalized [boundary norm](../ActionScale/boundary-proof.md). It is also the fraction in the initially blank channel of a classical lossless interferometer. The norm can be measured entirely on wave histories. There is no propagation through a proposed extra time axis in this derivation.

In one experiment, directly measure $X,s-X$ in the arms. Assume $0\le X\le s$, with $X=0$ at $p=0$ and $X=s$ at $p=1$. In a second experiment with the same preparation leave the arms unmeasured. Apply the phase and reverse the mixing. Let $R(p,\phi)$ denote probability of a full return. Assume for all settings

$$
 \underbrace{\left|E_p e^{i\phi X/a}\right|^2}_{\text{from the reading histogram}}
 =R(p,\phi)=\underbrace{G(d)}_{\text{same for equal wave displacements}}. \tag{1}
$$

The left equality is a **phase law** connecting two experiments. It is familiar if $X/a$ is the generator of the phase and return is projection onto a pure initial state. That rationale uses quantum mechanics. The right equality is a **symmetry**. It says the apparatus retains no other memory relevant to the return event. We assume neither a functional form for $G$ nor that the return is a classical intensity. We can use (1) simply as a test on histograms by eliminating $R$. This gives no derivation of the phase law itself.

## Statement

Require continuity of $P_p=\operatorname{law}(X)$ in total variation on $[0,1]$ and at every interior point the additional regularity
$$
 \|P_{p+h}-P_p\|_{\rm TV}=o(\sqrt{|h|}). \tag{2}
$$
In particular, local absolute continuity of the square-root probability vector with locally square-integrable speed suffices by Cauchy–Schwarz on a shrinking interval and the Hellinger bound on total variation. Any locally Lipschitz family works. **No prescribed speed, variance, mean share or exclusion of extra zeros is required.**

Then $s/a=n$ is a positive integer and
$$
 X/a\ \sim\ \mathrm{Binomial}(n,p),\qquad R(p,\phi)=(1-d)^n .
$$
Conversely these histograms and this return obey all the conditions. This converse is for a fixed total. It makes no assertion about a mixture measured without resolving its total.

## 1. A complete turn fixes the possible spacings

From $\phi=0$ we have $G(0)=1$. At $\phi=2\pi$ equality in the triangle inequality gives $e^{2\pi iX/a}$ constant almost surely at each $p$. Thus the law is supported on a translate of $a\mathbb Z$. Different translates are disjoint, giving total variation one. Continuity makes the translate locally constant, hence constant by connectedness. The endpoints give the claimed integer total and zero shift. This is precisely where the action conversion enters. It was a parameter of (1).

Write $H_p(z)=\sum_{j=0}^n P_p(X=aj)z^j$. Its coefficients are continuous, $H_p(1)=1$, $H_0(z)=1$, $H_1(z)=z^n$. On the unit circle the squared magnitude is $H_p(z)H_p(1/z)$. At $p=1/2$ this symmetric Laurent polynomial is a polynomial of degree at most $n$ in $(2-z-1/z)/4$, since $z^j+z^{-j}$ is a polynomial in $z+z^{-1}$. This defines $G$ everywhere on $[0,1]$. Equality on the circle then gives the Laurent identity for all nonzero complex $z$,
$$
 H_p(z)H_p(1/z)=G\big(p(1-p)(2-z-1/z)\big). \tag{3}
$$

## 2. An early zero would force a square-root singularity

Suppose the first zero of $G$ in $[0,1)$ is $d_*>0$, with multiplicity $m$. Choose $b<1/2$ with $4b(1-b)=d_*$. For $0\le p<b$, $H_p$ has no unit-circle zeros. Its number of zeros in the open disk stays zero by the argument principle, starting with $H_0=1$.

At $p=b$ the argument of $G$ in (3) touches $d_*$ quadratically at $z=-1$ because $2-z-1/z=4-(z+1)^2/z$. Thus $H_b$ has a zero of multiplicity $m$ there. Use a small fixed disk around $-1$ enclosing no other zeros and excluding zero. For $p$ sufficiently close to $b$ the cluster still has $m$ roots, counted with multiplicity. All come from the factor of $G$ at $d_*$. For $p<b$ the equation for the two possible roots in this disk is
$$
 z+z^{-1}=2-\frac{d_*}{p(1-p)}=-2-\eta,\qquad
 \eta=\frac{d_*}{p(1-p)}-4>0.
$$
Only the exterior root $-1-\eta/2-\sqrt{\eta+\eta^2/4}$ is allowed. Since $1-2b>0$, $\eta$ is proportional to $b-p$ to first order. The sum of the $m$ roots therefore moves by a nonzero constant times $\sqrt{b-p}$ to leading order.

But that sum is $\oint z H_p'(z)/H_p(z)\,dz/(2\pi i)$ on the fixed small circle, with derivative in $z$. The denominator is uniformly separated from zero there. The integral is locally Lipschitz in the coefficients even at the multiple root inside. Its change is $o(\sqrt{b-p})$ by (2), a contradiction. Hence $G$ has no zero before 1.

## 3. All roots have to cross at one point

For $p<1/2$, $H_p$ has no interior zero by the same count. For $p>1/2$, the reversed polynomial $z^n H_p(1/z)$ has none, starting from 1 at $p=1$. At $1/2$ neither polynomial can have a zero in the open disk by continuity of the zero count on small circles about any such root. Neither limiting polynomial vanishes identically since both equal one at 1. Thus $H_{1/2}$ has nonzero constant and leading coefficients and all $n$ roots on the unit circle. The only allowed point there is $-1$. Normalization gives
$$
 H_{1/2}(z)=((1+z)/2)^n,\qquad G(d)=(1-d)^n .
$$
For $0<p<1/2$ the only possible nonzero roots from (3) are $-(1-p)/p$ and its reciprocal. The inside root is forbidden. The coefficient of $z^n$ on the right of (3) is $[p(1-p)]^n>0$, so the degree is $n$. Thus $H_p=(1-p+pz)^n$. For $p>1/2$ apply the same reasoning to the reversed polynomial. The endpoints are already fixed. Direct substitution proves the converse.

## What the assumptions exclude

**Smoothness matters for (1) alone.** In units $a=1$ take $s=2$, $c=1/.64$ and $A=cp(1-p)$. For $p<.2$ use a binomial of size two with parameter $r=(1-\sqrt{1-4A})/2$. For $p>.8$ take the plus sign. In between use weights $(A,1-2A,A)$ on $0,1,2$. These are nonnegative because $A\le c/4<1/2$. The pieces join continuously. In the middle, $H_p(e^{i\phi})=e^{i\phi}(1-4A\sin^2(\phi/2))$. On the outside $r(1-r)=A$ gives the same squared magnitude. So $G(d)=(1-cd)^2$ on all of $[0,1]$. There is a square-root turn at each join and (2) fails. This alternative is a table for the two experiments as defined. It need not be consistent with additional identifications between their readouts.

**Ordinary continuity of the mean is insufficient.** Take $s/a=2.5$ and $X/a=.5p+B$ for $B$ binomial of size two with success chance $p$. The moving shift has modulus one in the characteristic function. The mean share is exactly $p$, all readings are in range, the end ports are empty and (1) holds with $G(d)=(1-d)^2$. Nearby distinct translates are disjoint. The laws are weakly continuous but discontinuous in total variation. This is a physical warning for instruments with an adjustable background.

**Distance alone is insufficient.** A whole-pulse lottery at $s=2a$ gives $|E_p e^{i\phi X/a}|^2=1-4p(1-p)\sin^2\phi$. At the same $d=.64$, the result is 1 at $p=.2,\phi=\pi$ and .0784 at balance. A device can report an unrelated function of $d$ on reversal if the phase law is dropped. Conversely this lottery respects the phase law if its return is defined to be that characteristic magnitude, but violates the equal-distance rule.

For the conventional pure number-state comparator, the occupied input creation operator becomes a normalized sum of two output creation operators. Expanding its $n$th power on vacuum gives the binomial probabilities. Recombination raises the one-mode return amplitude to the $n$th power. This argument assumes the occupation ladder at the start. Neither comparator explains why a universal $a$ exists.
