# 59X · Two bounds from the first label, without permanence

[Reader](wrongdate.md) · [Checks](wrongdate-check.md) · [Literature and protocol](wrongdate-protocol.md)

### Data and assumptions

Use $U=e^{-ihG}$, $G\ge0$, a blank unit vector $x_0$, fixed projectors $P$ for blank and $P_j$ for date $j$. Include a residual error sector if needed. At each inspection stop on any nonblank result. Use the unnormalized recurrence
$$
x_j=PUx_{j-1},\qquad y_j=(I-P)Ux_{j-1},\qquad z_j=P_j y_j .
$$
The unconditional count and correct-date probabilities through $k$ are $Q_k=\sum_{j\le k}\|y_j\|^2$ and $S_k=\sum_{j\le k}\|z_j\|^2$. Write $q=Q_N$, $\epsilon=q-S_N$. Use a projective blank update, with all uncharged control excluded. No requirement on post-report states. Purification covers mixtures.

### Elementary finite test

Stack the vector $\Phi_k=(x_k,y_k,y_{k-1},\ldots,y_1,0,\ldots)$ in a direct sum of a live space and report slots. This is a mathematical bookkeeping device. Inner products are stationary because the pair $x_{k+1},y_{k+1}$ is the orthogonal split of $Ux_k$. Each vector has norm one. Thus
$$
h\langle G\rangle\ge1-\Re\langle x_0,Ux_0\rangle
=\tfrac12\|\Phi_N-\Phi_{N-1}\|^2
\ge\left(\sqrt{S_{N-1}}-\sqrt{2\epsilon}\right)_+^2 . \tag{1}
$$
The first inequality uses $x\ge1-\cos x$ for $x\ge0$. Keep only report slots. The difference of their correct parts has squared norm $S_N+S_{N-1}$ by orthogonality of distinct dates in each slot. The two error vectors have norm at most $\sqrt\epsilon$ each. Use the reverse triangle inequality. This needs no assumption about the rate at launch.

### Longer windows and a sharper asymptotic bound

For $2\le m\le N+1$, $k=\lfloor(m+1)/2\rfloor$, $Z=k(2k^2+1)/3$, every $\lambda>0$ gives
$$
h\langle G\rangle \ge
\frac{2\pi S_{N-m+1}}{\log(1+2\pi/\lambda)}-\lambda q
-\frac{4\pi}{3Z^{1/4}}-2\sum_{l=1}^{m-1}\sqrt{Q_l/l}. \tag{2}
$$

To see this, take coefficients $c_j$ proportional to those of $(1+\cdots+z^{k-1})^2$, padded to length $m$ and normalized in squared sum. Multiply coefficient $j$ by $e^{-ij\delta}$ with $\delta=\pi Z^{-1/4}$. Use normalized angular integration $d\sigma=d\theta/(2\pi)$ over $[0,2\pi)$. Form
$$
F(\theta)=\sum_{j=0}^{m-1} c_j e^{ij\theta}\Phi_{N-m+1+j}.
$$
The corresponding sum with $U^j x_0$ in place of the stacked vectors has integrated squared norm one. Its first angular moment is at most $h\langle G\rangle+4\pi/(3Z^{1/4})$ by the [shifted kernel estimate](lastingdate-proof.md). The kernel shifts each spectral angle forward by $\delta$ before wrapping. For the stacked sum the moments at lag $l$ are $\langle x_0,x_l\rangle$ instead of $\langle x_0,U^l x_0\rangle$. The [first-event expansion](wrongdate-protocol.md)
$$
U^l x_0-x_l=\sum_{j=1}^l U^{l-j}y_j
$$
bounds that change by $\sqrt{l Q_l}$. The modulus of the $l$th Fourier coefficient of $\theta$ is $1/l$ and the coefficient autocorrelation has modulus at most one. Both lag signs give the last penalty in (2).

Let $Y$ be the report part of $F$ and $A$ the same sum with each $y$ replaced by its correct part $z$. In each slot the correct terms have distinct dates. Hence $\|A(\theta)\|^2=d=\sum_j |c_j|^2 S_{N-m+1+j}$ is constant. Orthogonality at each individual inspection and Parseval give $\int\langle A,Y\rangle d\sigma=d$, so $\int\|Y\|d\sigma\ge\sqrt d$. Also $\int\|Y\|^2d\sigma\le q$. Cauchy–Schwarz with weights $\theta+\lambda$ gives
$$
\int\theta\|F\|^2d\sigma\ge\int\theta\|Y\|^2d\sigma
\ge d\left(\int\frac{d\sigma}{\theta+\lambda}\right)^{-1}-\lambda q .
$$
Use $d\ge S_{N-m+1}$. This argument does not identify a monitored orbit with an uninspected one.

For fixed limiting $q>0$, correct fraction $S_N/q\to c$, and vanishing mass in every fixed number of first and last ticks, first take $N\to\infty$ with fixed $m,\lambda$, then $m\to\infty$. The lower limit is at least
$$
q\sup_{\lambda>0}\left(\frac{2\pi c}{\log(1+2\pi/\lambda)}-\lambda\right).
$$
At $c=1$ the limit as $\lambda\to\infty$ gives $\pi q$. Thus permanent storage was unnecessary for the leading perfect-date bound under these edge conditions. At $c=0$ the bound drops to zero. Attainment with a general error is a separate question.
