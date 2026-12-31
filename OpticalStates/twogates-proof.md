# 41U · Exact deadlines and indistinguishable intensities

[Picture](twogates.md) · [Prior work](twogates-protocol.md) · [Checks](twogates-check.md)

Take the [41T pulse and cost hypotheses](twinpower-proof.md). Assume independently registered origin $t_0$ and width $\tau$. Let $s=(t-t_0)/(2\tau)$, $z=1/2+is$, $\nu=3/2$. The ideal Fourier time measurement has amplitude and cumulative probability

$$
 F(s)=\frac{1}{\sqrt{2\pi}}\int_0^\infty e^{-isx}f(x)\,dx
 =\frac{1}{\sqrt{2\pi N}}\sum_{j=0}^2
 \frac{p_j\Gamma(\nu+j)}{z^{\nu+j}},\qquad
 C(s)=\int_{-\infty}^s |F(r)|^2dr
$$

for $P(x)=\sum p_jx^j$. Parseval gives $C(\infty)=1$. The physical density per second is $|F|^2/(2\tau)$. Extending the positive-frequency wave by zero defines a normalized time POVM by compression of the Fourier measurement.

## A one-factor delay identity

At fixed spectral intensity, two **different costs** can occur only for degree two. The two polynomials then differ by flipping one nonreal zero. This applies to the actual pair, without conjugating either to simplify it. In the four possible sign choices the opposite corners are conjugates and have equal costs. Repetitions only reduce the number of options.

Compare $(x-u)(x-v)$ and $(x-u)(x-\bar v)$. Set $D=i\,d/ds$ and remove the factor being flipped, keeping the same normalization,

$$
 G(s)=\frac{\Gamma(\nu)z^{-\nu}}{\sqrt{2\pi N}}\left(\frac{\nu}{z}-u\right).
$$

With $a=\mathrm{Re}\,v$, $b=\mathrm{Im}\,v$, subtract the squares of $(D-a)G-ibG$ and $(D-a)G+ibG$. The real $a$ cancels. The result is $-2b\,d|G|^2/ds$. Since $G$ vanishes at early times,

$$
 \boxed{C(s)-\widetilde C(s)=-2b|G(s)|^2.}
$$

This is the single zero form of [energy delay](twogates-protocol.md). The cumulative difference has constant weak sign and at most one finite zero. Its late limit is zero, as required by conservation.

* At $s=0$ equality requires $u=3$ or $b=0$. Both leave the cost unchanged. Thus the spectrum and this one registered deadline determine the cost.
* For **each** fixed $s\ne0$ choose $u=\nu/z$, which is nonreal, and $v=4+i$. The [41T bracket](twinpower-proof.md) is 2, so the costs disagree at identical early probability. At $s=1/2$ another example with $v=2+i$ gives .9808326 for both, with costs .29892 and .54943.
* Two distinct finite deadlines always suffice. So does a single average over any known shared deadline law having support at two or more real points. An integral of a continuous one-sign function can vanish only if the entire support lies in the zero set. This exact result gives no positive minimum probability gap over all competing pairs. Let $b$ tend to zero. Unknown separate origins can defeat one reading even for well separated costs.

## The full Pauli ambiguity for these pulses

A genuine single flip cannot preserve the whole time intensity by the preceding identity. The same proof for degree one has the nonvanishing factor $G\propto z^{-\nu}$. Only full conjugation at degree two remains. After making the polynomial monic write $P=x^2+(p+ib)x+q+ic$ with $p,q,b,c$ real, reusing $b$ locally. Strip off $\Gamma(\nu)z^{-\nu}/\sqrt{2\pi N}$. The two amplitudes become $R\pm i S$ with

$$
 w=\nu/z,\quad R=\frac{\nu+1}{\nu}w^2+pw+q,\qquad S=bw+c.
$$

Since $\mathrm{Re}\,w=|w|^2/(2\nu)$, their squared difference in intensity units after removing the common factor is

$$
 |R+iS|^2-|R-iS|^2
 =4\,\mathrm{Im}(R\bar S)
 =4\,\mathrm{Im}(w)
 \left[\frac{\nu+1}{\nu}(b+c/\nu)|w|^2+pc-qb\right].
$$

The bracket vanishes identically for a distinct pair exactly when $b\ne0$, $c=-\nu b$, $q=-\nu p$. Thus $x^2+i(x-3/2)$ and its conjugate have both intensities equal. They differ by more than a constant phase because both are monic. A relative translation would move the common integrable time trace, which has no nonzero period.

A projection onto $(\phi_2+i\phi_3)/\sqrt{2}$ distinguishes this pair. In the real orthonormal basis $\phi_n=\sqrt{x/n}e^{-x/2}L_{n-1}^{(1)}(x)$ the last two coefficients are $\sqrt2(-6\mp i),2\sqrt3$ in units of $1/\sqrt{122.25}$. Interference with the added quarter turn gives a probability difference $4\sqrt6/122.25$ in magnitude. The possible cost is unique throughout this ambiguity. The two histograms alone also admit a mixture of the two, outside the pure-state cost theorem.
