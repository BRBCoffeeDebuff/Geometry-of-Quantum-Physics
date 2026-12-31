# Gaussianity from weak midpoint tests on a finite family of frequencies

[Reader](localblank.md) · [Checks](localblank-check.md) · [Literature and protocol](localblank-protocol.md)

## Assumptions

Let $X(t)$ be a strictly stationary ergodic $\mathbb R^d$-valued process on the whole line, with continuous paths and finite second moments. Here $t$ is **auxiliary depth**, and $k_i>0$ are the angular frequencies along the other coordinate. Let $\mathcal F_s$ be the joint natural past through $s$. Define

$$
 R_i(t,h)=X_i(t)-\frac{X_i(t-h)+X_i(t+h)}{2\cosh(k_i h)}.
$$

For a common sequence $h\downarrow0$, assume for every $i,j$ that

$$
 \|E[R_i(t,h)\mid\mathcal F_{t-h}]\|_1=o(h^2),\qquad
 \|E[R_i(t,h)X_j(t+h)\mid\mathcal F_{t-h}]\|_1=o(h^2).
$$

Stationarity makes the bounds uniform in $t$. Exact harmonic midpoint means given the full exterior imply both by conditioning and truncation. These tests use only constant and linear factors at the right end. The past can include **all** coordinates. No inference here from finitely many empirical zero correlations.

**Conclusion.** Write $V_{ij}=E X_i(0)X_j(0)$ and $K=\mathrm{diag}(k_i)$. The process is centered Gaussian, $VK=KV$ and, for $t\ge0$,

$$
 E[X(t)X(0)^\top]=e^{-Kt}V.
$$

Every positive semidefinite $V$ with that commutation property works. Degenerate Gaussian laws are included.

## 1. The past fixes a first moment

Fix any bounded real $H$ measurable in $\mathcal F_0$. For $t>0$, set $f_i(t)=E[H X_i(t)]$. These functions and the product expectations below are bounded and continuous through $t=0$. Indeed path continuity and identical square-integrable marginals give mean-square continuity by uniform integrability. For $t>h$ the first test gives

$$
 f_i(t+h)-2\cosh(k_i h) f_i(t)+f_i(t-h)=o(h^2).
$$

Divide by $h^2$, integrate against a smooth test compactly supported in $(0,\infty)$, and move the shifts onto that test. Taylor expansion of the test gives $f_i''=k_i^2 f_i$ in distributions. The solutions are classical exponentials (factor the constant coefficient operator into two first derivatives). Boundedness at infinity leaves just $f_i(t)=e^{-k_i t}f_i(0)$. Since $H$ was arbitrary, shifting the origin yields

$$
 E[X_i(t+s)\mid\mathcal F_s]=e^{-k_i t}X_i(s).
$$

Stationarity gives zero mean.

## 2. A mixed test fixes the conditional covariance

Set $a=k_i$, $b=k_j$ and $q(t)=E[H X_i(t)X_j(t)]$. The previous result evaluates the future $X_j(t+h)$ against any earlier factor. For $t>h$, the second test gives

$$
 q(t+h)-2\cosh(ah)e^{-bh}q(t)+e^{-2bh}q(t-h)=o(h^2).
$$

Multiplication by $e^{b(t+h)}$ on compact intervals reduces this to the same difference equation for $e^{bt}q(t)$. Hence $q''+2bq'+(b^2-a^2)q=0$. Exchange $i,j$. The same function must solve both equations.

* If $a\ne b$, subtraction gives $q'=-(a+b)q$. Thus $q(t)=q(0)e^{-(a+b)t}$, and taking $H=1$ forces $V_{ij}=0$.
* If $a=b$, $q(t)$ is a constant plus a multiple of $e^{-2at}$. By ergodicity its Cesàro limit is $E[H]V_{ij}$. This uses the mean ergodic theorem for bounded truncations of $X_i X_j$, then an $L^1$ approximation uniform in the averaging length.

In both cases the conditional product after duration $t$ is

$$
 E[X_i(s+t)X_j(s+t)\mid\mathcal F_s]
 =e^{-(a+b)t} X_i(s)X_j(s)+(1-e^{-(a+b)t})V_{ij}.
$$

A stationary nonergodic mixture need not have the indicated constant part.

## 3. Continuity eliminates jumps

For $t\ge0$, $M_i(t)=e^{k_i t}X_i(t)$ is a continuous square-integrable martingale on each compact interval. By the conditional product formula, $M_i M_j-(e^{(a+b)t}-1)V_{ij}$ is a martingale. The deterministic term is therefore the quadratic covariation starting at zero. The filtration may be completed and made right-continuous by the martingale limit property. For any vector $u$, the complex exponential of $i u^\top(M_t-M_s)$ compensated by half its deterministic bracket increment is a martingale on each bounded interval by Itô's formula and bounded modulus. Thus the conditional characteristic function is Gaussian with covariance given by the bracket increment and is independent of the past.

Returning to $X$, each transition is a deterministic contraction plus a centered independent Gaussian of covariance $V-e^{-Kt}V e^{-Kt}$. Letting $t$ grow and using stationarity gives a Gaussian initial distribution, hence jointly Gaussian finite-dimensional laws. Different frequency blocks are independent. Conversely these laws are obtained with drift $-KX$ and white driving covariance $2KV$. The harmonic residual is orthogonal to the whole past through the left end and to the right endpoint, as checked by the exponential covariance within each equal-rate block. Joint Gaussianity gives both tests exactly.

## Limits and comparisons

A single action parameter in [56O's convention](phasebridge-proof.md) requires $4 k_i V_{ii}=a_0$ for all coordinates and zero off-diagonal entries. The hypotheses only force cross-frequency zeros. Neither that common calibration nor the value of $a_0$ follows. This is a finite-mode theorem. Passing to a field requires specifying the test space and zero mode.

The scalar full-exterior implication is related to [Williams's characterization](localblank-protocol.md). The argument here works with only two right-end probes, little-oh residuals along any vanishing sequence and a joint filtration including unequal rates. No general originality claim is made.
