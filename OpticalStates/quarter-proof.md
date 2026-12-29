# 37P · Identifying a matched one-event preparation from two phases

[Reader account](quarter.md) · [Numerical comparisons](quarter-check.md) · [Predeclared tests](quarter-protocol.md)

## 1. Assumptions and result

Work on finitely many complex wave modes in action-normalized coordinates. The complex structure $Jv=iv$ is the shared quadrature turn. The real dot product is $u\cdot v=\operatorname{Re}(u^\dagger v)$. The strength of a wave $z$ is $t=\|z\|^2$, dimensionless. For one harmonic the turn can be a quarter-period delay with appropriate sign. For a general waveform a common turn requires coherent phase control across the components.

Assume unit vectors $W(z)$ in a real probability space with

$$
\langle W(z),W(w)\rangle=\exp(-\|z-w\|^2).
$$

The pairing itself is the transition probability. This is the Gaussian comparison motivated by the [minimum over the time boundary](clock-proof.md), now with the [joint Gram premise](../OutcomeGeometry/gram-proof.md). Assume a matched preparation and test $R_v$ in this geometry, of norm one. For a unit wave direction $v$ write $h_v(z)=\langle R_v,W(z)\rangle$. On inputs along this complex line it is the probability of a specified nonblank event. Assume $P(\mathrm{blank})=e^{-t}$ there. The result permits arbitrary hidden directions in the geometry, no assumption of phase independence, and no assumed quantum operator representation.

For $x=v,Jv$ require

$$
\lim_{t\downarrow0}\frac{h_v(\sqrt t\,x)}{t}=1. \tag{1}
$$

Equivalently the event takes asymptotically all nonblank responses on each of these two rays. No assumption on the other nonblank reports or on splitting is needed for this version. Then, for any wave $z$ and similarly identified reference $R_u$,

$$
h_v(z)=e^{-\|z\|^2}|v^\dagger z|^2,\qquad
P(R_u\mid R_v)=\langle R_u,R_v\rangle=|u^\dagger v|^2. \tag{2}
$$

For a second version involving **two finite-strength probabilities**, assume the event means exactly one specified amount $d>0$ of a nonnegative reading. On the two tested rays at unit strength assume the joint laws of smaller probes realize independent equal subdivision at every dyadic depth as in 37N. Then $h_v(v)=h_v(Jv)=1/e$ suffices instead of (1). The additional physical statements linking the test to a preparation and a reported amount are needed in both interpretations.

## 2. Two perpendicular second-order directions

The Gaussian comparison allows a calculation in real symmetric tensors. On the closed wave span represent

$$
e^{\|z\|^2}W(z)=\bigoplus_{n\ge0}\sqrt{2^n/n!}\ z_{\mathbb R}^{\otimes n},
$$

where $z_{\mathbb R}$ lists the real and imaginary parts. The pairwise inner products are $e^{2z\cdot w}$ by the exponential series, giving an isometry from the span by linear extension and completion. No identification of a tensor index with a physical particle number is made. The constant, linear and second-order vectors below belong to that span by norm limits of differences. Hidden orthogonal components of $R_v$ can simply be kept.

Write $\Omega=W(0)$, $L_x=\sqrt2\,x_{\mathbb R}$ in degree one and $Q_x=\sqrt2\,x_{\mathbb R}^{\otimes2}$ in degree two. Along a unit direction,

$$
e^t W(\sqrt t\,x)=\Omega+\sqrt t\,L_x+tQ_x+O(t^{3/2})
$$

in norm by the series. The reference is orthogonal to $\Omega$ since it reports a nonblank event. It is orthogonal to $L_x$ because $0\le h_v\le1-e^{-t}$ on the line. Consequently the limit in (1) is $\langle R_v,Q_x\rangle$.

Now $\langle Q_x,Q_y\rangle=2(x\cdot y)^2$. The vectors $Q_v,Q_{Jv}$ are orthogonal, each of length $\sqrt2$. Their average

$$
E_v=(Q_v+Q_{Jv})/2
$$

has length one. Condition (1) gives $\langle R_v,E_v\rangle=1$, hence $R_v=E_v$ by the squared norm of the difference. This forces full visibility here. It also forces phase independence along the complex line. Pairing with a wave gives $e^{-\|z\|^2}[(v\cdot z)^2+(Jv\cdot z)^2]$. Pairing with $E_u$ gives $(v\cdot u)^2+(Jv\cdot u)^2$. These are (2). Without the shared quadrature structure the second real projection has no specified direction.

The result extends to all directions from one supplied reference if calibrated passive transformations carry it to new matched pairs with $h_{Uv}(z)=h_v(U^\dagger z)$ for each unitary $U$ in use. This covariance on reference comparisons is extra physics. Merely transforming ordinary waves does not imply it.

## 3. Two finite probes with subdivision

