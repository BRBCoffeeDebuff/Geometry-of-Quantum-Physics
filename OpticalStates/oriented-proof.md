# 37A · Area from a restricted set of measured optical preparations

[Picture](oriented.md) · [Prior work](oriented-protocol.md) · [Tests](oriented-check.md)

## Exactly what the implication says

One mode has two measured displacement coordinates. Use the [quiet-scan and reference premises of 36M, items 1 and 2](silent-proof.md#premises-and-claim) and the [random displacement and substitution rules](multi-proof.md#domain-and-conclusion) of 36Z. In particular $Q_X(z)$ is the continuous probability of silence at setting $z$, integrates to one in $d^2z/\pi$ and is at most one. Blank has $G(z)=e^{-|z|^2}$. Include passive phase rotations, finite repetition with no upper bound, and a fixed device $F$ with an available two-sided inverse on measured scans. Assume that both carry displacements of every available input to displacements by real matrices $M$ and $M^{-1}$. Center the device by correcting any fixed output displacement and adjust its inverse accordingly. The blank response after centering has mean zero. Assume neither area preservation nor availability of all quantum states.

**Conclusions in this one-mode setting**

1. If $F$ changes the centered blank scan, then $|\det M|=1$. More generally, if $|\det M|\ne1$, **every** available scan must be a mixture of translated blanks.
2. Suppose $F$ changes the centered blank. Also allow independent preparations and a spare blank mode, balanced passive mixing, and local use of $F$ and its inverse. On joint inputs require the same substitution and displacement rules with matrix $M\oplus I$ or its inverse, and product action on independent inputs. Then $\det M=+1$. Equivalently $M^TJM=J$ for the real quarter turn $J$ in two dimensions. In this conclusion assume the weak-tap tests of 36M and the joint discard rule. No entangled input is supplied.
3. Dropping the changed-blank premise admits arbitrary invertible matrices on an ordinary-wave domain. Dropping the joint reference permits negative determinant even for an active operation with a changed blank.

The result concerns the area between *displacement coordinates*, in already calibrated units. It does not set the absolute size of the action unit. In larger dimension determinant one alone is weaker than preserving the whole symplectic form.

## 1. What an inverse buys

Let $f=Q_{F(0)}$, $h=Q_{F^{-1}(0)}$, and use hats for ordinary characteristic functions of scans, so $\widehat G(k)=e^{-|k|^2/4}$. Exchange the displacement lotteries with densities $Q_X$ and $G$ as in [36T](reverse-proof.md#exchange-the-distributions). One obtains

$$
\widehat Q_{F(X)}(k)=\widehat f(k)\frac{\widehat Q_X(M^Tk)}{\widehat G(M^Tk)}.
$$

At $X=F^{-1}(0)$ this gives $f*(M_*h)=G*(M_*G)$. The right side is Gaussian. The standard normal decomposition theorem makes both blank outputs Gaussian. The inverse has zero mean as well. This step does not assume a quantum channel. For any word $W$ with displacement matrix $L$, set

$$
\chi_X(k)=\widehat Q_X(k)/\widehat G(k),\qquad
B_W=4\operatorname{Cov}(Q_{W(0)})-2I .
$$

Direct multiplication gives

$$
\chi_{W(X)}(k)=e^{-k^TB_Wk/8}\chi_X(L^Tk),\qquad
B_{UV}=B_U+L_U B_V L_U^T . \tag{1}
$$

No probability interpretation of $\chi_X$ is assumed. For a loop with $L=I$, running the loop and its inverse repeatedly requires $2I\pm n B_W\ge0$ for every $n$. Thus $B_W=0$ as in [36Z](multi-proof.md#3-an-amplitude-loop-cannot-add-hidden-noise). Comparing any two words using the inverse proves that $B$ depends only on $L$. In particular words that commute on amplitudes commute on the available scans. This is where physical reversibility, substitution and repeatability do work.

## 2. Turn an area error into a magnifier

By rotations before and after $F$, arrange $D=\mathrm{diag}(u,v)$ with $u\ge |v|>0$ and the sign of $v$ equal to that of $\det M$. This is the real singular-value decomposition with possible reflection absorbed into the diagonal. Write $d=uv$. Two uses give

$$
D J D J^{-1}=dI.
$$

Call this word $K$. Since $K$ commutes with all rotations, (1) gives $B_K=bI$. Its centered blank scan has peak $2/(2+b)$, so $b\ge0$. Its physical inverse has $B_{K^{-1}}=-b I/d^2$ and obeys the same peak restriction. Hence $b=0$. This conclusion includes an isotropic magnifier even if the original device itself is isotropic.

Now $K$ commutes with $F$. Apply them in both orders to blank. Equation (1) gives $B_F=d^2 B_F$. A changed centered blank means $B_F\ne0$, so $|d|=1$.

**Stronger check.** If $|d|\ne1$, the circuit and its inverse, with a possible half turn, give a blank-preserving scalar gain $c>1$. The measured output after $n$ repetitions, divided in coordinates by $c^n$, has characteristic function

$$
e^{-|k|^2/(4c^{2n})}\chi_X(k).
$$

The pointwise limit $\chi_X$ is continuous at zero. Lévy's continuity theorem gives a probability measure with that characteristic function. Multiplying back by $\widehat G$ shows that $Q_X$ is exactly a probability mixture of translated blanks. No moments of $X$ or positivity assumption on a deconvolution were needed. Conversely any real invertible transformation of ordinary random wave labels, observed with the same blank response, has an inverse on this domain and unchanged blank. Independent labels can also be mixed passively and observed jointly. This is the classical endpoint of the reconstruction.

## 3. Can the sign be negative?

Suppose $d=-1$. In the passive bases write $D=S(g)Z$ with $S(g)=\mathrm{diag}(g,1/g)$, $g\ge1$ and $Z=\mathrm{diag}(1,-1)$. An orthogonal word cannot change centered blank. Indeed $B_{W^{-1}}=-L^TB_W L$ for orthogonal $L$. For both signs the scan covariance matrices $2I\pm B_W$ must be positive definite and have determinant at least four by the peak bound. Each has trace at least four by the arithmetic-geometric mean inequality. Their traces sum to eight, so both are $2I$. Hence $g>1$.

Use the diagonalized drive twice. $D^2=S(g^2)$ is a genuine stretch. It must change blank. Otherwise $B_D+D B_D D^T=0$ would force both diagonal entries of $B_D$ to vanish, and the peak bound at trace four forces $B_D=0$. This contradicts the changed blank.

The word $D^2 J D^2$ has wave matrix $J$. By uniqueness in step 1 it has the passive action on scans. The one-mode result [36U](echo-proof.md#3-one-weak-tap-fixes-the-allowed-interval) therefore applies to $D^2$. Its effective transmission $a$ lies in $(0,1]$ because the blank changed. With rotations the [two-pass construction](multi-proof.md#4-why-the-scalar-must-be-common) at gain $g^2$ can realize $S(g)$ and its inverse. Composing with $D$ now supplies $Z$ itself. By the orthogonal argument, $Z$ leaves blank invariant and acts by literal reflection on every scan. Jointly this is reflection on the selected mode alone. To see this, the local word preserves the joint blank by the independent-product premise. The exchange formula in four real dimensions with orthogonal matrix $Z\oplus I$ then has no multiplier.

## 4. A finite contradiction using an untouched reference

Generate a stretched blank with its smaller variance along the cosine axis. For gain $h=g^2$ the scan matrix $A=4\operatorname{Cov}(Q)$ is diagonal with entries $2-a+a h^{-2},2-a+a h^2$. Append a blank with matrix $2I$. Mix on a balanced sum/difference splitter, reflect the sine component of the second arm alone and undo the splitter. This swaps the sine components between the original modes while leaving their cosines alone. The first output would have scan matrix

$$
A_1=\mathrm{diag}(2-a+a h^{-2},\,2).
$$

Its centered silence probability would be

$$
\frac{2}{\sqrt{\det A_1}}=
\left(1-\frac{a}{2}(1-h^{-2})\right)^{-1/2}>1 .
$$

This is impossible for any finite $h>1$ and $a>0$. The contradiction is the finite quiet-scan version of the [known obstruction to local phase conjugation](oriented-protocol.md). A one-mode description alone would allow transposition of every one-mode quantum state, followed by a unitary squeeze. It is invertible and positive on that single-system domain, sends shifts through $S(g)Z$, changes blank and gives legitimate single-mode probabilities. It lacks the required extension beside a reference. This demonstrates the importance of the joint premise.

## Where this improves the assumption count

The sign and magnitude of the area factor follow here only on a particular reversible optical domain. A single return-to-blank test for an arbitrary unknown matrix does not supply that inverse. If a specified two-sided reverse word has inverse wave matrix and both compositions return the whole blank scan, the exchange formula proves inverse action on the available scans. A near return alone has the [rare-noise loophole](multi-check.md#negative-result-on-precision). The argument removes a separate canonical-matrix postulate in one mode at the cost of explicit operational conditions. Conventional quantum mechanics imposes stronger restrictions directly on reversible channels. No different experimental prediction follows.
