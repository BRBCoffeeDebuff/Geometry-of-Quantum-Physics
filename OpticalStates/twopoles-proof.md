# 42E · Two independent one-pole filters

[Guide](twopoles.md) · [Prior work](twopoles-protocol.md) · [Check](twopoles-check.md)

## Lower bound for every symmetric input

Use the [42C model](spread-proof.md) of a normalized two-photon state $\rho$, possibly mixed, in one incident channel. Per leg the second moments of arrival time $u$ and angular frequency $x$ about 0 and $\Omega$ are at most $D^2,W^2$, with $\Omega\ge8W$, $L=DW\ge1/2$. On the unitary Fourier convention $F(u)=\int_0^\infty e^{-ixu}f(x)\,dx/\sqrt{2\pi}$ the storage row is

$$
 r_{t,a}f=\sqrt{2b}\int_{-\infty}^t e^{-(b+ia)(t-u)}F(u)\,du
 =i\sqrt{b/\pi}\int_0^\infty \frac{e^{-ixt}f(x)}{x-a+ib}\,dx .
$$

A balanced splitter with vacuum at its other input places one photon in each arm with probability $1/2$, preserving the joint spectral amplitude on that branch by symmetry. In each arm take $b=1/(2D)$ and independently average $r^*r$ over the rectangle $|t|\le6D$, $|a-\Omega|\le8W$ of dimensionless area $S=192L$. Denote this average by $E$. Stop and hold each register at its own time. The probability of a photon in each register given the pair is

$$
 p=\tfrac12\operatorname{Tr}\rho(E\otimes E).
$$

For any normalized wave the full-plane integral of $|r|^2\,dt\,da/(2\pi)$ is one. Indeed by Plancherel in $a$ the time marginal is the arrival law convolved with an independent positive exponential of rate $2b$. By Plancherel in $t$ the pitch marginal is the frequency law convolved with a centered Cauchy of scale $b$. Negative pitches in this identity are integration variables only. This is the usual phase-space isometry and marginal theorem, compressed to positive incident frequencies. It also holds by mixing. Thus $J=SE/(2\pi)$ lies between zero and identity.

In the one-body marginal, an arrival in $[-3D,3D]$ followed by a delay of at most $3D$ stays inside the time window. A frequency within $4W$ of the carrier shifted by at most $4W$ stays inside the pitch window. Chebyshev and a union bound on the two margins give

$$
 \langle I-J\rangle\le\delta=\tfrac19+e^{-3}+\tfrac1{16}
                 +\tfrac2\pi\arctan(1/(8L))<0.38 .
$$

The tensor square of $I-J$ is positive. Expanding it gives the uniform floor

$$
 p\ \ge\ \tfrac12(2\pi/S)^2(1-2\delta).
$$

No statistical independence of the two incident photons was assumed. Independence of the chosen settings is essential to this factorization. For $D=W=1$ the floor is .00021143718 per pair, already including the chance they both went to the same arm.

## Sharpness even for known pure products

Rescale time to $D=1$. For large $L$ take $n=\lfloor L/(2\pi)\rfloor$, $c=(n-1)/2$ and
$\epsilon_j=(-1)^{\#\text{ overlapping 11 in the binary expansion of }j}$.
Let $H(\xi)=\cos(\xi/4)\mathbf1_{|\xi|\le2\pi}/\sqrt{2\pi}$. Its time transform is
$h(v)=\operatorname{sinc}(2v-1/2)+\operatorname{sinc}(2v+1/2)$ with $\operatorname{sinc}(u)=\sin(\pi u)/(\pi u)$. Use the same wave in both slots,

$$
 F(u)=e^{-i\Omega u}\sum_{j=0}^{n-1}\epsilon_j h(nu-j+c).
$$

The sums over all $2\pi$ translates of $|H|^2$, $|H'|^2$ and $HH'$ are $1/(2\pi)$, $1/(32\pi)$ and zero almost everywhere by the complementary sine and cosine. The zero boundary values make the first weak derivative square integrable. Integrating the first identity against integer Fourier phases proves orthonormality of the integer translates of $h$. Applying all three to the derivative of $H(\xi)\sum_j\epsilon_j e^{i(j-c)\xi}$ gives

$$
 \|F\|^2=1,\qquad \int u^2|F|^2du=
 \frac{(n^2-1)/12+1/16}{n^2}.
$$

Support is inside $\Omega\pm2\pi n$, hence strictly positive and within the bandwidth cap. Set $y=nt+c$, $p'=(a-\Omega)/n$, $\gamma=b/n$. Substitution in the time integral leaves, up to an overall phase,

$$
 \sqrt{2\gamma/n}\int_{\mathbb R} h(v)e^{ip'v}
 \sum_{\substack{0\le j<n\\j\le y-v}}
 \epsilon_j e^{ip'j} e^{-\gamma(y-v-j)}\,dv .
$$

For $0<\gamma\le1$, start at the last eligible integer. Drop the common decay factor of modulus at most one and read the finite series backwards with weights $z^k$, $z=e^{-\gamma}$. Every unweighted partial sum through index $k$ has magnitude at most $\sqrt{10(k+1)}$ by [Balister, Theorem 3](https://arxiv.org/pdf/1909.08777#page=2), also after padding with zeros. Abel summation bounds the weighted sum by $(1-z)\sum_{k\ge0}z^k\sqrt{10(k+1)}\le\sqrt{10/(1-z)}$ by concavity. Since $h=O((1+v^2)^{-1})$ by cancellation in the sinc sum, its absolute integral is finite. The row magnitude is $O(n^{-1/2})$ uniformly.

For $\gamma\ge1$ the absolute sum of integer translates of $h$ is uniformly bounded by the same decay. The exponential kernel has integral $\sqrt{2/b}\le\sqrt{2/n}$. At zero coupling there is no capture. This proves single storage at most $C/n$ in probability for a fixed universal $C$, regardless of tuning, linewidth and stop time.

For this product input the two-arm probability is at most $C^2/(2n^2)$. Even if we allow any number of parallel isolated arms with frequency-independent passive power weights $w_j$ summing to at most one, the total probability of storing both anywhere is $(\sum_j w_j|r_j f|^2)^2\le C^2/n^2$ by linear propagation of the occupied mode. Randomizing the hardware preserves the bound. Therefore the optimal worst-case order for the independent split receiver is $\Theta(L^{-2})$ even if it knows the state ahead of time. This statement covers no in-flight switching, frequency sorting, coherent processing before the filters or broadband integration. Each can change the class of receiver.
