# A three-state frequency inequality and its simultaneous equality case

[Reader](oneorder.md) · [Checks](oneorder-check.md) · [Literature and protocol](oneorder-protocol.md)

## Model and result

Keep the [55L word and coherent mark tests](threephases-proof.md), but remove both positivity and total generator normalization. Three strongly commuting self-adjoint generators $A_i$ act by $U(\theta)=\exp(i\sum_j\theta_j A_j)$. Any real orders and multiplicities are allowed. Fix a calibrated reference, purify the preparation $\psi$ including spectators, and let $x\in\mathbb R^3$ denote joint spectral coordinates in its probability measure. Using this measure to compute overlaps does not replace the coherent state by an incoherent draw. The finite price on the initial state is

$$
B=E\sum_i |x_i| .
$$

For signed steps $-\alpha,0,\alpha$ with $\alpha=2\pi/3$, words are $\theta_j=\alpha s_j$, $s_j=b+hj\bmod3$ in the signed representatives. The nine $(b,h)$ are uniform. Let $p$ be the error of an arbitrary fixed reader guessing $h$ and $q$ the probability of anything except one minus in the separate coherent mark test. Then

$$
B\ge1-3.11\sqrt p,\qquad q\le18(B-1)+58.56\sqrt p .
$$

These finite constants are conservative. At perfect reading the minimum is one. Equality forces the spectral support into $\{\pm e_0,\pm e_1,\pm e_2\}$ where $e_i$ are coordinate vectors. Within each occupied sign the three arms have equal weights. The reader on any other phase settings gives the usual three-arm Fourier probabilities. No representation of arbitrary other mixers, physical photon number or energy spectrum is assumed or inferred.

## A pointwise certificate for a single difference

Define

$$
f_c(t)=c(1-\cos\alpha t)+(1-c)(1-\cos 2\alpha t),\qquad
a=\tfrac13(2+1.5/(\alpha\sin\alpha))=0.9423311144\ldots .
$$

For $t\ge0$, write $g(t)=1.5t-f_a(t)$. The coefficient makes $g(1)=g'(1)=0$. We claim

$$
g(t)\ge\tfrac34\min(t^2,(t-1)^2,1/3).
$$

Indeed on $[0,1.5]$, $g''=-\alpha^2[a z+4(1-a)(2z^2-1)]$ with $z=\cos\alpha t$ is increasing, since $a>16(1-a)$ and $z$ decreases. On $[.5,1.5]$, Taylor's integral remainder gives $g(t)/(t-1)^2=\int_0^1(1-u)g''(1+u(t-1))\,du$, interpreted continuously at one. Its minimum is $4g(.5)=4(a-.75)>.75$. On $[0,.5]$ the bracket is positive, so concavity gives $g(t)\ge2tg(.5)\ge.75t^2$. For $t\ge1.5$, $f_a\le2$ suffices. Equality at zero cost occurs only at 0 and 1. This argument supplies a direct three-state certificate for the [clock comparison](oneorder-protocol.md), without a period or discrete spectrum hypothesis.

## Paying for all three pairs

Let $d_{ij}=|x_i-x_j|$ and $H_c=\frac13\sum_{i<j} f_c(d_{ij})$. Sort a spectral triple as $(m-r,m,m+s)$ with $r,s\ge0$. Its three gaps are $r,s,r+s$. We have

$$
L=\sum_i |x_i|-H_a
\ \ge\ |m|+\tfrac13[g(r)+g(s)+g(r+s)]\ge0
$$

because the absolute values of the two extremes sum to at least their span. Perfect reading forces the input and its two opposite steps for each difference to have mutually orthogonal states, as all three labels differ. The first and second cosine moments of each difference therefore vanish. Hence $EH_a=1$ and $B\ge1$.

At equality, $m=0$ and all three gaps are in $\{0,1\}$. This leaves the origin or one signed coordinate of size one. The mean price one removes the origin. The positive balanced three-arm wave is an attaining example. The zero-cost loophole in a two-state comparison is avoided by requiring **both** harmonics. For example give a single difference orders $0,\pm1.1$, taking equal nonzero weights of total $1/(1-\cos(1.1\alpha))$. Only the first moment vanishes and its price is 0.659026, below $2/3$.

## Why the calibration fixes further words

At equality denote the orthogonal spectral pieces by $v_j^\pm$. For any fixed $h$ the three offsets $b$ give vectors

$$
\omega^b\sum_j\omega^{hj}v_j^+ + \omega^{-b}\sum_j\omega^{-hj}v_j^- ,\qquad \omega=e^{2\pi i/3}.
$$

