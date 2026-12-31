# A finite delay and the cost of two observation times

[Guide](earlylate.md) · [Prior work](earlylate-protocol.md) · [Checks](earlylate-check.md)

## 1 · Exact cost of a window

Use orthogonal wave packets separated by one delay $\tau$, in a narrow carrier band model with ideal discrete shifts. Two balanced lossless mixers and a one-bin delay in one arm give the accessible annihilation mode

$$
c_j=(a_j+a_{j-1}+e_j-e_{j-1})/2 .
$$

The incident $a$ modes are arbitrary and may have a protected partner. All $e$ modes are independent vacuum. The other output is unavailable. Translation by $\pm\delta/2$ in coherent amplitude acts only at $a_0$, with fair signs, known clock and $\delta>0$. Collect outputs $-l+1,\ldots,0,1,\ldots,r$ for positive integers $l,r$. They depend only on the $l+r+1$ input bins from $-l$ to $r$. Let $C,D$ denote the two coefficient matrices. They obey $CC^*+DD^*=1$. These are the physical ports of the [47V](lostfield-proof.md) model, with $DD^*=B^2$. Denote $H=\min(l,r)$.

The infimum binary error over all resources is $p(\delta^2 R)$ with $p(z)=(1-\sqrt{1-e^{-z}})/2$ and

$$
R=l+r-\frac{(r-l)^2}{l+r+1}
 =\frac{4lr+l+r}{l+r+1}.
$$

Indeed, to reproduce the **unit** difference at the output, the auxiliary amplitudes must obey $v_j-v_{j-1}={\bf1}_{j=0}+{\bf1}_{j=1}$. They equal $t-1$ for $l$ earlier input bins, $t$ at zero and $t+1$ for $r$ later bins. Minimize $l|t-1|^2+|t|^2+r|t+1|^2$. This also equals $y^*(DD^*)^{-1}y$ for $y=C{\bf e}_0$. The optimizer is real. Rounding $l,r$ toward equality maximizes the cost at fixed total. At fixed $l$ increasing $r$ raises it toward $4l+1$. In particular $2H\le R<4H+1$.

For disconnected windows each missing row removes a difference constraint. Components separated by missing rows can choose independent constants. A connected block with no shifted copy costs zero. Dropping $-1$ and 2 if present leaves only bins 0,1 useful and gives $R=2$. The displacement seen by **every** earlier output and the retained memory is zero. Their joint reduced density is identical for both labels by locality of the shift. This holds for all earlier tests, including misses and time tags. The advantage uses correlations with later results. The marginal of a later mode depends only on present and past incident waves.

## 2 · Joint growth in available time and excitation

Now set $\delta=1$ and cap the total mean incident excitation by $n$, excluding the known sign displacement. Let $p_*,p_G$ denote the best errors for arbitrary normal and Gaussian incident marginals with any retained partner as in [47W](edgecost-proof.md). As both resources grow,

$$
-\log p_*=\Theta(\min(H,n)),\qquad
-\log p_G=\Theta(\min(H,\sqrt n)).
$$

Here the constants are independent of the ratio of the two budgets. The cap is a mean number of carrier excitations. The occupied window lasts $(l+r)\tau$ and any preparation and processing latency must be added. There is no identification with the routing sweep variable.

**Converse.** The previous window cost bounds both negative logs by $4H+1+\log4$. Giving the receiver access to the full line can only lower its error. In Fourier angle $-\pi\le\theta\le\pi$, the full-line transfer has squared modulus $\cos^2(\theta/2)$, the vacuum contribution $\sin^2(\theta/2)$ and the unit shift flat spectral density in $d\theta/(2\pi)$. Absorb phases by passive transformations. The [discarded-displacement bound](edgecost-proof.md) uses the penalized minimum

$$
J(\lambda)=\int\frac{\lambda\cos^2(\theta/2)}{\cos^2(\theta/2)+\lambda\sin^2(\theta/2)}
 \frac{d\theta}{2\pi}=\frac{\lambda}{1+\sqrt\lambda}.
$$

Substitute $\tan(\theta/2)$ or integrate by partial fractions. Its derivative $(2+\sqrt\lambda)/(2(1+\sqrt\lambda)^2)$ is the optimal squared residual by pointwise minimization. For Gaussian inputs set $\lambda=b_n=(\sqrt{n+1}+\sqrt n)^2$, giving negative log at most $J(b_n)+\log4$. For all inputs take $\lambda=16(n+1)^2$. Then $b_nJ'(\lambda)\le1/2$, so the input characteristic amplitude is at least $\cos(1/\sqrt2)$. The discarded cost is at most $J(\lambda)\le4(n+1)$. This yields the claimed upper orders.

**Construction.** Use only the central $m+m$ outputs, $m\le H$. Choose weights $u$ increasing in steps of 2 from 2 to $2m$, followed by their reversal. Then

$$
\langle u,y\rangle=2m,\quad \|D^*u\|^2=2m,\quad
Z^2=\|C^*u\|^2=8\sum_{j=1}^m j^2-2m\le8m^3 .
$$

These follow by first differences at the two ends and inside, with the repeated peak giving zero at the center. Read the position of $u/\|u\|$ and prepare $C^*u/Z$.

* With squeezed variance $1/(2b_n)$, the squared normal separation from the decision threshold is $(2m)^2/(2m+Z^2/b_n)$. Choose $m=\min(H,\lfloor\sqrt n\rfloor)$. This is at least $m$ since $b_n\ge4n$. The Gaussian tail gives the required rate.
* Use the [47W cosine](edgecost-proof.md) of half-width $s/\sqrt2$, $s=\pi/(2\sqrt n)$. The smallest standardized margin before vacuum noise is $(2m-Zs)/\sqrt{2m}$. Choose $m=\min(H,\lfloor n/(2\pi^2)\rfloor)$ for large $n$. Then $Zs\le m$, so the error is at most $\Phi(-\sqrt{m/2})$.

All weights and input modes are fixed in advance of the hidden sign. The proof does assume a known signal **time**. The counting of resources changes if the receiver may choose the time of a fresh preparation after learning a label or if both ports are collected.
