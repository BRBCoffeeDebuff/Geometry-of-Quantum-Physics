# A real torus response with a signed disk cost

[Reader](signeddisk.md) · [Checks](signeddisk-check.md) · [Literature and protocol](signeddisk-protocol.md)

## Functional and spectral gap

Let $f$ take an $m$-torus into the unit sphere of a real Hilbert space. Use uniform independent angles $x$ and write $p_k=\|f_k\|^2$ in a complexified Fourier expansion for calculation only. Real-valuedness implies $p_k=p_{-k}$ and Parseval gives $\sum p_k=1$. Let $d=p_0=\|E f\|^2$ and $B$ be total weight outside $\{\pm e_j\}$ including the constant.

Independently set each $s_i$ to $+1,-1,0$ with probabilities $u/2,u/2,1-u$, $0<u\le1$. Take the harmonic filling cost of $t\mapsto f(x+ts)$ in units $\int|\nabla F|^2/(2\pi)$, average over $s,x$ and divide by $u$. Then

$$
C_u=\sum_k p_k\frac{E_s|k\cdot s|}{u}
\ \ge\ 1-d+(1-u)(B-d).
$$

The equality on the left is the [disk identity](halfprice-proof.md). Integrating over starting angles removes cross terms from distinct orders even when sweep frequencies coincide. The formula extends to infinite cost by nonnegative summation over loop harmonics. Adding an independent mean-zero summand cannot decrease a mean absolute value. Thus a coordinate of magnitude at least two costs at least two. With two unit coordinates the expectation before division is $2u(1-u)+u^2$. A single unit coordinate costs one. This proves the inequality and gives sharpness on a two-coordinate mode.

## From the minimum to a phase operation

Impose $d=0$ and $u<1$. Cost one is attainable with one plane in output dimension at least two. At equality $B=0$, so

$$
f(x)=\sum_j(a_j\cos x_j+b_j\sin x_j).
$$

This holds almost everywhere, or everywhere under continuity. In the squared norm, the second harmonics give $\|a_j\|=\|b_j\|=r_j$ and $a_j\cdot b_j=0$. Products of sine and cosine on distinct coordinates give all cross-plane inner products zero by orthogonality. Thus $\sum r_j^2=1$. On the span of the image define $Ja_j=b_j$, $Jb_j=-a_j$ on active planes. It is orthogonal, $J^2=-I$ and $f(x+t{\bf1})=(I\cos t+J\sin t)f(x)$. The action of the common shift fixes $J$ uniquely there for this parametrized family. A reflection in a single plane conjugates it to a different operator on the same ambient coordinates.

For a real wave, recombine binary histories $f(x+\pi c)$ by the normalized Hadamard transform as in [55R](twogroups-proof.md). At equality the output intensities in singleton channels are $r_j^2$. Generally the random-start energy $q$ outside singletons obeys $q\le B$ by parity. A probabilistic interpretation requires a measurement law. A general real projection onto $f(0)$ changes its reading from one to zero after a common quarter-turn, so commutation of measurements with $J$ was not derived.

## A bounded comparison independent of the price assumption

For **this comparison only**, let $\sigma$ move every dial by independent fair signs, and let $t$ be uniform on the full circle. Use real amplitudes to measure

$$
Z=E\|f(x+t\sigma)+f(x-t\sigma)-2\cos t\,f(x)\|^2/16.
$$

At sweep frequency $n=k\cdot\sigma$, averaging over $t$ gives zero if $|n|=1$, $3/8$ for zero and $1/4$ otherwise. For any unwanted $k$ the probability of missing $\{\pm1\}$ is at least $1/4$. A coefficient of magnitude two or more already gives at least $1/2$ by conditioning on the others. With at least two unit coefficients the four possibilities given the rest are $a-2,a,a,a+2$, which cannot all have absolute value one. The constant always misses. Consequently

$$
q\le B\le16 Z.
$$

Three unit coordinates attain equality for the bound on $q$. Unlike [55R](twogroups-proof.md), this continuous comparison allows both orientations. It need not bound the cost above. A fraction $\epsilon$ of squared length in an even order $K$ in a separate plane gives $Z=\epsilon/4$ and price $1+\epsilon(K-1)$ when the rest is a single unit. The same surface geometry can be very expensive on a wave with nearly perfect marks.
