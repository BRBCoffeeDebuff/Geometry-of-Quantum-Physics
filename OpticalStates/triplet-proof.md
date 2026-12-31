# A three-mode witness with an elementary bound on the alternative

[Reader](triplet.md) · [Checks](triplet-check.md) · [Literature and protocol](triplet-protocol.md)

For uniform phase $\theta$, prepare
$$
|\psi_\theta\rangle=\frac{3|0\rangle+\sqrt6\,e^{i\theta}|1\rangle+e^{2i\theta}|2\rangle}{4}.
$$
The labels are three modes with phase orders $0,1,2$, not photon numbers. The norm is one and the mean order is $(6+2)/16=1/2$. Use the Fourier basis with centers $\phi_j=2\pi j/3$, $j=0,1,2$. One output has probability
$$
p_j(\theta)=\frac13\left[1+\frac{\sqrt6}{2}\cos(\theta-\phi_j)+\frac38\cos(2(\theta-\phi_j))\right].
$$
All three sum to one. When told the opposite pair, choose the candidate closer to the recorded center. Integrating over each wrong semicircle gives
$$
e_{\rm direct}=\frac12-\frac{\sqrt6}{2\pi}=0.1101515994\ldots .
$$
The second harmonic drops out of that average. At $\theta=0$, port zero has probability about 0.86658 and the other two jointly have probability about 0.13342. For the opposite input, the error is the probability of port zero. No tunable fit is used. The same computation is ordinary three-component wave interference with one quadratic sample.

## A lower bound for every three-symbol compression of one angle

Keep the hypotheses of [51V](anglebins-proof.md), $m=2,k=3$ and mean order at most $1/2$. Every such strategy can be matched or improved by equal bins and one normalized analytic wave with coefficients $c_j$. For $A_h=\sum_{j\ge0}|c_j c_{j+h}|$, the Toeplitz entries in 51V give
$$
1/2-e_{\rm bin}\le \frac{3\sqrt3}{\pi^2}
\sum_{\substack{h\ge1\\\gcd(h,6)=1}}\frac{A_h}{h^2}.
$$
Indeed the two sinc factors give zero for multiples of two or three. For every other order the two sine magnitudes are one and $\sqrt3/2$.

By Cauchy–Schwarz and the mean bound, $A_h\le1/\sqrt{2h}$. For the first order improve this by applying
$$
2|c_jc_{j+1}|\le r_j|c_j|^2+|c_{j+1}|^2/r_j,\quad
r_0=3/4,\quad r_1=5/12,\quad r_{j\ge2}=1/3.
$$
The resulting coefficient of $|c_j|^2$ is at most $3/4+j$, giving $A_1\le5/8$. The remaining reciprocal squares sum to $\pi^2/9-1$ by removing multiples of two and three from the Basel series. Therefore
$$
e_{\rm bin}\ge\frac12-\frac{3\sqrt3}{\pi^2}
\left(\frac58+\frac{\pi^2/9-1}{\sqrt{10}}\right)
=0.15486331\ldots .
$$
For a rational check use $3.14159<\pi<3.14160$, $\sqrt3<1.7321$, $\sqrt{10}>3.1622$ to retain $e_{\rm bin}>0.154$. The actual optimum is estimated more closely in [51V](anglebins-check.md).

For $2^{20}$ equally spaced midpoint offsets per half-turn, the prior penalty in [51R](clocktest-proof.md) is below 0.000817. After another 0.003 absolute allowance the bound still exceeds 0.15. The comparison does not require a hidden cycle window since the three-mode phase law is periodic by preparation.

## What is being charged

The mean is the generator of the controlled phase, with unit spacing. For three frequency bins $\omega_c+n\Omega$ and time shifts this can be realized at fixed photon number by a relative delay of angle $\theta$ up to orientation. The common carrier phase drops out. A photon has energy $\hbar(\omega_c+n\Omega)$, so the mean order only measures the sideband part in units $\hbar\Omega$ above the carrier per photon. With the specified incoherent photon-number mixture, average total order is $(0.994+2\cdot0.002)/2=0.499$. The carrier, external reference and mixer drive are additional resources. A noiseless independent true-angle record could solve the task perfectly by reporting a third of the dial. It is not an output of the stated bounded-order orbit. A second measured coordinate or an angle with side information also changes the tested class.
