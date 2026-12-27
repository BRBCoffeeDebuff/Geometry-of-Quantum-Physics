# 14 · Why the sweep leaves a wider split than the simple floor

The center can couple to the **sum** of the two port waves. At a tie it cannot see their **difference**. Near the end the center is far out of tune. For one port to influence the other through it takes two links. Each link fades as the square of the time remaining, so the effective coupling fades as the fourth power. Eventually there is too little time left to resolve a small pitch difference. This explains why a good average can coexist with appreciable sharing.

**Result under the prescribed controls.** For each fixed $0<p<1$ the actual probability of the 75% cap is asymptotic to a positive constant times $T^{-4/5}$. The same leading term applies if we also insist on both ports receiving at least 20%. A linear end taper changes the exponent to $2/3$. These are asymptotic statements. [The explicit floors](deposits.md) still apply at finite time. The exponent is consistent with known power-law two-state pulse physics [Yatsenko, Guérin & Jauslin, (51)](https://arxiv.org/pdf/quant-ph/0312080). The work here is the reduction from this particular star, control of inputs outside the narrow region, and conversion to an observable ensemble probability. No priority claim.

## Predictions checked independently

The width between two numerically located $M=.75$ crossings is compared to the leading prediction from the limiting two-mode problem. No parameter was fitted to the full star. For this numerical proxy only, use the two roots bracketing zero. Additional disconnected intervals would change the total mass, and the theorem below allows them.

T | quadratic link, observed width | predicted | linear link, observed width | predicted
---:|---:|---:|---:|---:
512 | .0286224 | .0291483 | .0292959 | .0286895
2048 | .0095230 | .0096154 | .0114578 | .0113854
8192 | .0031556 | .0031719 | .0045283 | .0045183
32768 | .0010434 | .0010463 | .0017949 | .0017931
131072 | .00034465 | .00034516 | .00071191 | .00071159

At 70/30, multiplying the first width by $T$ gives 14.65 rising to 45.17. A constant divided by $T$ is a poor account of these data. The held-back 17/83 quadratic case at 8192 gives .00212025 against .00213121. Halving the time step at each root moves the maximum by less than $5\times10^{-12}$. This checks integration locally, without certifying all roots. The reduced solver uses a real Bloch equation. Its positive scaled crossing moves from 1.37074 at cutoff 3 to 1.37150 at 6 for the quadratic taper, and from .83336 at 6 to .83335 at 16 for the linear one. Neither value is an exact constant. [Code](edge.py) · [Full star](width.csv) · [Doublet](doublet.csv)

## Proof and domain

Use either bright link $b=.40\sin^r(\pi s)$, $r=1,2$, so each physical link is $b/\sqrt2$. Write $u=1-s$, $n=2r$, $A=.16\pi^n/.7$, $d=(d_1+d_2)/2$, $\delta=d_1-d_2=F(X)$, $D=|\delta|$. Do not confuse $\delta$ here with rotor offsets, which have been gauged away. In the center, bright and dark basis, subtract $dI$ to get

$$H=\begin{pmatrix}a-d&b&0\\b&0&\delta/2\\0&\delta/2&0\end{pmatrix},\qquad a=-.2+1.4s^2(3-2s).$$

Set $\sigma=A^{1/(n+1)}T^{-n/(n+1)}$, $k=\delta/\sigma$, $y=(AT)^{1/(n+1)}u$. For the following two-state equation propagate **downwards** from large $y$ to zero, starting bright up to phase. Denote its limiting endpoint ray by $(B_k,D_k)$.

$$i\,\frac{d}{dy}\binom B D =
\begin{pmatrix} y^n&-k/2\\-k/2&0\end{pmatrix}\binom B D,\qquad
m(k)=\frac12+|\mathrm{Re}(\bar B_k D_k)|.$$

Then, for uniform $X$,

$$\Pr(M\le .75)\sim 4p(1-p)\,\sigma\int_{\mathbb R}{\bf1}_{m(k)\le.75}\,dk.$$

The integral is finite and positive. This formulation makes no assumption about how often the limiting curve crosses .75. Below all estimates are for fixed gains, and constants can depend on the pulse. The proof uses ordinary finite-dimensional spectral projections.

### 1. Isolate the low pair near the endpoint

For small $u,D$ the center eigenvalue is separated from the other two by a constant since $a-d=.7$ at $u=D=0$. Use the real orthonormal frame obtained by projecting the two leaf axes onto the low subspace and multiplying by the inverse square root of their Gram matrix. Complete by the high eigenvector oriented toward the center. The projection is smooth by a contour integral of the resolvent around the low pair. Treat $b$ as an independent small parameter. Changing its sign reflects only the center, so the low matrix $K$ in this frame is even in $b$. At $b=0$ it is exactly $\delta\sigma_x/2$; at $\delta=0$ its bright entry is $[(a-d)-\sqrt{(a-d)^2+4b^2}]/2$ and the dark entry vanishes. Here $\sigma_x$ exchanges bright and dark. Taylor expansion gives

$$K=\delta\sigma_x/2 - A u^n P_B+O(u^{n+2}+D u^n).$$

The remainder may be differentiated up to twice in $u$, losing one power per derivative, by smooth factorization ($d-.5=O(D)$, $a-1.2=O(u^2)$). The low gap is comparable to $\rho=D+u^n$ since the leading gap is $\sqrt{D^2+A^2u^{2n}}$. The frame and its first two derivatives are bounded. Outside this neighborhood the lowest gap stays uniformly positive by simplicity and compactness, including at the initial endpoint. Excited degeneracies there do not matter.

### 2. A uniform estimate outside the narrow region

Choose a real normalized ground vector $g$ along each gapped interval and its reduced resolvent $R$ (inverse of $H-\lambda$ on the complement). Primes denote $s$ derivatives. In the low frame $K'=O(u^{n-1})$, $K''=O(u^{n-2})$. The low eigenprojection is $(I-\widehat v\cdot\sigma)/2$ for the traceless part $v\cdot\sigma$ of $K$, with $|v|\asymp\rho$. Differentiating this expression and using $u^n\le\rho$ gives

$$\|g'\|\le C(1+u^{n-1}/\rho),\quad
\|g''\|\le C(1+u^{n-2}/\rho),\quad
\|R'\|\le C(1/\rho+u^{n-1}/\rho^2).$$

Indeed $g'=P'g$ in the real gauge; for $R'$ differentiate the excited low projector divided by its gap and the separated high term. The first-order trial vector $g+iRg'/T$ with the ground dynamical phase has residual of norm $\|(Rg')'\|/T^2$ in $i\partial_s/T-H$. Unitarity bounds endpoint tracking error by the sum of the two boundary norms of $Rg'$ and the integral of $\|(Rg')'\|$, all divided by $T$. The integral is bounded by a constant times

$$1+\int\left(1/\rho+u^{n-2}/\rho^2\right)\,du$$

on the endpoint neighborhood (products $u^{2n-2}/\rho^3$ are absorbed). For $D>0$, substitute $u=D^{1/n}v$ to bound this and the boundary terms by $C(1+D^{-(n+1)/n})$. If stopping instead at $u_*>0$, use $\rho\ge u^n$ to get $C(1+u_*^{-(n+1)})$ even at $D=0$.

Thus for large enough fixed $|k|$ and large $T$, final tracking error is at most $C/T+C'|k|^{-(n+1)/n}$, enough to force $M>.75$. Every possible capped event lies in a common bounded scaled interval. This step is needed for a statement about the whole ensemble.

### 3. Pass to the scaled dynamics

Stop first at $y=L$ large and fixed. The last estimate bounds tracking error there by $O(T^{-1}+L^{-(n+1)})$. For bounded $k$ the instantaneous low state approaches bright up to $O(|k|/L^n)+o_T(1)$ by the two-by-two matrix above. On $0\le y\le L$ the low generator is $-K/\sigma$ because time runs toward decreasing $y$. It converges uniformly to the displayed doublet. The extra term from differentiating the frame has integrated norm $O(L(AT)^{-1/(n+1)})$. Drop it by Duhamel, retaining the separated high block's exact unitary, so its rapid phase costs no error. The frame at zero is the original one. First letting $T$ tend to infinity and then $L$ to infinity gives vanishing central remainder and the stated limiting leaf probabilities, uniformly on compact $k$ sets.

For completeness the limiting problem is well defined. Remove the bright diagonal phase by writing $B=e^{-iy^{n+1}/(n+1)}b$. The new first-order equation is $v'=kW(y)v$ with off-diagonal factors proportional to $e^{\pm i y^{n+1}/(n+1)}$. Integration by parts gives $Q=-\int_y^\infty W(t)\,dt=O(y^{-n})$. For $y$ sufficiently large put $v=(I+kQ)z$. Then $z'=(I+kQ)^{-1}k^2WQz$ has integrable coefficients since $n>1$. Prescribing $z(\infty)=(1,0)$ gives a unique limit by the convergent integral series, locally uniformly even for complex $k$ on bounded disks (take the tail cutoff large enough for each disk). Evolution over a compact interval preserves analyticity. This proves convergence from bright at $L$ modulo phase and real analyticity of $\mathrm{Re}(\bar B_k D_k)$ for real $k$. Starting at the local eigenstate instead changes the limit by zero.

### 4. Count the trials

At $k=0$, $m=.5$, so neither analytic level equation $\mathrm{Re}(\bar B_k D_k)=\pm.25$ is identically satisfied. Their zeros have measure zero. The outer estimate also ensures $m>.75$ for sufficiently large $|k|$ by taking a strict margin. On the bounded interval use dominated convergence with $dx=\sigma (F^{-1})'(\sigma k)\,dk$ and $(F^{-1})'(0)=4p(1-p)$. Continuity at zero gives positive integral. Inside the cap the limiting smaller port is at least .25 because the center tends to zero. Imposing the .20 lower cutoff therefore leaves the same leading term. This does not assert absence of central retention at short durations or exact single-port deposits at any finite time.

**Failure test.** With identical programmed detunings and the measured taper, systematic nonconvergence of the rescaled profile beyond control and integration error would require revisiting the reduction or the apparatus. A different end taper is a different dynamical premise. The derivation predicts ordinary wave resolution and provides no fixed quantum of action.
