# When the binary measurements can share an optimum

[Reader](pulsebits.md) · [Checks](pulsebits-check.md) · [Literature and protocol](pulsebits-protocol.md)

## Signals and records

Take pure states $|\psi_j\rangle=|\sqrt n\,i^j\rangle$ with $j=0,1,2,3$ equiprobable, in one received mode of frequency $\omega$. Mean excess energy is $n\hbar\omega$. A stable external phase reference is available. The axis is disclosed only after the classical record is fixed. Label record $l$ by the two adjacent possibilities $l,l+1$ modulo four, one on each axis. It scores if $j$ is either. The four records cover all pairs of guesses. They are also the joint eigenlabels of the two commuting [50R parity tests](maskwave-proof.md). A measurement with these outputs can be followed by preparation of the corresponding Bell state. Any channel followed by the parity tests instead induces such a measurement.

Write $p_k$ for the Poisson masses on photon numbers congruent to $k$ modulo four and $b_k=\sqrt{p_k}$. Normalizing the four orthogonal residue components gives
$$|\psi_j\rangle=\sum_{k=0}^3 b_k i^{kj}|k\rangle .$$
The argument below holds for any four pure cyclic states with this form. Zero masses can be handled by continuity. At vacuum success is $1/2$.

## A four-vector problem

Averaging over cyclic relabelings preserves the score. With $U=\operatorname{diag}(i^k)$ a covariant measurement has effects $U^l\Gamma U^{-l}/4$, where $\Gamma$ is positive with unit diagonal by completeness. On input zero the two successful guesses are 0 and 3. Expanding their sum cancels terms of separation two, giving
$$P=\tfrac12+\tfrac1{\sqrt2}\sum_{k=0}^3 b_k b_{k+1}\Re(e^{i\pi/4}\Gamma_{k,k+1})$$
with indices cyclic. Conjugate $\Gamma$ by the diagonal phases $e^{ik\pi/4}$, writing $\Gamma_{ij}=e^{i(i-j)\pi/4}G_{ij}$. Only the real part of $G$ contributes, still a positive correlation matrix. Write it as inner products of real unit vectors $v_i$. The last edge has a minus sign.

Fix $t=v_0\cdot v_2$. The two other vectors are independent optimization variables. Align $v_1$ with $b_0v_0+b_2v_2$ and $v_3$ with $b_2v_2-b_0v_0$. Take any unit vector for a zero sum. Thus, writing $E=p_0+p_2$, $O=p_1+p_3$, $w=2b_0 b_2$,
$$P_{\rm late}=\tfrac12+\tfrac1{\sqrt2}
\max_{-1\le t\le1}\left[b_1\sqrt{E+wt}+b_3\sqrt{E-wt}\right].$$
The optimum is $t=E(p_1-p_3)/(Ow)$ clipped to $[-1,1]$ when $Ow>0$. This follows by differentiation or Cauchy–Schwarz. These vectors in a plane also construct a measurement, proving attainment.

## Equality with an early question

The binary pure-state Helstrom success for a known diameter is
$$P_{\rm early}=\tfrac12+\sqrt{EO},$$
since the opposite-state overlap is $E-O$. The late expression attains this Cauchy–Schwarz ceiling exactly when
$$\left(\frac{p_0-p_2}{E}\right)^2+\left(\frac{p_1-p_3}{O}\right)^2\le1$$
for positive $E,O$. In a single coherent mode these ratios are $\cos n/\cosh n$ and $\sin n/\sinh n$, from the power series of the exponential. The condition reduces to $|\sin n|\le\sinh^2 n$. For $0<n<\operatorname{arsinh}1$, $\sinh^2 n-\sin n$ starts at zero with negative derivative, has positive second derivative and ends positive. It has exactly one positive zero there, $n_*=0.7538593203\ldots$. Beyond that interval $\sinh^2 n\ge1$. Hence equality for all $n\ge n_*$ is exact. The vacuum is a separate equality. At small $n$, late advantage above chance is asymptotic to $\sqrt{n/2}$ against $\sqrt n$ early.

A uniformly random common phase independently redrawn each launch with no accessible reference makes the four density matrices identical and both scores $1/2$. A controller given the label scores one. An ideal phase qubit encoding the four directions has late success $(1+1/\sqrt2)/2$ by [50R](maskwave.md). Ordinary optical heterodyne gives $(1+\operatorname{erf}\sqrt n)/2$ from its Gaussian quadrature variance $1/2$ in coherent-amplitude units. The different resources explain the different scores.
