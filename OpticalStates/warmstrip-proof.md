# Two thermal boundary conditions and incompatible optimal pulses

[Explanation](warmstrip.md) · [Prior art](warmstrip-protocol.md) · [Numerical and experimental checks](warmstrip-check.md)

## 1. What is measured

Let the free field start in a common product of oscillator Gibbs states at temperature $\Theta>0$. A path label applies one of two prescribed displacements. There are no other sources of phase noise and no access to a purification unless explicitly added. For continuum formulas take the limit of ordinary frequency sums on the involved modes. A normalizable global Gibbs vector in infinite space is unnecessary. Assume thermal Gaussian correlations with the displayed spectral density and finite weighted displacements. Restrict to the full accessible field. We supply ordinary quantum superpositions, a calibrated $b=\hbar$, and the Born rule.

Let the real difference signal $v(t)=\sqrt{E_\Delta/T}\,g(t/T)$ have support $[0,T]$, with $\|g\|_2=1$ and moments zero through order $m-1$ for $m\ge1$. Write $a=b/(2 k_{\rm B}\Theta T)$, $L=E_\Delta T/b$ and $x=\omega T$. The [known thermal oscillator factors](warmstrip-protocol.md) give visibility $V$ and **root** fidelity $F=\|\sqrt{\rho_+}\sqrt{\rho_-}\|_1$,
$$
 V=e^{-L D_a(g)/2},\qquad F=e^{-L R_a(g)/2},
$$
$$
 D_a,\ R_a=\int_0^\infty|\hat g(x)|^2
 \{\coth(ax),\ \tanh(ax)\}\frac{dx}{\pi x}. \tag{1}
$$
Indeed a single mode with displacement difference $\alpha$ and occupation $\bar n$ has absolute displacement characteristic function $\exp[-|\alpha|^2(2\bar n+1)/2]$ and displaced-state root fidelity $\exp[-|\alpha|^2/(2(2\bar n+1))]$. Here $2\bar n+1=\coth(ax)$. This follows from the thermal Gaussian quadrature law and equal-covariance Gaussian fidelity. Products give (1). A common relative displacement phase can be compensated in the path analyzer.

For a purification held untouched, the actual conditional joint pure-state overlap is the absolute thermal characteristic function $V$. Maximization over possible unitaries on the purifier gives $F$ by the trace norm variational formula. Reading the accessible field alone gives the equal-prior success bounds
$$
 \Phi(\sqrt{LR_a})\ \le\ P_{\rm opt}\ \le\ \frac{1+\sqrt{1-F^2}}{2} . \tag{2}
$$
For the upper bound, purify the states at overlap $F$ and apply pure-state discrimination before discarding the extra system. For the lower bound align the measured quadrature with the displacement difference on each mode. With quadrature variance $(2\bar n+1)/2$ and mean difference $\sqrt2|\alpha|$, weight the independent Gaussian readings by their mean difference divided by variance. After midpoint subtraction and variance normalization the score has unit variance and means $\pm\sqrt{LR_a}$. Threshold at zero. The Gaussian cumulative distribution is $\Phi$. This bound needs phase-sensitive access to all relevant modes. Restricted collection can worsen it.

## 2. One strip

Put $f(u)=\int_{-\infty}^u g(w)\,dw$. On $\mathbb R\times(0,a)$ fix the bottom trace $f$. Minimize the integral of squared gradient. For each frequency $k=|x|>0$, the minimizing mode at height $y$ is the bottom amplitude times
$$
 \frac{\sinh(k(a-y))}{\sinh(ka)}\quad\text{or}\quad
 \frac{\cosh(k(a-y))}{\cosh(ka)}
$$
for zero top value or natural zero normal derivative, respectively. Integration by parts gives the corresponding costs $k\coth(ka)$ and $k\tanh(ka)$ times the squared bottom amplitude. Orthogonality to variations proves minimality. Parseval gives exactly (1). There is a precise boundary representation of two quantum observables. This is a variational identity given the field model. No second physical time variable has been posited.

At finite $a$, $0<R_a<C_m$ and $D_a>R_a$ for unit inputs, with $C_m$ from [47B](softrecord-proof.md). Also
$$
 LR_a<La=\frac{E_\Delta}{2 k_{\rm B}\Theta}.
$$
This bound is independent of the action scale at fixed physical energy and temperature. In the vacuum limit $a\to\infty$, both forms tend to the same half-plane cost by dominated convergence. With nonzero area $D_a$ diverges as the inverse infrared cutoff while $R_a$ stays bounded. The original unregularized displacement then fails the finite vacuum action assumption. A cutoff calculation alone cannot specify a physically admissible source.

## 3. No common eigenfunction at any positive finite temperature

The two kernels on the unit interval, up to constants removed by the zero mean, are
$$
 K_D(r)=-\pi^{-1}\log|\sinh(\pi r/(2a))|,\qquad
 K_R(r)=-\pi^{-1}\log|\tanh(\pi r/(4a))|.
