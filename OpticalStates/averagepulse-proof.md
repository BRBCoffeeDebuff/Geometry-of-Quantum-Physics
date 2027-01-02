# A finite bound for any pulse law behind a passive average

[Reader](averagepulse.md) · [Checks](averagepulse-check.md) · [Literature and protocol](averagepulse-protocol.md)

## Premises

The [Andersen et al. circuit](averagepulse-protocol.md) has one output row
$$
 Y=\frac1n\sum_{i=1}^n X_i+sG,\qquad s^2=1-1/n,\quad n\ge2 .
$$
The row has squared length one and can be completed to a passive orthogonal network, acting identically on all components. Each $X_i\in\mathbb R^m$ is an independent preparation with mean $\mu$, $d=\|\mu\|$, and trace of covariance $L$. No decomposition into signal and independent background is assumed for the pulse. $G$ is an independent standard normal vector. For the blank control the $X_i$ are also independent standard normals, so $Y$ is exactly standard normal. The reader is an arbitrary fixed function $w:\mathbb R^m\to[0,1]$ giving the conditional probability of one event. Assume its only signal input is $Y$ and write $x,y$ for its blank and pulse probabilities.

## Removing the distribution assumption

Define $f(u)=E w(u+sG)$. For any unit vector $v$, differentiate the Gaussian density twice to get
$$
 \partial_v^2 f(u)=s^{-2}E[((v\cdot G)^2-1)w(u+sG)]\le 2\phi(1)/s^2.
$$
Here $\phi$ is the standard normal density. Integration over both tails outside one standard deviation gives the last constant. Thus the Taylor remainder is at most $\phi(1)\|u-\mu\|^2/s^2$. The first-order term averages to zero for $u=\sum X_i/n$, whose centered squared length has mean $L/n$. Hence
$$
 y\le H_{m,n}(x,d)+\frac{\phi(1)L}{n-1},
$$
where $H$ is the optimal pulse rate at blank level $x$ for $N(\mu,s^2 I_m)$ against $N(0,I_m)$. The factor of two in the second derivative matters. For the one-dimensional event $|z|>s$ at $u=0$ both tails contribute and the second derivative reaches $2\phi(1)/s^2$.

## The exact auxiliary Gaussian test

Since $s^2<1$, completing the square in the Gaussian density ratio makes the best region a ball centered at $\mu/(1-s^2)=n\mu$. Choose its radius $R$ to give blank probability $x$. If $F_{m,\kappa}$ denotes the noncentral chi-squared cumulative distribution with $m$ degrees of freedom and noncentrality $\kappa$,
$$
 R^2=F^{-1}_{m,n^2d^2}(x),\qquad
 H_{m,n}=F_{m,(n-1)^2 d^2/s^2}(R^2/s^2).
$$
This is exact for the auxiliary normal pair. The full moment bound can have slack. It increases with the allowed level and mean norm. To see the latter, translate an optimal ball outward by the increase in mean. This preserves its pulse probability and reduces its blank probability, by slicing the ball parallel to the shift. An elementary alternative upper bound is $s^{-m}\Phi(\Phi^{-1}(x)+d)$ because the narrower normal density is at most $s^{-m}$ times the unit-covariance density around the same point. It gives a looser independent check.

For $m=L=d=2$, $x=1-1.04 e^{-0.04}$ and $n=16$, the ball power is 0.114819. Add $2\phi(1)/15$ to obtain 0.147082 rounded up. The target $1-1.84e^{-0.84}$ is 0.205653. These assumptions concern a proposed classical intermediary. The familiar optics result is the passive transformation and reduction of the excess quadrature variance. A positive single-vector readout of the counts is an extra assumption.

## Only a finite mean in the limit

For a fixed finite dimension and i.i.d. inputs with finite first absolute moment, the sample average converges to $\mu$. Given the average, the output is a Gaussian whose mean tends to $\mu$ and whose covariance tends to identity. Its total variation distance to $N(\mu,I_m)$ tends to zero by continuity of Gaussian densities and Scheffé's lemma. Bounded convergence and convexity of total variation give the same for the mixture. Even changing the reader with $n$ cannot exceed $\Phi(\Phi^{-1}(x)+d)+o(1)$ at fixed blank level. This argument has no uniform rate over inputs with only a first moment. Singular inputs are allowed, while a growing number of informative coordinates requires separate analysis.

If the copies have a shared latent offset, averaging need not converge to the same deterministic mean on every launch. If the reader can see the unused outputs, the device has supplied extra observations. Both changes evade the conclusion.

## Quantum comparison

A passive unitary takes a coherent product to the product at the transformed amplitudes. With identical complex amplitudes $\alpha$ and a vacuum ancilla the displayed row returns $\alpha$. An ideal efficiency-$\eta$ number counter with independent Poisson background $b$ gives mean $b+\eta|\alpha|^2$ and Poisson law. A classical intensity meter with direct access to $|\alpha|^2$ and an assumed Poisson emission rule can also give this law.

For independent identical quantum inputs with $\langle a\rangle=\alpha$ and excess mean photon number $e=\langle(a-\alpha)^\dagger(a-\alpha)\rangle$, the output has the same mean field and excess $e/n$ by expanding the row and factoring cross terms. Displacing by $-\alpha$ gives vacuum probability at least $1-e/n$ since each nonvacuum sector contributes at least one to the mean. By the trace-distance bound to a pure state, any fixed event rate differs from its coherent reference by at most $\sqrt{e/n}$. At $e\le0.001$ and 16 copies, the coherent rate may fall to 0.19775 under this conservative comparison. This calculation assumes the ordinary quantum mode operators and detection model. It does not derive the quantum laws from the surface.
