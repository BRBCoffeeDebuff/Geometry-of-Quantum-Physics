# One harmonic, a square and a disk

[Reader](maskwave.md) · [Checks](maskwave-check.md) · [Literature and protocol](maskwave-protocol.md)

## Same wave experiment up to the readout

For $u=(z,x)$ in a unit disk label the preparations by real primitives
$$f_u(t)=F(z\cos t+x\sin t).$$
Here $t$ is phase on a period, $F$ has units of square root of action and the field is the time derivative. The [regular disk extension](clock-proof.md) of a difference is the same angular harmonic multiplied by the radius. Its integrated squared gradient is
$$\mathcal A(f_u-f_v)=\pi F^2|u-v|^2.$$
Even knowing all these minima, the full minimizing fields and the stipulated match curve $\exp(-\mathcal A/a_0)$ leaves the following readout free. The match experiment here concerns classical boundary labels. No channel from an unknown qubit is assumed to implement that exponential test.

Use sign means zero and, for local angles $a,b$, use
$$E[st]=\alpha z\cos a\cos b+\beta x\sin a\sin b,\qquad
 p(s,t)=(1+st E[st])/4.$$
Everything is affine in $u$, so the signs agree for mixtures with the same mean. The wave comparison on individual labels is unchanged across models, including when averaging over the same preparation recipe. The squared distance on labels does not assign the same physical wave to all mixtures at a given mean. Each sign is uniform for every remote setting. Positivity on all product questions is exactly $\max(|\alpha|,|\beta|)\le1$ by the norm of the diagonal correlation matrix.

## Which tables fit a channel?

Take the separate input condition $\rho=(I+zZ+xX)/2$, with no label available to the apparatus. Use local questions $Z\cos a+X\sin a$ and similarly at the other site. The joint products $U=ZZ,V=XX$ commute, with $UV=-YY$. Any channel pulls their joint measurement back to a measurement of both noisy qubit observables. The [known compatibility criterion](maskwave-protocol.md) gives $\alpha^2+\beta^2\le1$. A direct proof also gives the missing-coordinate gap.

Put $p=\alpha z,q=\beta x$. For a given input, the possible means of $UV$ must lie in
$$J_u=[|p+q|-1,\ 1-|p-q|]$$
by positivity of the four joint probabilities. Every such value works by mixing the four Bell projectors $B_{jk}=(I+jU)(I+kV)/4$, $j,k=\pm1$. Choose the independent product law with means $p,q$ if the classical input label is available. Its mean $pq$ for $UV$ need not be affine.

An affine choice must take a common central value for averages on the diameters along $(\alpha,\beta)$ and $(\alpha,-\beta)$. For $r=\sqrt{\alpha^2+\beta^2}>0$ the first interval starts at $r-1$ and the second ends at $1-r$. When $r>1$ this gives a gap $2(r-1)$. It is the worst possible since all lower endpoints are at most $r-1$ and all upper endpoints at least $1-r$. The [crossing test](crossing-proof.md) has exact slack $\max(0,r-1)$.

Conversely for $r\le1$ measure the input with effects $(I+j\alpha Z+k\beta X)/4$ and prepare $B_{jk}$. This realizes all angles, including the zero-gain case. The result depends on the specified reading of the two local dials. The known compatibility bound follows from their common physical observable algebra. The action scale $F^2$ cancels from the normalized scores.

## What the counterexample says

Both choices $\alpha=\beta=1$ and $\alpha=\beta=1/\sqrt2$ have identical input geometry, identical singles and identical total normalized probability. The former fails the common-channel test. Holding these observations fixed establishes insufficiency of the scalar minimum. It does not give an actual apparatus with unit gain acting on unknown qubits. An optical implementation needs its own pair of preparations, couplings and calibrated outputs.
