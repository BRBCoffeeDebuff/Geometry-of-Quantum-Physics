# 59V · A timing cost from the Gram matrix of the silent histories

[Reader](lastingdate.md) · [Checks](lastingdate-check.md) · [Literature and protocol](lastingdate-protocol.md)

### Hypotheses

Use $N$ equal ticks of length $h=L/N$ and a closed unitary $U=e^{-ihG}$ with a fixed $G\ge0$ in angular units. Count the launch mean of the **whole** generator. Use a pure initial vector $x_0$ in a blank subspace. Purification with a spectator covers mixed inputs. The same orthogonal readout distinguishes blank and first dates $1,\ldots,N$ at every check. If we check every tick, a first date must be correct on creation and unchanged on every later check through the horizon. No uncharged feedback, reset, fresh systems or extra timestamp between checks. All active devices are inside $U$. This is a grid condition. It says nothing about the intervening motion or permanent isolation after the horizon.

Write $p_j$ for first-date masses, $Q_j=\sum_{\ell\le j}p_\ell$, $Q_0=0$, $q=Q_N$. The subnormalized silent vectors and fresh report branches obey
$$
Ux_k=x_{k+1}+w_{k+1},\qquad
\|x_k\|^2=1-Q_k,\qquad \|w_j\|^2=p_j .
$$
Every $x_k$ is blank, and $U^l w_j$ is in date sector $j$ for $0\le l\le N-j$. The latter follows inductively from perfect retention under projective checks. Consequently omitting checks does not change the date probabilities. These assumptions are stronger than observing the same marginals in different runs.

### Lower bound

Let $T_{jk}=\langle U^j x_0,U^k x_0\rangle$, $0\le j,k\le N$. This is a Toeplitz matrix, constant along each diagonal. For $j\ne k$, unitarity and distinct date sectors give $\langle x_j,x_k\rangle=\langle x_{j+1},x_{k+1}\rangle$ as long as both advance. The first row equals that of $T$ since old reports are orthogonal to blank. Therefore
$$
\boxed{\quad T-\operatorname{diag}(Q_0,\ldots,Q_N)=[\langle x_j,x_k\rangle]_{jk}\succeq0.\quad} \tag{1}
$$
The last $m$ rows and columns of $T$ dominate $Q_{N-m+1} I_m$. By stationarity the same holds for the first $m$.

Fold $hG$ onto the circle using $x\in[0,2\pi)$ as in [59U](tickprice-proof.md), with probability law $\mu$. Write $d=Q_{N-m+1}$. Subtract $dI_m$ from the first $m$ rows and columns of $T$. The remaining positive Toeplitz matrix has a positive representing measure $\nu$ of mass $1-d$. Realize it by Gram vectors and isometrically shift the first $m-1$ to the last $m-1$, then extend to a unitary in their finite span. Its spectral measure on the first vector represents those moments. Thus $\mu$ agrees with $d$ times uniform angle plus $\nu$ through degree $m-1$.

### A failed shortcut

The uniform-node interpolation minorant from 59U at $m$ nodes integrates to $\pi(1-1/m)$ under uniform angle. It is tempting to multiply this by $d$. But that polynomial has derivative $1-m$ at zero because the sum of its nodal derivatives is zero and all the others equal 1. It goes **negative** just to the right. Its integral on $\nu$ may also be negative.

For $m=2,d=1/2$ take the first moment $z=(1-d)e^{-0.1i}$, which gives a moment matrix dominating $dI$. Put weight $w=|1-z|^2/[2(1-\Re z)]$ at angle $2\arctan((1-\Re z)/(-\Im z))$ and the rest at zero. The moment is $z$ but the mean angle is 0.74687, below the proposed 0.78540. This refutes the matrix shortcut. It makes no claim of a full dated clock with that moment sequence.

### Valid quantitative estimate

For $2\le m\le N+1$ put $k=\lfloor(m+1)/2\rfloor$, $Z=k(2k^2+1)/3$. Then
$$
h\langle G\rangle\ge \max\left\{d,\ \pi d-\frac{4\pi}{3 Z^{1/4}}\right\}. \tag{2}
$$
The first estimate uses $0\le1-\cos x\le x$ and its unit uniform mean. For the second take a symmetric random $u\in[-\pi,\pi]$ of density $|\sum_{j=0}^{k-1}e^{iju}|^4/(2\pi Z)$ as in 59U. For $0<\delta\le\pi$ average $(x+\delta+u)\bmod 2\pi$. This is a **nonnegative** trigonometric polynomial of degree at most $m-1$ and uniform mean $\pi$. Its $\mu$ integral is at least $\pi d$. Its value is at most $x+\delta+2\pi\Pr(u<-\delta)$, because wrapping down reduces the angle. The one-sided tail is at most $\pi^3/(6Z\delta^3)$ by integration of the fourth-power bound. Set $\delta=\pi Z^{-1/4}$. The folded mean is no greater than $h\langle G\rangle$. This proves (2).

### Attainment to leading order

Prepare a coherent sum of mutually orthogonal programs of weights $p_j$ and a stationary no-report branch of weight $1-q$. Each program starts at position 0 on a cycle of length $N+1$. A one-position shift has a positive logarithm with $hG$ eigenvalues $2\pi k/(N+1)$ for $0\le k\le N$. The initial position has equal spectral weights. A fixed readout on program $j$ says blank before position $j$ and date $j$ from then through position $N$. Every check agrees with the history. The cost is
$$
h\langle G\rangle=\pi q\,N/(N+1).
$$
The device encodes the answer distribution at preparation. It explains neither that distribution nor a stochastic choice. The date can disappear immediately after the horizon.

Let $Q_j=F(j/N)$ with $F(0)=0,F(1)=q$ and no terminal atom. Taking $m\to\infty$ and $m/N\to0$ in (2) proves
$$
\lim_{N\to\infty} h\inf\langle G\rangle=\pi q .
$$
If the only allowed date is the final tick, (2) gives zero and cannot decide the cost. If $q=0$ a stationary state suffices. No measurement information between grid points was assumed.

The cost multiplies **one tick duration** by the whole system's mean angular generator. Converting it to energy times time already assumes $\hbar$. This lower bound is compatible with the variable energy per cell in [59T](markcell.md) because the questions charge different physical quantities.
