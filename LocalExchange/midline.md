# 80T · The sharp square root at the decision boundary

[Index](README.md) · [Prior work and test design](midline-protocol.md) · [Program](midline.py) · [Data](midline-data.csv) · [Assignments](midline-grid.csv) · [Sign tests](midline-trials.csv) · [Aligned input](midline-control.csv) · [Limited slope](midline-limited.csv) · [Replay](README.md#replay)

**A smooth change through the decision boundary fails even with unlimited travel.** Near that boundary the incoming arrows are plentiful. After an ideal reading the arrows must be scarce there. To empty the strip fast enough the mean response needs a square-root change or something even less regular. A continuous square-root rule works for this one input.

This is a different obstruction from [how far the arrow must turn](freeaxis.md). The question is now how differently the same apparatus must treat *nearby inputs*. The proof allows fresh randomness, knowledge of the preparation and loss of information. It uses no area preservation and assumes no upper limit on the angle moved.

![Three possible changes in the mean height. A bounded slope fails near zero and the required constants diverge for exponents above one half.](midline.png)

## Which response?

Let $s\perp n$ be a fixed pure input and first measurement axis. The cosine law prepares $x$ and $Y=\operatorname{sgn}(n\cdot x)$. The device sets a new arrow $x'$ before learning the last axis $b$. The last answer is $\operatorname{sgn}(b\cdot x')$. Allow a general stochastic update from $x$ for this preparation. Its single scalar response is

$$
 m(x)=E[n\cdot x'\mid x].
$$

The first sign is already a function of $x$. We ask about one response **across** that decision. A separate operation activated by the recorded sign can be discontinuous here. The smoothness condition is a Hölder bound $|m(x)-m(y)|\le C\|x-y\|^\beta$ in ordinary chord distance. A finite uniform slope corresponds to $\beta=1$.

**Claim.** Exact joint sign probabilities at every last axis require $\beta\le1/2$ if any such bound holds. At $\beta=1/2$ the least possible $C$ is $\sqrt{8/\pi}=1.595769\ldots$. This sharp constant concerns the scalar conditional mean. We make no uniqueness claim for individual paths.

## Where the exponent comes from

Ordinary projectors give a fair first sign and conditional final mean $Y n\cdot b$. Thus by [32F](../Receivers/hemisphere-proof.md) the post-state given $Y$ must have the cosine density about $Yn$. Write $T=|n\cdot x|$, $V=|n\cdot x'|$. Repeating at $n$ preserves the sign. Project the input hemisphere onto the uniform unit disk normal to $s$. One disk coordinate is $n\cdot x$. Therefore

$$
 f(t)=\frac4\pi\sqrt{1-t^2},\qquad
 F(t)=P(T\le t)=\frac2\pi(\arcsin t+t\sqrt{1-t^2}),\qquad
 P(V\le v)=v^2 .
$$

The two old signs occur equally at every height. In the following comparison the *other* coordinates matter too. Reflect $x$ in the plane $n\cdot x=0$. The reflected arrow $\bar x$ has the same law since $s\perp n$, and the two arrows are distance $2T$ apart.

For any $0<h<1$, the least possible contribution to $EV$ from a set of mass $F(h)$ comes from the lowest $F(h)$ quantiles of $V$. This [standard rearrangement](midline-protocol.md) follows by exchanging larger and smaller values. Repeatability and reflection give the other inequality,

$$
 \frac23 F(h)^{3/2}
 \le E[V\,1_{\{T\le h\}}]
 =E[Y m(x)\,1_{\{T\le h\}}]
 \le \frac C2\int_0^h (2t)^\beta f(t)\,dt.
$$

For the last step write the same expectation after reflection and average the two forms. Since $F(h)\sim(4/\pi)h$, the left scales as $h^{3/2}$ and the right as $h^{1+\beta}$. For $\beta>1/2$ no finite $C$ can work. At equality comparing the leading constants gives $C\ge\sqrt{8/\pi}$.

The proof is unchanged if the response bound holds only near the equator, or almost surely for the mirror pairs. A uniformly Lipschitz final map driven by independent private coins would give a Lipschitz mean by averaging. A smooth finite-time flow on a compact state space with smooth dependence on this input and bounded derivatives has this property. Smoothness of separate branches does not imply it across the switch. A discontinuous encoding into an unobserved coordinate can also invalidate the premise.

## An exact rule, and two exceptions

Set the signed outgoing height to $Y\sqrt{F(T)}$ and draw a fresh independent uniform longitude about $n$. Its absolute height has precisely CDF $v^2$. Hence it has the required pure cosine law on each branch and gives the entire later sign table. With the same longitude coin the arrow varies continuously through zero. For nonnegative heights,

$$
 |\sqrt{F(t)}-\sqrt{F(u)}|^2\le |F(t)-F(u)|\le (4/\pi)|t-u|.
$$

Across signs the square of the sum of the roots is at most $2(F(t)+F(u))\le(8/\pi)(t+u)$. Projecting the chord onto $n$ can only shorten it. This proves the global sharp scalar constant. The rule generalizes [80J's quantile change](readturn.md) to this preparation. Its knowledge of $F$ is an input. Reusing the same function on a new preparation has no such guarantee.

The [known independent redraw](mandatory.md) also works, with mean $(2/3)Y$, a jump. If instead the original state is aligned with $n$, the identity already gives the correct table. There is then no nonzero incoming density at the boundary and the reflection argument does not apply.

## Checks and a failed repair

Run `python3 -B LocalExchange/midline.py` in the [replay environment](README.md#replay), seed 80020. Numerical integration down to $h=10^{-11}$ recovered the limiting coefficient. A minimum-cost assignment of 1,024 shuffled quantiles to a quarter of the cases gave .08333515 against $1/12$. Neither calculation proves the exponent. Direct disk draws tested eight last axes including a held-out oblique one with 320,000 inputs. The rank rule and independent redraw pass .005 absolute joint tolerance.

Try replacing $\sqrt{F(T)}$ by $\min(2T,\sqrt{F(T)})$. The new rule is continuous with slope at most two in height, since the root above the crossing is concave. It still repeats perfectly. At a .25-radian tilt its simulated disagreement was .05110, against .01554 for the projector and .01570 for the unmodified rank rule. This single counterexample does not bound other devices with slope two.

**Decision.** Removing the turn cap leaves an obstruction to smooth conditional response. A known sign-controlled reset evades it, and a continuous rule works if we admit unbounded slope. Neither supplies an independent mechanism for a permanent record. Next replace the full table used in the proof by a small collection of measured disagreements.