$$
To derive them subtract a reference cosine before integrating the singular part as in 47B. For $\coth(ax)$ use $1+2\sum_{n\ge1}e^{-2nax}$ and integrate differences of damped cosines. The product $\prod_{n\ge1}(1+r^2/(2na)^2)=\sinh(\pi r/(2a))/(\pi r/(2a))$ gives $K_D$. The small-frequency difference cancels the pole. The correction series is absolutely summable on a compact interval after subtraction. Use $\tanh z=2\coth(2z)-\coth z$ for $K_R$. Both are a logarithmic singularity plus an analytic function of $r$ near the real interval.

Project onto the moment subspace $H_m$ of 47B on both sides. The operators are positive and compact. Both have strictly decreasing positive-frequency multipliers $\coth(ax)/x$ and $\tanh(ax)/x$. For the second use $\sinh(2ax)>2ax$. The primitive and min-max proof in [47B §1](softrecord-proof.md) applies verbatim with the covariance of $x^{-2}$ and the respective strictly decreasing multiplier. Integrability for the integrated trial follows from its vanishing area. Thus each spectrum is simple and alternating. In particular the leading modes have the same parity.

Suppose a nonzero $g$ is an eigenfunction of both, with eigenvalues $d,r$. We have $d>r$ by (1). The kernel difference is $-2\pi^{-1}\log\cosh(\pi u/(4a))$ up to a constant, analytic on a neighborhood of the real segment of differences. Hence $(d-r)g$ is analytic across the closed interval, since the projection subtracts only a polynomial and integration preserves analyticity on a smaller common complex neighborhood.

But an analytic eigenfunction of either logarithmic operator is impossible. On the open interval the derivative of its singular convolution is
$$
 -\frac1\pi\left[g(t)\log\frac{t}{1-t}
       +\int_0^1\frac{g(y)-g(t)}{t-y}\,dy\right].
$$
The divided difference term is analytic near $t=0$ by removability and integration. The regular part and polynomial are analytic as well. Any first nonzero Taylor coefficient of $g$ leaves a nonanalytic power times $\log t$ in this derivative. Thus all coefficients vanish, forcing $g=0$. This contradiction proves that **no common nonzero eigenfunction exists**, even below the optimum. At zero temperature the operators coincide, so the finite-width premise matters.

## 4. Hot or long limit

Let $d_m(a),r_m(a)$ denote the two maxima. Let $\lambda_j$ here mean the minimum Dirichlet derivative energy of unit functions in $H_0^1(0,1)$ orthogonal to polynomials of degree below $j$, with no constraints when $j=0$. Then
$$
 \lim_{a\downarrow0} a d_m(a)=1/\lambda_{m-1},\qquad
 r_m(a)=a-\lambda_m a^3/3+o(a^3). \tag{3}
$$
For the first, $0\le\coth z-1/z\le z/3$ by the partial fractions of $\coth$ or differentiating the product above. Uniformly, $aD_a$ is within $a^2/3$ of the squared norm of the primitive. The primitives range over zero-endpoint functions with $m-1$ canceled moments and derivative norm one, by integration by parts.

For the second use $1-\tanh z/z=\int_0^1\tanh^2(sz)ds$. The multiplier of $3(a-R_a)/a^3$ for unit inputs is
$$
 h_a(x)=3\int_0^1[\tanh(sax)/a]^2ds .
$$
It increases with $|x|$ and increases to $x^2$ as $a\downarrow0$. A fixed admissible Dirichlet function proves the upper limit for the minimum. Conversely a minimizing sequence at $a_n\downarrow0$ has bounded integrated $h_{a_n}$. Its Fourier tails above $K$ are bounded by that constant divided by $h_{a_n}(K)$, which tends to $K^2$. With fixed support this gives strong $L^2$ subsequential compactness by frequency truncation, using compactness of the finite-band Fourier restriction on an interval. The limit has unit norm and retains the moments. Restricting first to any bounded frequency range and then increasing it shows its zero extension has squared derivative norm no greater than the lower limit. Thus it belongs to $H_0^1$ and gives the required lower bound. For instance $\lambda_0=\pi^2$ and $\lambda_1=4\pi^2$. The first odd Dirichlet mode about the midpoint is $\sin(2\pi u)$. An even zero-mean function has an odd primitive with strictly smaller derivative quotient by Cauchy–Schwarz and strict Fourier spread. This proves the second value.

At fixed positive temperature and fixed $E_\Delta$, lengthening a balanced shape makes $LD_a$ grow quadratically in duration, but $LR_a$ stays bounded. If $E_\Delta$ also decreases as $1/T$, the first exponent still diverges while the second goes to zero. This finite-pulse sequence can erase path interference arbitrarily well while leaving almost no information in the accessible thermal field. It is not a model of irreversible selection.