Taking the discrete Fourier transform in $b$ separates the two signs inside each label space. Each nonempty sign has three mutually orthogonal label directions. The inner product between its label zero and one vanishes only if the three squared norms are equal. The fixed measurement is the corresponding label projection on this span, since its effects are positive contractions giving the correct labels with certainty. For arbitrary $\theta$ the two signs give complex conjugate amplitudes in their respective bases. Therefore

$$
P(h\mid\theta)=\left|\tfrac13\sum_j e^{i\theta_j}\omega^{-hj}\right|^2.
$$

The sign sectors can coexist coherently. In the mark experiment a phase of $\pi$ at the occupied coordinate gives the same sign reversal in either sector. Thus the one-minus probabilities are $1/3$ each.

## A quantitative check with errors

For $0\le c\le1$, put $K_c=3\sqrt{c^2+(2-c)^2/6}$. Then $|1-EH_c|\le K_c\sqrt p$. To see this, let $u$ be the square root of the error on the all-zero word and $v$ the mean square root error on the six nonconstant words. Then $u^2+6v^2\le9p$. The overlap bound from [55L](threephases-proof.md) gives mean first and second absolute moments of the phase **overlaps** at most $u+v$ and $2v$, respectively. Consequently $|1-EH_c|\le cu+(2-c)v\le K_c\sqrt p$. The other two constant words were unnecessary for this bound.

At fixed joint frequency $x$ the coherent binary ancilla test is a product distribution with minus probabilities $\sin^2(\pi x_j/2)$. Denote its wrong-count probability by $q(x)$. We show

$$
q(x)\le1-H_{2/3}(x)+18L(x).
$$

Each $f_{2/3}(t)\le1.5$ by completing the square in $\cos\alpha t$. For $L\ge1/12$ this proves the inequality immediately. Otherwise round the gaps $r,s,r+s$ to the nearer of zero and one. Their squared rounding errors sum to at most $4(L-|m|)<1/3$ by the scalar certificate, so the truncation at $1/3$ never binds. The rounded gaps satisfy the same addition relation, since the absolute error in it is strictly below one by Cauchy–Schwarz. They describe the origin or one signed vertex $w$ after recentering the median at zero.

If the rounded triple is zero, $H_{2/3}\le(\alpha^2/3)\sum d_{ij}^2\le4\alpha^2 L/3$ since $f_{2/3}(t)\le\alpha^2 t^2$. This suffices. At a vertex the two large gaps contribute at most one in total to $H_{2/3}$, and the remaining contribution is at most $4\alpha^2 L/3$. Also

$$
\|x-w\|\le\sqrt3\,|m|+2\sqrt{L-|m|},\qquad
\|x-w\|^2\le(3|m|+4)L\le4.25L.
$$

Here the second inequality uses Cauchy–Schwarz on $(\sqrt{|m|},\sqrt{L-|m|})$. The chance of any bit differing from the vertex pattern is at most $\pi^2\|x-w\|^2/4$. Adding $4\alpha^2 L/3$ bounds $q(x)+H_{2/3}-1$ by less than $18L$ for $L>0$, with equality possible at zero. Integrate and use $K_a<3.11$, $K_{2/3}+18K_a<58.56$.

## Why independence cannot just be dropped

Let $P_i$ be the coordinate projectors, $R=|\psi\rangle\langle\psi|$ on the balanced three-vector. For $k>0$, $w=2/(9k+6)$ choose

$$
A_i=P_i+(w-1/3)R+k(I-R).
$$

In the span of $\psi$ and the component of arm $i$ orthogonal to it, each has diagonal $(w,k+2/3)$ with off-diagonal magnitude $\sqrt2/3$. The determinant vanishes, and on the orthogonal complement the eigenvalue is $k$. All are positive, yet the initial price is just $3w=2/(3k+2)$. For simultaneous controls every nonconstant word has zero sum, canceling the added part. Constant words act by a scalar on $\psi$. All nine labels are perfect for the ordinary Fourier reader.

For any binary string with $l>0$ selected bits the generator sum has upper-left entry $lw$ on $\psi$, coupling of bounded norm to its complement, and complementary block at least $lkI$. As $k$ grows the lowest eigenvalue lies between 0 and $lw$ by positivity and the Rayleigh quotient. Its unit eigenvector has complementary norm $O(1/k)$ by the lower block equation. Thus its phase after angle $\pi$ approaches one and its weight on $\psi$ approaches one. Every binary branch returns to $\psi$, so the marks become all blank. The controls do not commute. An initial average price alone cannot exclude their large off-state response.
