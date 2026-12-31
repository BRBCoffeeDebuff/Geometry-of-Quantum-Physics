# A perfect comb fixes its entire power response below one period

[Picture first](teeth.md) · [Comparison and references](teeth-protocol.md) · [Checks](teeth-check.md)

## Statement

Use [44X's passive column](lastwave-proof.md) in dimensionless time $u=\Omega t$ and detuning $x=(\omega-\omega_0)/\Omega$, with **adjacent** tone spacing $\Omega>0$ in radians per second. The response measure is finite and supported in $[0,B]$. The norm of the transfer is at most one for every real frequency. Disjoint observed ports $j=0,\ldots,N-1$ are orthogonal projections, each possibly collecting several modes. $N\ge2$. Normalize by input power. Assume

$$
p_j(n)=\mathbf1_{\{n\equiv j\bmod N\}},\qquad n\in\mathbb Z .
$$

This is an ideal envelope model on the entire line. No repetition property of amplitudes, output phases, impulse spacings or intermediate powers is assumed. Put $\Delta=2\pi/N$ and define

$$
D_j(x)=\frac1N\sum_{k=0}^{N-1}e^{ik\Delta(x-j)},\qquad
P_j(x)=|D_j(x)|^2=
\frac{\sin^2\pi x}{N^2\sin^2(\pi(x-j)/N)}
$$

with continuous limits. Ordinary Fourier recombination of $N$ paths gives these amplitudes and conserves power by orthogonality. This is the [known design](teeth-protocol.md). Its powers give the inverse squared chord rule because the numerator is common.

* $B\ge B_0=2\pi(1-1/N)$. At equality the projected response in each port is $D_j$ times a constant unit vector. This concerns the external driven column.
* For **every** $B_0\le B<2\pi$, necessarily $p_j=P_j$ everywhere. Constant output phases and distinct added port delays within the slack cannot be determined from these data.
* At $B=2\pi$, the possible power tables are exactly
$$
p_j(x)=P_j(x)+c_j\sin^2\pi x,\quad c_j\ge-1/N^2,\qquad\sum_j c_j\le0.
$$
Equality in the sum is lossless in the observed ports. Any missing power is included, never normalized away.

## Proof from two pieces of information per tone

At each integer, every power attains a global maximum or minimum, so its derivative vanishes. The same is true for $P_j$. Their difference $f$ is the Fourier transform of a finite complex measure $\mu$ supported on $[-b,b]$, $b=\max(B,B_0)$, by forming the two autocorrelations. Both $f(n)$ and $f'(n)$ vanish for every integer.

Push the two measures $d\mu(u)$ and $u\,d\mu(u)$ onto the circle modulo $2\pi$. All integer Fourier coefficients vanish, hence both pushed measures are zero by uniform density of trigonometric polynomials. For $b<2\pi$ each residue has at most two representatives. On pieces where the representatives are $r,r+2\pi$, the equations on their translated measures are $\mu_1+\mu_2=0$ and $r\mu_1+(r+2\pi)\mu_2=0$. Subtraction gives zero separately. A singleton is immediate. Thus $f=0$, including for singular and atomic responses.

The coefficient of $P_j$ at the outermost positive time difference $B_0$ has magnitude $1/N^2$. No autocorrelation from a shorter interval could produce it. This proves the lower bound and the whole interval of rigidity. At $b=2\pi$ the only triple is $-2\pi,0,2\pi$. The two moment equations leave weights proportional to $(1,-2,1)$, exactly the real multiple of $\sin^2\pi x$ in the statement. Nonnegativity gives $c_j\ge-1/N^2$ by minimizing $P_j/\sin^2\pi x$ away from the integers, taking a limit if needed. Contraction gives the sum constraint.

For sufficiency multiply $D_j$ by
$$
(1+s_j)/2+(1-s_j)e^{i\Delta(x-j)}/2,\qquad s_j=\sqrt{1+N^2c_j}.
$$
Its squared modulus is $1+N^2c_j\sin^2(\pi(x-j)/N)$. This adds at most one step of duration. The **whole column** is contractive. Individual factors with $s_j>1$ cannot be installed as passive amplifiers in separate arms. Instead add a dump amplitude $\sqrt{-\sum c_j}(1-e^{2\pi i x})/2$ and synthesize the joint polynomial column of unit norm. To see this directly, write $h(z)=\sum_{k=0}^L a_k z^k$, $z=e^{i\Delta x}$. The outermost norm coefficient gives $a_L^\dagger a_0=0$. With $Q$ the orthogonal projection onto $a_L$, multiply by $I-Q+z^{-1}Q$ to remove the highest degree without producing a negative one. This preserves norm. Iterate to a constant and reverse using ordinary mixing and one-step delays. Thus the endpoint examples require no gain.

## Why the shortest waveform itself is fixed

For each port fold its vector measure on the circle. Translating by $\Delta$ multiplies the $n$th transform sample by $e^{in\Delta}$. Only residue $j$ is present, so by Fourier uniqueness the translated measure is the old one times $e^{ij\Delta}$. Its support consists of full orbits. In $[0,(N-1)\Delta]$ only the orbit of zero fits. Each successive mass is the previous mass times $e^{-ij\Delta}$. The norm at $n=j$ fixes the initial vector's norm to $1/N$. Since all port powers already sum to one, no hidden port of this column remains. Changing the common front time only multiplies by a phase ramp.

## Failure with finitely many calibration tones

Let $S$ be any finite nonempty list. Multiply the Fourier column by
$$
e^{i|S|d x}\left(1-a\prod_{n\in S}\sin^2(d(x-n)/2)\right),
\quad 0<a<1,\quad d>0.
$$
The extra delays lie in $[0,2|S|d]$. The factor is contractive, preserves all selected powers and changes almost every other reading. Choose $d$ small enough for any strictly positive excess span. The counterexample permits loss. It refutes **exact** uniqueness with finite calibration in this class. It gives no lower limit on how well an experiment can approximate the ideal response. The first failure above for the infinite assignment is already lossless.