Fix one ray. The [positive jump representation](symbol-proof.md#1-faint-pieces-determine-a-positive-jump-law) at unit strength has a Poisson count of mean one and a positive jump law on the entire dyadic chain. Write $r_n$ for the probability that $n$ independent jumps sum exactly to $d$. Since positive partial sums can hit a point at most once, $\sum_n r_n\le1$. Hence

$$
e h_v(x)=\sum_{n\ge1}r_n/n!\le (1+r_1)/2\le1.
$$

The weak ratio on the chain tends to $r_1$. The limit on the entire ray exists by §2, so $r_1=\langle R_v,Q_x\rangle$. No equality of jump laws on different rays was used. This proves (1) under the two finite saturations. Probability $1/e$ at strength one is meaningful only with the subdivision premise and an exact amount. A finite window can hide [continuously varying increments](symbol.md).

## 4. From reference probabilities to exclusive reports

Suppose an analyzer's event $i$ is specifically **one payment $d$ at $i$ and zero elsewhere**, and its matched test is identified by the same argument in direction $u_i$. If the directions form an orthonormal basis covering $v$, disjointness and (2) imply zero probability for every remaining event. This gives the familiar single-excitation law. The payment size came from the interpretation of the test. A basis of reference directions is sufficient. A preassigned complete list of all possible output amounts is unnecessary.

An isometric optical analyzer $A$ can embed the signal in more ports. Apply this rule in the larger output space to $Av$, assuming the actual reference follows that transformation. For the real trine take three rows $\sqrt{2/3}(\cos\theta_k,\sin\theta_k)$ with $\theta_k=2\pi k/3$. Then $A^\dagger A=I$. On aligned input $(1,0)$ the probabilities are $2/3,1/6,1/6$. Mapping the input to its closest trine endpoint instead gives certainty and fails.

If events mean only local yes answers, their marginal probabilities summing to one need not exclude coincidences. At 70/30 one could assign probabilities .1 to both, .1 to neither, .6 to first only and .2 to second only if only the two marginals on this input are specified. Even the full transition table by itself says nothing about unmodeled joint records. Similarly an arbitrary external source need not prepare $R_v$. A herald that reports success even on vacuum violates the identification. See [33X](../ActionScale/silence.md).

## 5. Near saturation and angle errors

For each tested ray let $\epsilon_x$ bound $1-e h_v(x)$ from above at unit strength under subdivision. Then $\langle R_v,Q_x\rangle\ge1-2\epsilon_x$. For a quarter turn,

$$
\|R_v-E_v\|\le\sqrt{2(\epsilon_v+\epsilon_{Jv})}.
$$

More generally, the weak response at angle $\theta$ is a real quadratic form $n_\theta^\top C n_\theta$ on unit vectors $n_\theta=(\cos\theta,\sin\theta)$. This follows by expanding $Q_{v\cos\theta+Jv\sin\theta}$. Positivity and the blank bound at **all angles on this line** give $0\le C\le I$. The sum of the two tested rank-one matrices at separation $\alpha$ has least eigenvalue $1-|\cos\alpha|$. Thus for nonparallel rays

$$
1-\langle R_v,E_v\rangle=\tfrac12\operatorname{tr}(I-C)
\le \frac{\epsilon_1+\epsilon_2}{1-|\cos\alpha|}.
$$

Any exact nonparallel pair suffices. The quarter turn is best conditioned. For two approximate references the error of their transition probability is bounded by the sum of their norm errors by Cauchy–Schwarz, clipped at one. This estimate requires exact structural assumptions. It does not certify approximate subdivision from a few test pulses.

## 6. A finite bound without splitting

Use the two angles $0,\pi/2$ or all four quarter turns at strength $t>0$. Let $\bar h$ be the average response. For each ray subtract $\Omega+\sqrt t\,L_x$ from $e^t W(\sqrt t\,x)$, divide by $t$, and average these vectors to obtain $Z$. The subtractions have zero pairing with $R_v$. The degree-two part is exactly $E_v$, so $Z=E_v+T$ with $T\perp E_v$. With $q=\|Z\|^2$,

$$
m=\langle R_v,Z\rangle=e^t\bar h/t,\qquad
q_2=\frac{e^{2t}-1-2t}{2t^2},\qquad q_4=\frac{\cosh(2t)-1}{2t^2}.
$$

Indeed a pair of included directions contributes $(e^{2t x\cdot y}-1-2t x\cdot y)/t^2$ before averaging. Reversing the waves cancels odd powers, reducing the tail norm from order $\sqrt t$ to order $t$. With $0\le m_0\le m$ and $m_0\le\sqrt q$, decompose both unit vectors $R_v,E_v$ along $Z/\sqrt q$ and use Cauchy–Schwarz on the residuals. This gives

$$
\langle R_v,E_v\rangle\ge
\frac{m_0-\sqrt{(q-1)(q-m_0^2)}}{q}.
$$

The right side increases with $m_0$. If the probability has a lower confidence limit use that in $m_0$ and take the worst value over calibrated strengths. A lower limit larger than $\sqrt q$ for $m$ would falsify the premises. For angle uncertainties use the actual kernel average for $q$, and $\langle E_v,Z\rangle=1$ still holds for any phases on that line. Apply the same projection inequality. Conversion to norm error uses $\|R_v-E_v\|^2=2-2\langle R_v,E_v\rangle$. This method tolerates a finite observation of a symbol with zero vacuum response. Interpreting it as an exact physical amount remains a separate issue.
