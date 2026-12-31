# 40L · Motion on the frequency axis and a two-step bound

[Reader](doppler.md) · [Prior work](doppler-protocol.md) · [Data and controls](doppler-check.md)

## 1. A finite scale change

Let $H\ge0$ generate the free output evolution in [40K](persist-proof.md). Let a unitary on the tested output satisfy
$$
V^\dagger H V=e^u H,\qquad u>0.
$$
For a single right-moving massless sector a boost acts this way with an appropriate sign of rapidity. No assertion is made about arbitrary boosts of a three-dimensional field, a cavity at rest or an entire detector. A zero eigenspace is allowed. The unit of $H$ here is angular frequency.

Use $A=\Phi(|1\rangle\langle0|)$ and $\rho_i=\Phi(|i\rangle\langle i|)$ for an arbitrary channel. Suppose
$$
\tfrac12\|\rho_i-V\rho_i V^\dagger\|_1\le d_i.
$$
Writing $\mu_i$ for its spectral probability, comparison at threshold $e^u x$ gives
$$
\mu_i([x,e^u x))\le d_i\quad(x>0).
$$
Indeed the two probabilities below that threshold differ by exactly the interval mass. A calibrated controlled $V$ against a bypass gives minus probability $p_i=(1-\operatorname{Re}\operatorname{Tr}\rho_i V)/2$. Apply $V$ on a purification, then use pure-state trace distance and contractivity under partial trace. Thus $d_i=\sqrt{1-(1-2p_i)^2}$ suffices. If only an upper bound on $p_i$ is given it must be below one half to use it in this increasing branch. This argument needs no tomography or energy ordering of the labels.

One scale change does not imply absolute continuity. For example a bilateral discrete ladder $H|k\rangle=e^{ku}|k\rangle$ supports a unitary shift and a broad superposition on it can closely overlap its shift. A strongly continuous group of **all** scale changes precludes any positive eigenvalue, since an eigenvector would become orthogonal to itself for arbitrarily small nonzero shifts. This is an established consequence of the affine group, independent of the finite bound below.

## 2. Converting interval probabilities into an operator bound

Put $P_x=1_{[x,\infty)}(H)$, and use the uniform time average $R_i$ of $\rho_i$ over $[0,S]$. For $x>0$ one has
$$
\|P_xR_iP_x\|\le r_i(x)=\min\left(1,\ d_i\left(1+\frac{2\pi}{Sx(e^u-1)}\right)\right).
$$

Here is a proof for arbitrary spectral measures, including atoms. Write $h=x(e^u-1)$. Every interval of length strictly less than $h$ above $x$ has mass at most $d_i$. Factor $\rho_i=FF^\dagger$ and define $L$ on square-integrable vector functions of time by
$$
Lf=S^{-1/2}\int_0^S P_x U_s F f(s)\,ds .
$$
Then $LL^\dagger=P_x R_i P_x$. In a spectral representation, the fiber matrix of $F$ has squared Hilbert–Schmidt norm equal to the spectral density of $\mu_i$ relative to the control measure. Consequently
$$
\|Lf\|^2\le S^{-1}\int_{[x,\infty)}\left\|\int_0^S e^{-iys} f(s)\,ds\right\|^2 d\mu_i(y).
$$

For any list of frequencies separated by at least $h$, the sum of these squared transforms is at most $(S+2\pi/h)\int_0^S\|f(s)\|^2 ds$. Indeed majorize the time interval by the [Selberg function](doppler-protocol.md) with Fourier support $[-h,h]$ in angular units. Its integral is $S+2\pi/h$. Integration against the squared norm of a finite exponential sum leaves only diagonal terms by support and continuity at the boundary. Duality gives the stated estimate, also for vector coefficients.

To pass to the measure, let $Q(t)$ be its increasing quantile on the restricted mass interval $(0,M)$, without renormalizing. For $l>d_i$ and almost every $t\in(0,l)$ the finite list $Q(t+kl)$ with $k\ge0$ and $t+kl<M$ has spacing at least $h$. Otherwise a closed interval shorter than $h$ carries mass at least $l$. Integrate the separated estimate over $t$ and let $l\downarrow d_i$. This proves the bound. The argument with $F$ is important for mixtures. Partial trace alone need not reduce an operator norm.

## 3. Passing through two successive steps

Let the reference frequency be $\Omega>0$, choose $0<c<\Omega$, and set
$$
\eta=\min(1,2/[S(\Omega-c)]),\qquad r=r_1(c),\quad t=r_0(c),\quad z=r_1(2c).
$$
For independent uniform waits, the [tag contrast](persist-proof.md) obeys
$$
\boxed{ \sqrt{W_2(S)}\ \le\ \sqrt{rtz}+\eta\left(\sqrt r+\sqrt{r+\eta^2}\right). }
$$
The bound may be capped at one. It also holds with any other valid upper bounds on the three compressed state norms.

