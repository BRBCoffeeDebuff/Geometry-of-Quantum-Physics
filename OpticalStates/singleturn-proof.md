# Uniform separation of the ordinary sector by one transmission

[Reader](singleturn.md) · [Checks](singleturn-check.md) · [Literature and protocol](singleturn-protocol.md)

Use the [registered model](singleturn-protocol.md) with $n=2$. In the [two-mode decomposition](orbitreturn-proof.md) write $p_{j-1}$ for weight in spin $j=1,2,\ldots$ with input magnetic weight one. A real passive splitter with intensity transmission $t$ is a rotation by $\theta=2\arccos\sqrt t$. Put $x=2t-1$. The normalized zero-blank amplitude in each spin is
$$
d_j(t)=t P_{j-1}^{(0,2)}(x)
=P_j(x)+\frac{P_{j-1}(x)-x P_j(x)}{(j+1)(1+x)}
$$
where unadorned $P_j$ is Legendre. To obtain the first expression realize spin $j$ on $2j$ symmetric factors, with $j+1$ up and $j-1$ down in the input weight. Returning the weight exchanges equal numbers $l$ in both directions, giving
$$
d_j(t)=\sum_{l=0}^{j-1}(-1)^l\binom{j+1}l\binom{j-1}l\, t^{j-l}(1-t)^l .
$$
This polynomial computation is a realization of an irreducible group matrix element. It does not postulate that the physical source emitted $2j$ photons. To verify the second expression substitute $P_j(2t-1)=\sum_l (-1)^l\binom jl^2 t^{j-l}(1-t)^l$ into $P_j+(1-x)P'_j/[j(j+1)]$. At index $l$ the derivative adds $[(j-l+1)c_{l-1}-l c_l]/[j(j+1)]$ to $c_l=(-1)^l\binom jl^2$ with $c_{-1}=0$. The sum simplifies to $(-1)^l\binom{j+1}l\binom{j-1}l$ including zero at $l=j$. The standard identity $(1-x^2)P'_j=j(P_{j-1}-xP_j)$ completes the conversion.

### Return observables

The occupancy test sees $C=\sum p_{j-1}|d_j|^2$. Whole-ray return sees $R=|\sum p_{j-1}d_j|^2\le C$. Both ordinary values are $t^2$. Input and output diagonal rephasings multiply all the amplitudes by a common phase because the input weight is identical. This makes the intensity fraction sufficient. At $t=1/2$, $d_1=1/2,d_2=-1/2$. Either single probability on a pure sector is identical there.

### Bounding infinitely many spins

For $t\in[149/200,151/200]$ one has $x\in[0.49,0.51]$. In the Legendre combination both coefficients are positive with sum at most $1+51/[149(j+1)]$. Apply the [Legendre Bernstein bound](singleturn-protocol.md)
$$
|P_r(x)|\le\sqrt{4/[\pi(2r+1)\sqrt{1-x^2}]}.
$$
For $j\ge9$ the combination is below
$$
(1+51/1490)\sqrt{4/(3.14\cdot17\cdot0.86)}<0.306.
$$
For $1\le j\le8$ write the finite sum above in the degree-$j$ Bernstein basis. At index $r=j-l$ divide its coefficient by $\binom jr$. Restrict to the transmission interval by de Casteljau interpolation at its right endpoint $b$ and then at $a/b$ on the left portion. The resulting coefficients bound the polynomial by convexity. The [exact rational extrema](singleturn-cert.csv) show that spin three is always the most negative and has largest absolute value among higher spins. Spin six gives the largest positive value there.

At the nominal setting $d_3=-27/64$, $d_6=81/256$. For higher weight $\delta=1-p_0$,
$$
C\le(1-\delta)(3/4)^2+\delta(27/64)^2
$$
and
$$
R\le\max_{s\in\{-27/64,\ 81/256\}}\left|(1-\delta)3/4+\delta s\right|^2 .
$$
Both bounds are attainable for two modes by superposing the indicated sectors. In particular the second test is often stronger. For the entire calibrated interval both tests obey $R\le C\le(1-\delta)0.755^2+\delta\,0.43^2$. This also covers independently varying transmissions in that range. If the observed statistic counts every negative order as a blank, its effect is larger and the inequality need not hold.
