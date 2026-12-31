# An odd winding and an exact three-record speed cost

[Reader](hexloop.md) · [Checks](hexloop-check.md) · [Literature and protocol](hexloop-protocol.md)

Use [51I's speed convention](raydial-proof.md) and a classical record of at most three values with no other stored setting or message. Let $x(t)=\sqrt{p(t)}$ componentwise and $y(t)=x(t+\pi)$. They are nonnegative unit vectors. The integrated squared speed of $x$ is bounded by that of the input ray. Perfect answers require $x_j y_j=0$ for all $j,t$ by continuity, including isolated labels by taking limits.

### Space and symmetry

The pairs $(x,y)$ satisfying these constraints form a single loop. If $x$ has two positive entries, $y$ must be the remaining coordinate vector, and conversely. Both can be coordinate vectors at the endpoints of these arcs. Thus there are six vertices in order
$$(A,C),(B,C),(B,A),(C,A),(C,B),(A,B).$$
Each edge has length $\pi/2$ in the product sphere metric since one vector is fixed and the other follows a quarter great circle. The loop circumference is $3\pi$. In probabilities this is the simplicial deleted product of a triangle. No tied input or physical state was removed. Restriction to this loop follows entirely from perfect discrimination.

Shifting the parameter by $\pi$ swaps the two vectors and acts as a half-circuit. Lift a continuous traversal to arclength on the real line. The difference between lift values a half-turn apart is $3\pi/2$ modulo $3\pi$ and by continuity the same odd multiple of $3\pi/2$ everywhere. The winding $w$ in one full turn is therefore an odd integer. The product curve length is at least $3\pi|w|$. For absolutely continuous paths this follows by summing arc lengths, also allowing reversals and rests. The metric derivative on each edge is its ordinary product norm, with zero derivative almost everywhere on times spent at a vertex.

The winding can be read from the argument change of
$$Z(t)=\sum_{j=0}^2 e^{2\pi i j/3}\left[p_j(t)-p_j(t+\pi)\right].$$
Each edge maps to the corresponding straight segment of a regular hexagon. This angle is a plotting coordinate for two probability tables. It is unrelated to the unobservable common phase of the prepared state. Reversing lamp order reverses the orientation.

### Cost and achievement

Cauchy–Schwarz gives
$$2\int_0^{2\pi}\|x'\|^2dt=\int_0^{2\pi}(\|x'\|^2+\|y'\|^2)dt
\ge\frac{(3\pi w)^2}{2\pi}.$$
Divide by $4\pi$ to bound the mean squared projective speed by $9w^2/8$ from below. Traverse the six arcs at constant product speed $3|w|/2$, taking $x$ as the real prepared state and measuring its coordinates. Odd winding ensures the required swap. The quantum and classical costs coincide. This improves on the earlier three-arch control at about 1.14169. The corners correspond to a change of moving coordinate, not a singular wave intensity.

### Remove exact darkness

Let $p^{(a)}=(1-a)p+a(1,1,1)/3$ and **prepare** the real amplitudes $\sqrt{p^{(a)}}$. Then $Z^{(a)}=(1-a)Z$. The winding persists for $0\le a<1$. The optimal mean error is $a/2$ by overlapping endpoint probabilities. The new speed tends uniformly to zero as $a\to1$ on the bounded-speed edges since each component is bounded away from zero and its probability derivative shrinks by $1-a$. Merely corrupting the readout of an unchanged source would lower the observed information without reducing its original speed. The alternative preparation is important to the counterexample.

At $a=1$ the two tables coincide and their difference has no defined direction. The probabilities remain regular. The topology supplies a lower cost only together with the support restriction and the chosen metric. It does not imply energy quantization.
