# Two arrows are forced, a third identical read is forbidden

[Reader](thirdreader.md) · [References](thirdreader-protocol.md) · [Numerical comparison](thirdreader-check.md)

## Same input and different preparations

Use $|\psi_t\rangle=(|0\rangle+e^{it}|1\rangle)/\sqrt2$ in two labeled modes and $M_\phi=X\cos\phi+Y\sin\phi$, with $X,Y,Z$ the usual Pauli matrices. These axes use the prepared phase as reference. Record binary signs, first in the absence of loss. Use the five mixtures of [49A](sixways-proof.md), three diameters and the two alternating triples of the regular hexagon.

Each input density averaged over a recipe is $I/2$. For any fixed instrument, even one with ancillas, every unnormalized event probability is linear in this density. All five output laws coincide. This covers missed events and every joint measurement. The result requires the same ancillas, no leak of the preparation label and no access to a purifying system.

In contrast, preparing $n$ systems from the **same chosen phase** uses the mixture of tensor powers. Matrix elements in the bit basis contain $e^{i(k-l)t}/2^n$, where $k,l$ count ones. The two alternating triples first differ when $|k-l|=3$. At $n=3$ their density difference has entries $1/4$ between $000$ and $111$ and its transpose only. Trace distance is $1/4$. The mean of $X^{\otimes3}$ is $+1/4$ or $-1/4$, since $\cos^3t=(3\cos t+\cos3t)/4$. This measurement attains the distance. The three diameter recipes can differ already at $n=2$.

## One quantum input to two receivers

Let $D_{n,k}$ be the normalized equal superposition of $n$-bit strings of weight $k$. Take the economical phase-covariant isometry $V_2|0\rangle=D_{2,0}$, $V_2|1\rangle=D_{2,1}$. The output amplitudes at $00,01,10,11$ are $(1/\sqrt2,e^{it}/2,e^{it}/2,0)$. Each marginal sign mean is $\cos(\phi-t)/\sqrt2$. The product at $\phi,\chi$ has mean $\cos(\phi-\chi)/2$, entirely from interchanging $01$ and $10$. Together these determine every pair probability.

Consider unrestricted joint instructions for two planar arrows $v,w$ of lengths at most one, with conditionally independent signs of means $e_\phi\cdot v,e_\chi\cdot w$, $e_t=(\cos t,\sin t)$. Moment matching gives

$$E v=E w=e_t/\sqrt2,\qquad E[vw^T]=I_2/2.$$

Taking the trace gives $E(v\cdot w)=1$. Since $v\cdot w\le|v||w|\le1$, both are identical unit arrows almost surely. Their projection on $e_t$ has second moment $1/2$, equal to its squared mean. It is therefore constant. The two possible directions are $t\pm\pi/4$, equally likely by the transverse mean. Conversely this prescription has exactly the required moments. It is unique at the level of the arrows.

The six source directions lie 60 degrees apart and the two choices differ by 90 degrees. All twelve resulting directions are distinct. The three opposite-pair mixtures have disjoint supports, as do the two alternating triples. Both hidden costs in 49A therefore equal one for the joint instructions. All recipes still agree on **every** two-output experiment on the actual state. Extending each arrow to an equatorial pure state is only a convenient computation of planar responses. This product-state extension gives a local $Z$ mean of zero, whereas $V_2$ gives $1/2$.

## An inconsistent extension

Give three independent sign tests the same arrow and set all dials to zero. The predicted mean product at input $t$ is the average of $\cos^3(t\pm\pi/4)$. Averaging over each alternating triple eliminates the first harmonic and retains $\mp1/(4\sqrt2)$ because $\cos(3\pi/4)=-1/\sqrt2$. A fixed device on the single input cannot provide this statistic. The same contradiction holds if all three pairs are required to retain the two-output planar law under a common set of independent instructions. The pair argument forces equality almost surely for every pair.

## Imperfect moments

For each source write $u=(v+w)/2$ and $x=e_t\cdot u$, $c=1/\sqrt2$. Suppose the following calibrated bounds hold with tolerance $\epsilon$,

$$E(v\cdot w)\ge1-\epsilon,\quad |E x-c|\le\epsilon,\quad
E[(e_t\cdot v)(e_t\cdot w)]\le1/2+\epsilon.$$

Then $E(1-|u|^2)\le\epsilon$ and $E|v-w|^2\le2\epsilon$. Expanding $x^2$ as the product of the two projections plus a quarter of their squared difference gives $E(x-c)^2\le(2+\sqrt2)\epsilon$, rounding up. The real cubic harmonic of $u$ in the source axes is $4x^3-3x|u|^2$. Subtract $4c^3-3c$ and use $x^3-c^3=3c^2(x-c)+(x-c)^2(x+2c)$. The expectation error is at most

$$L\epsilon=[6+4(1+\sqrt2)(2+\sqrt2)]\epsilon.$$

At the six phases the same harmonic in the fixed laboratory axes differs only by the sign $\cos3t$. It is bounded by one in magnitude. Its expectations on the two triple mixtures therefore imply $B\ge\max(0,1/\sqrt2-L\epsilon)$ since the expectation gap for a unit-bounded function is at most twice total variation. This conservative certificate concerns the hidden laws, not an extra observable or a sharp small-error expansion.

## A physically different three-output channel

Use the standard $V_3|0\rangle=D_{3,1}$ and $V_3|1\rangle=D_{3,2}$. Each nonzero amplitude has magnitude $1/\sqrt6$. A one-bit flip links two pairs of strings. Two flips exchange unequal bits in two pairs. Three flips complement every string. Thus the one-, two- and three-sign moments are

$$
\tfrac23\cos(\phi-t),\qquad
\tfrac23\cos(\phi-\chi),\qquad
\tfrac13\sum_{j=1}^3\cos\left(\sum_k\phi_k-2\phi_j-t\right).
$$

The last moment is linear in the source quadratures and vanishes under each recipe. The pair tensor has trace $4/3$. Independent arrows require trace at most one, even allowing different arrows per output. This is a special case of the [known planar separability bound](thirdreader-protocol.md). It does not rule out arbitrary nonsinusoidal response functions or joint random decisions. The device requires two additional physical carriers and controlled interactions. No action scale follows from it.
