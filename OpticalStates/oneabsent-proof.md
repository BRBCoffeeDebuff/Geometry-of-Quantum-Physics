# Reconstructing a pure state from an absent linear response

[Picture](oneabsent.md) · [Attribution](oneabsent-protocol.md) · [Checks](oneabsent-check.md)

## A probabilistic statement

One mode has a quiet scan $Q(z)\in[0,1]$ at calibrated complex reference settings $z$, with $d\lambda=d^2 z/\pi$. Assume

1. $Q$ is smooth ($C^\infty$) with $\int Q\,d\lambda=1$. This is the [area assumption](area-proof.md). The wave units set the blank response $e^{-|z|^2}$. No density operator, Gram representation for the unknown or analyticity of $Q$ is assumed.
2. Independent copies have product quiet scans. A balanced network acts on the settings by the inverse field transformation. Let $a$ and $b$ denote sum and difference settings. Their all-quiet scan is $G(a,b)=Q((a+b)/\sqrt2)Q((a-b)/\sqrt2)$.
3. Mix the difference with a blank at tap power $r\in(0,1)$. Use zero displacement on both these arms. Ignoring the tap is integration of its joint quiet scan with the same area measure. This is a physical calibration, as in [36M](silent-proof.md), needed only on this circuit. There is one consistent probability table, with the marginal for difference-arm outcomes independent of the sum analyzer setting.
4. The unconditional chance $E_r$ of main silence and tap response is $o(r)$ as $r\downarrow0$. No screening by the sum result or by a successful detection is permitted.

**Conclusion.** There is a unit complex sequence $(c_n)$, unique up to a common phase in this convention, such that
$$
 Q(z)=e^{-|z|^2}\left|\sum_{n\ge0}c_n^* z^n/\sqrt{n!}\right|^2 .
$$
This is the quiet scan of a pure quantum state. It concerns the calibrated observations only. Unobserved labels, outcomes of unmodeled operations and the action unit remain free.

## From the difference test to the logarithm

Set $a=\sqrt2 z$. Denote by $D_r(z)$ the probability of the same event together with silence on the displaced sum. Since the event is smaller, $0\le D_r(z)\le E_r$. To ignore the tap when calculating main and sum silence, integrate at tap setting $u$. Inverse mixing gives difference setting $\sqrt r\,u$ and blank setting of magnitude $\sqrt{1-r}|u|$. Subtract the probability of all three quiet at the actual zero tap setting. Thus
$$
 D_r(z)=\int e^{-(1-r)|u|^2}Q(z+\sqrt{r/2}\,u)\,Q(z-\sqrt{r/2}\,u)\,d\lambda(u)-Q(z)^2 .
$$
Let $F(z)=e^{|z|^2}Q(z)$. The parallelogram identity cancels the change in the blank exponential. With $h=\sqrt{r/2}\,u$ the expression is
$$
 e^{-2|z|^2}\int e^{-|u|^2}[F(z+h)F(z-h)-F(z)^2]\,d\lambda(u).
$$
Use $\partial=(\partial_x-i\partial_y)/2$ and $\bar\partial$ its conjugate for $z=x+iy$. The linear terms cancel, the angular mean kills the pure quadratic powers and $\int |u|^2 e^{-|u|^2}d\lambda=1$. On $|u|\le r^{-1/8}$ the local Taylor remainder integrates to $o(r)$ by continuity of the Hessian. Outside this disk the original integrand is bounded using $Q\le1$ and $1-r\ge1/2$ for small $r$, giving $o(r)$ again. Therefore
$$
 \lim_{r\downarrow0}D_r(z)/r
 =e^{-2|z|^2}\big(F\partial\bar\partial F-|\partial F|^2\big)
 =Q^2+Q\partial\bar\partial Q-|\partial Q|^2=0 .
$$
This is precisely the second differential minor of [Van Herstraeten and Chabaud](oneabsent-protocol.md). In the presence of an entire Bargmann kernel their Theorem 1 already gives rank one. For the weaker regularity used here, wherever $F>0$ the identity gives $\Delta\log F=0$ with the usual Euclidean Laplacian $\Delta=4\partial\bar\partial$.