Write $B=B_S$, $P=P_c$, $Q=I-P$, $M=P_{2c}$. The factor from uniform waits at detuning $\nu$ has modulus $|\operatorname{sinc}(S\nu/2)|$. In the rows $QB$ all input frequencies are nonnegative, so every detuning has magnitude at least $\Omega-c$. The same holds for $(I-M)BP$. By the Hilbert–Schmidt kernel bound and $\|A\|_2\le1$, both blocks have Hilbert–Schmidt norm at most $\eta$.

The positive averaged channel block gives
$|\langle v,Bw\rangle|^2\le\langle v,R_1v\rangle\langle w,R_0w\rangle$.
Maximize over unit $v$ in $P$ and sum over an orthonormal basis of $w$ to get $\|PB\|_2^2\le r$. Also $\|MBP\|\le\sqrt{zt}$ and $\|B\|\le\|B\|_2\le\sqrt{r+\eta^2}$. Now
$$
B^2=MBP\,PB+(I-M)BP\,PB+BQ\,QB .
$$
Apply the operator norm on one factor and the Hilbert–Schmidt norm on the other. The result handles unlimited mass at frequency zero because both **destinations** of a resonant pair lie away from zero.

## 4. What infinitesimal geometry adds

Suppose a whole scale group exists and the two trace distances are bounded by $v_i u+o(u)$ as $u\downarrow0$. This is an extra regularity assumption. Divide the logarithmic axis into equal small intervals or take the limit directly in §2. One can use
$$
r_i(x)=\min(1,2\pi v_i/(Sx)).
$$
In particular the four-copy contrast is $O(S^{-3})$ for fixed $c,\Omega$. No uniform density near frequency zero is required. A finite comparison alone gives a finite ceiling, with no such asymptotic rate. For pure states the speed is the standard deviation of the dimensionless dilation generator when finite.

**The power cannot be improved in general.** Use a vacuum $v$ and normalized smooth packets $g,h$ with disjoint compact frequency supports close to $\Omega$ and $2\Omega$, nonzero at their centers. Mix the two isometries from input labels $(0,1)$ to $(v,g)$ and $(g,h)$ equally. The cross term is $(|g\rangle\langle v|+|h\rangle\langle g|)/2$. The scale speeds are finite. Centering the wait changes only an overall phase and conjugation. Put $k(u)=\operatorname{sinc}(u/2)$ and $p=|g|^2$. The squared output norm on $v$ is
$$
\frac1{16}\int |h(z)|^2\left|\int p(y)k(S(y-\Omega))k(S(z-y-\Omega))\,dy\right|^2 dz .
$$
At $z=2\Omega+b/S$ the inner integral multiplied by $S$ tends to $2\pi p(\Omega)k(b)$, by substitution, dominated convergence and the sinc convolution identity. The product of the two shifted sinc factors is integrable by Cauchy–Schwarz. Fatou gives $\liminf S^3W_2\ge(2\pi)^3p(\Omega)^2|h(2\Omega)|^2/16>0$. There is no claim of an optimal coefficient.

## 5. Remove the sign condition

Take a negative-frequency packet $f_-$, a zero state $v$ and a positive-frequency packet $f_+$, with reflected common density $p(x)$ for $x>0$. Mix the isometries $(f_-,v)$ and $(v,f_+)$ equally. Allow dilations on both frequency half-lines. For smooth packets with $p(\Omega)>0$ the speeds are finite, yet
$$
W_2(S)=\frac1{16}\left(\int_0^\infty p(x)\operatorname{sinc}^2(S(x-\Omega)/2)\,dx\right)^2
\sim\frac{(2\pi p(\Omega))^2}{16S^2}.
$$
The normalized squared sinc is an approximate identity. Continuity near $\Omega$ and finite total mass suffice by splitting off the region away from resonance. Here zero is the **intermediate** destination. This defeats the cubic conclusion. It is a different generator model from the physical nonnegative beam. Representing a real waveform by positive and negative conjugate coefficients does not turn these into independently preparable states.

## 6. The geometric assumption that remains

In the one-particle realization of [33Y](../ActionScale/boost-proof.md), use the primitive of the real field and the positive-frequency complex structure. After normalizing the wave to unit action norm, its squared difference from the stretched version is the harmonic boundary energy of that difference in the same convention. Divide by four for the minus probability of the pure comparison, with its phase fixed. A change of frequency variable turns multiplication of frequency into translation on a log axis. This explains the interval argument. Extending a controlled scale operation to an unknown mixed output or a detector requires a physical implementation. The general proof uses channel positivity, squared-amplitude probabilities, calibrated free evolution and an external reference, beyond the boundary construction.
