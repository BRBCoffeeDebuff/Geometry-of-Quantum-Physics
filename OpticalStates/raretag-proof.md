# Unambiguous displacement discrimination with arbitrarily little side information

[Reader](raretag.md) · [Prior approaches](raretag-protocol.md) · [Checks](raretag-check.md)

## 1. Claim

Let $A$ be one thermal oscillator with $\tau=(1-q)q^{\hat n}$, $q=e^{-g}$, $0<g=\hbar\omega/(k_{\rm B}\Theta)<\infty$. Allow any sign-independent state $\rho_{AB}$ with this marginal and
$$
 I(A:B)=D(\rho_{AB}\|\tau\otimes\rho_B)\le I
$$
in nats. After preparation a sign of equal prior probability displaces $A$ by $\pm\alpha/2$, $b=|\alpha|^2>0$. No action on $B$ depends on the sign. Permit any joint measurement with outcomes $+,-,?$ and zero probability for either wrong sign. Let $S(I)$ be the supremum of the total conclusive probability on **all** starts. Put
$$
 c=\frac{b(1-q)^2}{q}=4b\sinh^2(g/2),\qquad x=\log(1/I).
$$
As $I\downarrow0$ with $b,g$ fixed,
$$
 \boxed{\log S(I)=-x+2\sqrt{cx/g}+O_{g,b}(\log x).} \tag{1}
$$
At $I=0$ there is no conclusive outcome by [47N](warmdecision-proof.md). At every $I>0$ a binary classical record suffices for positive success and for the displayed asymptotic. This is a log estimate, not a relative-error approximation to the optimum. No Gaussian restriction is imposed on the readout or side system.

## 2. Upper bound for any quantum assistance

Take the effect announcing one particular sign. Conjugate the joint states and effect so that the wrong alternative has unchanged marginal $\tau$ and the right one has $\sigma=D(\alpha)\tau D(\alpha)^\dagger$. Let $p$ be the conclusive probability on the right state. Replace the two joint preparations by the respective product states with the same marginals, and write $u,v$ for the probabilities on the wrong and right products. The relative entropies to these products are unchanged under the sign unitaries. By data processing to a binary test,
$$
 -\log(1-u)\le I,\qquad
 D_{\rm bin}(p\|v)\le I,\qquad
 \sqrt p\le\sqrt v+\sqrt I .
$$
The last step follows since classical relative entropy dominates the sum of the two squared differences of square roots, by the log inequality or Jensen. Thus $u\le I$. On product states the two probabilities use the same reduced oscillator effect $0\le M\le1$ obtained by averaging the joint effect in $\rho_B$.

We need a uniform small-false-alarm estimate for $u=\operatorname{Tr}\tau M$ and $v=\operatorname{Tr}\sigma M$. The [displaced thermal photon distribution](warmdecision-check.md) has generating function
$$
 F(s)=\operatorname{Tr}(\sigma s^{\hat n})
 =\frac{1-q}{1-qs}\exp\left[\frac{b(1-q)(s-1)}{1-qs}\right],\qquad 0<s<1/q .
$$
For $t=g-\delta>0$ the positive operator $e^{t\hat n/2}\sigma e^{t\hat n/2}$ has finite trace $F(e^t)$ and hence norm at most this trace. Equivalently $\sigma\le F(e^t)e^{-t\hat n}$ as forms. This controls nondiagonal effects too. At $m=\lceil x/g\rceil$, split the diagonal sum below $m$ and from $m$ onward to obtain
$$
 v\le F(e^t)\left[\frac{e^{\delta m} I}{1-q}
                     +\frac{e^{-tm}}{1-e^{-t}}\right].
$$
Since $\log F(e^{g-\delta})=c/\delta+O(\log(1/\delta))$, choose $\delta=\sqrt{c/m}$ for large $m$. This gives $\log v\le -x+2\sqrt{cx/g}+O(\log x)$. The bound on $\sqrt p$ preserves this upper estimate. The other conclusive effect obeys the same bound by reversing the displacement, proving the upper half of (1).

## 3. One threshold bit attains the leading enhancement

Flag the event $\hat n\ge L$ in the initial thermal mixture. This is a classical correlation with the diagonal number, with mutual information $h(q^L)$ where $h$ is binary entropy in nats. The unconditional input is still $\tau$. Choose the least sufficiently large integer $L$ with $h(q^L)\le I$ on the decreasing branch. Then $gL=x+O(\log x)$ because $h(e^{-y})=e^{-y}(y+1+O(e^{-y}))$.

Ignore flagged runs for declaring a sign, but count them in the cost. On other runs choose uniformly which displacement to undo. Declare the opposite sign only if the final number is at least $L$. Under exact cancellation the initial number subspace is restored, so there are no false declarations. With $P_L$ the projection onto levels from $L$ upwards, the success probability per attempt is
$$
 s_L=\tfrac12\operatorname{Tr}\!\left[P_L D(\alpha)
                 (1-P_L)\tau D(\alpha)^\dagger\right]
 \ge \tfrac12[\langle L|\sigma|L\rangle-q^L].
$$
In fact the input vacuum component gives strictly positive success for every $L\ge1$ even if this lower estimate is negative.

Expanding $F$ by the Laguerre generating function gives
$$
 \langle L|\sigma|L\rangle=(1-q)e^{-b(1-q)}q^L L_L(-c).
$$
For fixed $c>0$, $\log L_L(-c)=2\sqrt{cL}+O(\log L)$ by [Perron's result](raretag-protocol.md). One direct proof uses the positive terms $\binom Lj c^j/j!$. Their sum is at most $\sum_j (cL)^j/(j!)^2\le e^{2\sqrt{cL}}$. Keeping only $j=\lfloor\sqrt{cL}\rfloor$ and using Stirling gives the reverse log bound since $\prod_{l<j}(1-l/L)$ is bounded below by a positive constant at that scale. The enhanced term dominates $q^L$. Substitution proves (1).

If the bit simply marks a small randomly chosen subset of the vacuum component with probability $w$, its information is $h(w)-(1-q)h(w/(1-q))\sim w\log[1/(1-q)]$. The unmarked state is faithful for $w<1-q$, so even perfect decisions on the marked runs would give only $O(I)$ success. The high threshold uses a missing subspace on the *common* label. This is why it can beat a rare clean-pulse design.

## 4. What is spent and what fails

Repeat with independent preparations on the same sign. For the threshold construction both signs have the same $s_L$, so the expected attempts are $1/s_L$ and the no-answer probability after $m$ is $(1-s_L)^m$. The expected sum of the tag informations per attempt is $h(q^L)/s_L\to0$ by (1)'s lower construction. This is input mutual information, not a complete memory or erasure bill. At fixed signal the expected difference energy is $gb/s_L$ thermal units and diverges. We assumed all attempts were marked before inspecting the label.

A positive independent flip probability strictly between zero and one makes both conditional input laws faithful, so no joint observation of that noisy label and the oscillator permits error-free success. For the specified rule, flips with probability $\eta$ yield false mass $\eta q^L/2$ per start and correct mass $(1-\eta)s_L+\eta[\operatorname{Tr}(P_L\sigma)/2-s_L]$. Repeating until an answer divides false mass by total answer mass. A tiny positive error does not change the unconditional fringe, which depends only on $\tau$. Perfect discrimination on some trials comes from exact support information. The geometry of the wave alone supplies no such label.
