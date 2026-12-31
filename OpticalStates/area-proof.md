# 36N · Area, conditional preparations and an unobserved mode

[Picture](area.md) · [Precommitment](area-protocol.md) · [Tests](area-check.md)

## What suffices for the marginal law

Use the settings, products, translations, passive mixing and joint threshold records of [36M](silent-proof.md#premises-and-claim). Remove the integral in its premise 2. Require unconditional marginals independent of remote settings, and closure of the allowed single-port preparations under conditioning on a specified result on other ports at fixed settings. For the inference below the allowed conditioning events need only include silence on any such subset with positive probability. No interpretation of the conditioning as a physical influence is required. Keep $Q_X(z)=\Pr(0\mid z,X)$ continuous, $0\le Q_X\le1$, and $d\lambda(z)=d^2z/\pi$ in the units in which $g(z)=e^{-|z|^2}$ is the blank response.

**Claim.** Under that closure the marginal rule for every joint quiet scan is equivalent to the single-port law
$$
A(X)=\int Q_X(z)\,d\lambda(z)=1
$$
for every allowed preparation, including those obtained conditionally. Necessity follows by ignoring the only port. For sufficiency fix the settings on a set $C$ and let $p_C$ be its unconditional quiet probability. If $p_C>0$ the joint response of $C$ and one further port $j$ is $p_C Q_{j|0_C}(z_j)$, since $p_C$ does not vary with $z_j$. Its integral over $z_j$ gives $p_C$. For $p_C=0$ the joint event is identically zero. Repeat for each ignored port. Nonnegativity permits iteration by Tonelli. All unconditional probabilities here refer to every launch. The proof never drops unsuccessful remote events from a local histogram.

## Counterexample retaining symmetry, products, conditioning and no signalling

Use conventional optics with two orthogonal internal modes $a,b$ per spatial port. The detector clicks if **either** contains light after displacement of $a$ only. Its quiet effect is
$$
F(z)=|z\rangle\langle z|_a\otimes |0\rangle\langle0|_b .
$$
The sign of displacement is chosen to test the coherent amplitude $z$. A calibration wave $|w,0\rangle$ has quiet probability $e^{-|z-w|^2}$. The product of all the port effects has exactly the passive rotation property if both internal species are routed by the same spatial unitary. Translation of the measured species works as required. The complement $I-F(z)$ gives the other outcome. All joint products are positive and summing remote outcomes replaces those factors by identity. A conditioned port has an ordinary positive, normalized density matrix on its two internal modes. Allow all such states, including a source with a zero of its quiet curve. This supplies every other stated hypothesis of 36M. The extra species is allowed because no assumption yet says the amplitude controls span everything to which a detector responds.

Integration gives $I_a\otimes|0\rangle\langle0|_b$ by the usual single-mode coherent resolution, whereas actual discard gives $I_a\otimes I_b$. Thus $A(X)$ equals the chance that $b$ is empty. A fully matched single excitation and
$$
|\chi_h\rangle=\sqrt{1-h}|1,0\rangle+i\sqrt h|0,1\rangle,\qquad 0\le h\le1,
$$
have respective functions $t e^{-t}$ and $(1-h)t e^{-t}$ with $t=|z|^2$. Their energies are equal for internal modes at equal frequency. This is a mode-overlap effect of the kind studied by [Tiedau et al.](area-protocol.md). A hidden excitation is not a detector miss. It is a component that **does** trigger the meter.

Send this input into a splitter of local power fraction $r$ with the other spatial port empty. At settings $a_0,b_0$ the joint quiet probability and local marginal are
$$
P_{00}=(1-h)e^{-|a_0|^2-|b_0|^2}
|\sqrt r\,a_0+\sqrt{1-r}\,b_0|^2,\qquad
P_A=e^{-|a_0|^2}[1-r+r(1-h)|a_0|^2].
$$
This follows by the two terms of the single-excitation superposition at the outputs. The unconditional $P_A$ has no $b_0$. Subtracting the integral of the joint event over $b_0$ from it leaves $h(1-r)e^{-|a_0|^2}$. With $a_0=0$, $r=1/2$, $h=.30$, the result is .15. The other local marginal follows by exchange. These equalities also hold for an incoherent internal mixture with the same weights. One cannot infer coherence between the two internal components by this test.

## A comparison that exactly captures the missing assumption

Add closure under independent classical mixtures of ordinary waves of arbitrary amplitudes and a random translation with density $g$ relative to $\lambda$. For a signal $X$ the noisy quiet curve is
$$
H_X(z)=(g*Q_X)(z)=\int g(z-y)Q_X(y)\,d\lambda(y).
$$
For a normalized classical probability distribution $\nu$ on amplitudes a randomized wave produces $R_\nu(z)=\int g(z-y)d\nu(y)$. Convolution here follows by adding classical displacement noise, without using $Q_X$ as a probability density.

**Proposed replacement.** For each allowed $X$ and all normalized $\nu$, forbid both $H_X(z)>R_\nu(z)$ for every $z$ and $H_X(z)<R_\nu(z)$ for every $z$. Neither curve is allowed a strict advantage throughout the plane.

This is **equivalent** to $A(X)=1$. If the area is one the two continuous curves integrate to one by Tonelli. Strict ordering is impossible. In the reverse direction:

* If $A=0$, the noisy response vanishes while the Gaussian reference is everywhere positive.
* For $0<A<\infty$, put $d\nu=Q_X\,d\lambda/A$. Then $H_X=A R_\nu$ and $R_\nu>0$ everywhere. Thus $A$ must be one.
* If $A=\infty$, restrict $Q_X$ to a finite disk of mass $m>1$ and normalize this restriction for $\nu$. Then $H_X\ge m R_\nu>R_\nu$ throughout the plane.

The classical comparison uses a preparation-specific distribution. The quantifier over all such laws is doing work. For example, when $0<h<1$ the heated response of the unmatched single excitation is
$$
H_{\chi_h}(z)=\frac{1-h}{2}e^{-|z|^2/2}\left(\frac12+\frac{|z|^2}{4}\right).
$$
It cannot dominate a deterministic wave at that wave's peak. No deterministic wave, or mixture with bounded support, can dominate its slower Gaussian tail. It passes all deterministic-wave comparisons despite the area deficit. A randomized wave with density $|y|^2 e^{-|y|^2}$ exposes the difference for every $z$.

This result is an equivalence under the listed randomizations. It gives no new independent reason to accept either principle. The standard covariant-observable theorem begins with a normalized measurement in an irreducible representation. Here $z$ is a freely chosen setting of a binary experiment. Counting those settings as outcomes would have assumed what was at issue.

## Calibration versus a unit of action

Changing physical amplitude units rescales the area element. Dividing by the empty-wave area fixes the convention. A response $e^{-c|z|^2}$ would give the same formulas after $\tilde z=\sqrt c\,z$. Neither the area comparison nor closure under conditional preparation fixes $c$ in mechanical units. The proof addresses the optical completeness needed for the [previous reconstruction](silent-proof.md), separately from action quantization and irreversible detection.