## Across the zeros

Apply [Moroianu and Moroianu, Theorem 1.3](https://journals.sns.it/index.php/annaliscienze/article/download/402/392/621#page=2) on the simply connected plane. The smooth, nonnegative, nonzero $F$ with harmonic logarithm away from zeros equals $|f|^2$ for an **entire** function $f$. This step rules out fractional winding about a zero. Merely writing a local harmonic conjugate on the positive set does not justify it. Two choices of $f$ differ by constant phase by the maximum modulus principle on a zero-free disk followed by analytic continuation.

Expand $f$ in a power series $\sum c_n^* z^n/\sqrt{n!}$. Orthogonality of the angular functions at each radius, then monotone integration of the nonnegative squared coefficients against the radial Gaussian, gives $\int Q\,d\lambda=\sum_n |c_n|^2=1$. The conventional pure-state representation follows. Unit normalization in an amplitude space is now a conclusion about the scan.

If the scan is that of the successful [46A](keepwave-proof.md) branch, the additional data $Q(0)=0$ and $Q(x)=1-e^{-|x|^2}$ for some $x\ne0$ force $c_0=0$ and equality of Cauchy–Schwarz against the occupied part of $|x\rangle$. The one-mode state is the normalized vacuum-subtracted wave, and hence all its coherent returns are fixed. The two samples here must be independent copies of the same conditional ensemble. With probability $h$ of each branch, the joint event on initial independent pairs is multiplied by $h^2$.

## Ordinary calculation and instrumental limits

In conventional optics the balanced mixer conjugates exchange of the two inputs to the sign change of the difference mode. Two copies of a pure vector have symmetric joint amplitude. The difference therefore contains only even counts. Given an ideal difference number distribution $p_n$ the event is $E_r=\sum_{n\ge1} p_n r^n$ by binomial splitting, so $E_r/r\to p_1$. In particular the pure case gives $E_r\le r^2$. The comparison needs no total parity measurement. Its converse assumes the physical regularity and consistency conditions above. It does not decide whether the missing event must occur for a source produced by a given dynamics.

* **A finite number of derivatives is insufficient for the factorization step.** Set $Q=e^{-|z|^2}|z|^{2\gamma}/\Gamma(1+\gamma)$ for positive half-integer $\gamma$ that is not an integer. These normalized bounded scans are $C^{2\gamma-1}$ and satisfy the logarithmic equation away from zero. For $\gamma\ge3/2$ the displayed second minor also vanishes at zero. The zero has odd radial order, impossible for a holomorphic square. At any chosen finite differentiability one can increase $\gamma$. This is a counterexample to the differential inference alone. It need not extend to a complete joint outcome model for every network.
* **Restricted phase.** For $F$ proportional to $1+\epsilon(\Im z)^4$ with small positive $\epsilon$, normalize $Q=e^{-|z|^2}F$ to unit integral. This bounded scan has zero second minor along the real axis but not throughout the plane. A zero on a line is insufficient for the differential argument without unconditional domination at all sum settings.
* **Dependence.** If the two sources use one common random sign to choose pure plus or minus superpositions of zero and one, every pair has zero slope and each source alone is mixed. Their joint quiet scan fails the product premise.
* **No uniform approximate converse.** For the equal mixture of coherent amplitudes $\pm\sqrt t$ the ideal event is $\tfrac12[e^{-2t(1-r)}-e^{-2t}]$. The slope $t e^{-2t}$ tends to zero. Its two nonzero eigenvalues are $(1\pm e^{-2t})/2$ from the two-vector Gram matrix. Its trace distance to the nearest pure state tends to $1/2$ since testing that pure projector gives a lower bound $1-\lambda_{\max}$ attained by the leading eigenvector. Even a whole fixed interval $0\le r\le r_0<1$ of small probabilities does not bound the distance to purity uniformly over input strengths.
