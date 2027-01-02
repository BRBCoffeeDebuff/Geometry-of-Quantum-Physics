# 89S · How much timing information survives a bright peak?

[Index](README.md) · [Prior work and test design](brightlimit-protocol.md) · [Program](brightlimit.py) · [Data](brightlimit-data.csv) · [First spectrum](brightlimit-gaps.csv) · [Integer tests](brightlimit-exact.csv) · [Edge tests](brightlimit-edges.csv) · [Grid](brightlimit-grid.csv) · [Controls](brightlimit-controls.csv) · [Sign checks](brightlimit-trials.csv) · [Precision](brightlimit-budget.csv) · [Replay](README.md#replay)

Suppose a meter reports **99.9% of the largest possible mean squared intensity** of a pulse. Can a very different pulse be hiding behind the number? With equally spaced, equally strong lines and the calibrated response in [89R](intensityfit.md), the relative RMS waveform error is at most **2.61%** after shifting time and rotating the common phase. This holds even if a few individual tones point the wrong way.

![The guarantee for sixteen tones tightens near the maximum. Computed small-error coefficients follow the exact expression at all tested sizes.](brightlimit.png)

The left plot shows the original comparison with the intermediate bound $F\le e$. The stronger result below lowers the green curve further. The right plot shows what made the improvement possible. After removing two unobservable rotations, even the hardest phase change to detect exacts a calculable loss.

## Result and limits

Use $d\ge2$ consecutive tones in one mode. Shift the index to $0,\ldots,d-1$, which changes only the choice of common phase. Write

$$
J=\left\langle\left|\sum_j z_j e^{ijx}\right|^4\right\rangle,\qquad
J_*=(2d^3+d)/3,\qquad c_d=J_*/d^3,\qquad e=1-J/J_*,
$$

$$
|z_j|=1,\qquad F=\min_{\beta,\theta} d^{-1}\sum_j |z_j-e^{i(\beta+j\theta)}|^2 .
$$

Averages are over one beat period. $F$ is the relative squared waveform error. From the measured fractional deficit alone,

$$
\boxed{\quad e\le0.0032\quad\Longrightarrow\quad F\le0.68 e.\quad}
$$

The limiting best uniform slope as $e$ tends to zero is **$2/3$**. The threshold and the finite slope 0.68 are sufficient. We have no proof of their optimality at finite deficit. The threshold matters. On three tones take $(1,1,-1)$. The peak field magnitude is $\sqrt5$, $J=11$ and $J_*=19$. Thus $F=2-2\sqrt5/3$ and $e=8/19$. Even $F\le1.1 e$ fails.

The [protocol](brightlimit-protocol.md) separates the initial goal $1.1 e$ through 0.0022 from the later observation of an exact matrix gap. [Maldague, Theorem 1.1 and §6.2](https://arxiv.org/pdf/1802.01748#page=3) already relates the deficit to squared phase distance on continuous intervals. [Shir et al., Appendix](https://arxiv.org/pdf/1112.4454#page=27) study second derivatives of the same optical objective. The finite constants here use the classical Hahn difference operator. No assertion of priority is needed.

## First remove the two freedoms

Rotate the optimal line away. The remaining sequence is $1+u_j$, where $u=x+iy$ is a complex vector. Use $x$ here for the real part of the error rather than the time variable. At a minimum on the two circles,

$$
\sum_j y_j=\sum_j j y_j=0,\qquad x_j=-|u_j|^2/2,\qquad
\|u\|_2^2=dF,\quad\|x\|_1=dF/2 .
$$

The two zero sums follow by differentiation. The identity for $x$ is exact on the circle even at a half turn. A false choice of phase or delay would leave a nonzero fit error for a perfectly aligned pulse.

Let $K_{ij}=d-|i-j|$, $R$ reverse a vector, $m_j=d(d+1)/2+j(d-1-j)$ and let $\mathbf1$ be the length-$d$ vector of ones. Put $A=\mathbf1*\mathbf1$, $B=\mathbf1*u$ and $C=u*u$ with ordinary zero-extended convolution. Since $J=\|A+2B+C\|_2^2$ and $J_*=\|A\|_2^2$, expansion gives

$$
\begin{aligned}
d^3 c_d e={}&2\sum_j m_j |u_j|^2
-x^\top(4K+2KR)x-y^\top(4K-2KR)y\\
&-4\operatorname{Re}\langle B,C\rangle-\|C\|_2^2 .
\end{aligned}
$$

Indeed $\sum_i A_{i+j}=m_j$, the Gram matrix of shifted copies of $\mathbf1$ is $K$ and $A_{i+j}=(KR)_{ij}$. All quadratics use real coordinates. The imaginary part therefore has matrix

$$
H=2\operatorname{diag}(m)-4K+2KR .
$$

## An exact lower bound on that matrix

For $d\ge3$ we show that on the orthogonal complement of the constant and index vectors,

$$
\min_{y\ne0}\frac{y^\top H y}{d^2\|y\|_2^2}=1+\frac1d .
$$

Let $s_i=\sum_{j=0}^{i-1} y_j$ for $1\le i\le d-1$, with $s_0=s_d=0$. Then $y_j=s_{j+1}-s_j$ and $\sum_{i=1}^{d-1}s_i=0$ by the other zero sum. The convolution $\mathbf1*y$ consists of the partial sums and their negatives separated by zero. Hence $y^\top K y=2\|s\|^2$. Reversing $y$ reverses and negates $s$. Write $R'$ for this shorter reversal, without the minus sign. Direct substitution gives

$$
y^\top(H-d(d+1)I)y
=2s^\top(L-4I-2R')s,\qquad
s^\top Ls=\sum_{j=1}^{d-2}j(d-1-j)(s_{j+1}-s_j)^2 .
$$

Here is the needed [Hahn identity](https://dlmf.nist.gov/18.22.ii) in elementary form. On the $n=d-1$ sites $i=1,\ldots,n$ the operator takes a polynomial $p$ to

$$
(i-1)(n+1-i)\{p(i)-p(i-1)\}
+i(n-i)\{p(i)-p(i+1)\}.
$$

The boundary weights vanish. On $p(i)=i^k$ the degree $k+1$ terms cancel and the coefficient of $i^k$ is $2k+k(k-1)=k(k+1)$. Polynomials through degree $n-1$ span the sites. The symmetric matrix thus has these distinct eigenvalues in degree order. Reversal commutes with it and the leading term changes by $(-1)^k$, so the degree-$k$ eigenvector has exactly that parity.

The zero sum excludes degree zero. On odd degrees $4I+2R'$ equals 2 and $k(k+1)\ge2$. On the remaining even degrees it equals 6 and $k(k+1)\ge6$. This proves positivity of the difference. Degree one attains equality. Its first differences are constant inside, with equal corrections at the two endpoints. For two tones every phase pair fits exactly.

For comparison, before noticing this spectrum we used only $\|s\|^2\le\|y\|^2/(4\sin^2(\pi/d))$. Append the zero site, use the mean-zero periodic sequence of length $d$ and its first nonzero Fourier frequency. Bounding the two $K$ terms together by $12\|s\|^2$ gives the lower coefficient $1+1/d-3/(d\sin(\pi/d))^2$ plotted in orange. The edge weights in $L$ recover the discarded information.

## From the exact quadratic result to a finite reading

For the real part, use $2m_j\ge d(d+1)$ and
$x^\top(4K+2KR)x\le6d\|x\|_1^2=1.5 d^3F^2$. For the last term, Young's inequality gives $\|C\|_2^2\le\|u\|_1^2\|u\|_2^2\le d^3F^2$.

For the cubic term, $\operatorname{Re} B=\mathbf1*x\le0$ and $x*x\ge0$ entrywise. Their product cannot increase $\operatorname{Re}\langle B,C\rangle$. Use $\|y\|_1\le d\sqrt F$ on the two remaining products to obtain

$$
\operatorname{Re}\langle B,C\rangle
\le \|x\|_1\|y\|_1^2+2\|y\|_1\|x\|_1\|y\|_1
\le1.5d^3 F^2.
$$

Putting all terms together yields the exact inequality

$$
c_d e\ \ge\ F(1+1/d-8.5F).
$$

This alone admits a distant solution. To exclude it, retain the actual cost of projecting the triangle mean to the circle in [89R](intensityfit.md). With $M=d(d-1)/2$ unit entries, their variance sum $P$ is at most $10d^2 c_d e$. Thus $P/M\le20c_d e\,d/(d-1)<0.068$ for $d\ge3$ and $e\le0.0032$. The projection costs $2/(1+\sqrt{1-P/M})<1.018$ instead of the crude factor 2. Using $5P/(d(d+1))$ times this cost gives $F\le34 e$.

If $e=0$, use exact alignment. Otherwise put $r=F/e$. We have $r(1+1/d-8.5 e r)\le c_d$. The left side is concave in $r$. At both $r=0.68$ and $r=34$ it exceeds $c_d=(2+1/d^2)/3$ even with $e=0.0032$. In particular $0.68(1-8.5\cdot0.0032\cdot0.68)=0.66742272>2/3$ and $0.68/d>1/(3d^2)$. That excludes the entire interval $[0.68,34]$. No choice of a small root by assumption was needed.

## How close is the constant?

Since $F\le0.68e$, the same inequality gives $r\le c_d/(1+1/d-8.5\cdot0.68e)$ in the stated range. The upper limit as $e\to0$ is at most $2/3$ uniformly, since $c_d/(1+1/d)\le2/3$.

For the reverse direction fix $d\ge3$ and rotate just the two edge tones through a common small angle $\epsilon$. After subtracting the mean of the indicator of those edges, its derivative vector is proportional to the equality vector of the matrix bound. The best delay remains zero for sufficiently small $|\epsilon|$. At zero perturbation the unique intensity maximum on a period occurs at time zero with strictly negative second derivative there. The perturbation preserves reflection symmetry. By compactness away from the peak and strict concavity near it, the peak stays there. The best common phase is the argument of the mean, whose derivative removes exactly the mean indicator. The exact expansion then gives

$$
\lim_{\epsilon\to0}\frac{F}{e}=\frac{c_d}{1+1/d}.
$$

Taking $d$ large proves sharpness of the uniform limiting coefficient. It need not work at a nonzero deficit. The 4,097-tone two-edge reversal gives a fitted ratio near 0.66748. The finite slope has some room above the limit.

## Falsification and precision

Run **python3 -B LocalExchange/brightlimit.py** in the [pinned environment](README.md#replay), seed 89019. Direct sample averages, sum convolution and the nonlinear expansion passed the $10^{-9}$ comparison. A discrete Fourier scan brackets the best error using the [89R grid allowance](intensityfit.md), with a separate derivative root near the best grid point. Reported stationary fits are numerical candidates. Centered differences at $10^{-4}$ met the $10^{-6}$ tolerance. Five additional sizes passed the exact integer matrix identity built directly from ordered pairs grouped by their sum. All these checks use the full band. Ignoring either fitted rotation gives false positive lower bounds on the deficit of an ideal affine phase.

One reversed central tone among 4,097 gave $e=0.002194585$ with a maximum individual chord of 2 at the fitted stationarity point. This tests the difference between mean and worst-case accuracy. Numerical grids describe one waveform at a time. They supply no experimental sample size.

For the **same 16-tone proposed measurement** as 89R, take the one-sided 0.005 upper confidence limit on $e$, obtained as one minus the observed mean plus $b_n=0.00012+0.002\sqrt{2\log(200)/n}$. Retain the fixed waveform, independent noise and separate bandwidth, reference and bias calibrations in that design. A limit at most 0.0022 suffices to exclude $F\ge0.04$ by the original target. For a reading of 1, solving the precision inequalities gives 10 independent periods for that target versus 160 for the earlier general bound. These are conditional precision counts at a specified observed mean. Statistical power and sequential stopping would require separate calculations. The registered 1,600 periods remain unchanged. The exploratory refinement also permits multiplying a limit up to 0.0032 by 0.68, without spending a second confidence budget on the same limit. A mean above the physically calibrated range warrants investigating the apparatus.

The geometry clarifies how much waveform information survives a single scalar reading. Absolute phase, delay, the physical light path and the amount delivered in one detection remain undetermined. A normal-ordered two-photon response can vanish identically on a one-photon state. The next test must specify which source, copies and measurements supply the phase information.
