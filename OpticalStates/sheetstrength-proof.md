# Local fluctuations on a time cycle and a continuum circle

[Reader](sheetstrength.md) · [Checks](sheetstrength-check.md) · [Literature and protocol](sheetstrength-protocol.md)

## Assumptions and normalization

Take the auxiliary depth $y$ and periodic time coordinate $x$. Assume stationarity in $x$ and the [56P hypotheses](localblank-proof.md) for every finite set of nonconstant real Fourier coefficients of the scalar primitive $F(x,y)$. Constant modes are removed. Frequency $k>0$ means the positive square root of the eigenvalue of the time Laplacian, with the minus sign making it positive. Orthonormal real modes use ordinary time measure $dx$, or counting measure on a unit lattice.

By 56P, distinct frequencies are independent Gaussians with depth decay $e^{-kh}$. Translation symmetry makes the sine and cosine covariance in each pair a scalar matrix. The unpaired Nyquist mode on an even cycle is real. Write $V_k$ for each coordinate's stationary variance and $q_k=2k V_k$. For test functions $f,g$ of mean zero put

$$
 Q(f,g)=\lim_{h\downarrow0} h^{-1}E[(F_{y+h}-F_y)(f)(F_{y+h}-F_y)(g)] .
$$

The multiplier of $Q$ is $q_k$, by $2V_k(1-e^{-kh})/h\to2k V_k$. In the continuum assume at most polynomial growth so this limit holds on smooth tests by domination. It describes incoming fluctuations in depth. Ordinary simultaneous covariance $V_k$ is a different operator.

## Finite cycle

Let the number of bins be $m\ge4$ and $B$ the forward difference matrix, with row $e_i-e_{i+1}$ in cyclic notation. Put $K=(B^\top B)^{1/2}$. Require $BQB^\top$ to have zero entries between disjoint edges. This symmetric circulant matrix has only diagonal and nearest-neighbor entries and annihilates constants. It therefore equals $q BB^\top$ for some $q\ge0$. Invert $B$ on the mean-zero space to get

$$
 Q=q(I-\mathbf1\mathbf1^\top/m),\qquad
 V=(q/2) K^+,\qquad BVB^\top=(q/2)K.
$$

The superscript plus is the inverse on the mean-zero subspace and zero on the constant. The raw off-diagonal entries of $Q$ are $-q/m$. Requiring those to vanish instead would force the zero field. The layer test uses differences so it is unaffected by the arbitrary additive constant.

## Continuum and the missing regularity

Take circumference $2\pi$ in time units so $k=|n|$. Require $Q(f,g)=0$ for disjoint smooth mean-zero tests. Then $Q(\phi',\psi')$ vanishes for disjoint smooth tests with no mean condition on $\phi,\psi$. Its translation-invariant kernel is a distribution supported at zero separation. Indeed use a sequence of smooth unit masses near zero against any test supported away from zero. By the [point-support theorem](sheetstrength-protocol.md), the kernel is a finite sum of delta derivatives. Evenness and reality give a real polynomial in $n^2$ as Fourier multiplier. It vanishes at $n=0$, so dividing by $n^2$ gives

$$
 q_{|n|}=P(n^2),\qquad n\ne0,
$$

where $P$ is a polynomial nonnegative on the positive square indices. Conversely all such choices work, since the mean-zero tests remove the constant mode and finite derivatives act locally.

Suppose just the square wave $f(x)=\mathrm{sgn}(\sin x)$ pairs with $F_y$ with finite variance in the mean-square limit of Fourier truncations. Its coefficients on $\sin(nx)/\sqrt\pi$ are $4/(\sqrt\pi n)$ at odd positive $n$ and zero otherwise. Thus

$$
 \operatorname{Var}F_y(f)=\frac8\pi\sum_{n\ge1,\ n\ {\rm odd}}\frac{P(n^2)}{n^3}.
$$

A nonconstant allowed polynomial has positive leading coefficient and makes the series diverge. Hence $P=q$ constant. Finiteness here is imposed on the primitive, **before** differentiation. It would be wrong for the corresponding sharp gate on the current.

Removing that premise admits $P(n^2)=1+\ell^2 n^2$ with time scale $\ell$. The sharp variance grows by $4\ell^2\log(2)/\pi$ per octave asymptotically. An integrated square wave, continuous with corners, adds $1/n^2$ to the variance weight and stays finite. On a fixed lattice the discrete derivative perturbation couples disjoint but immediately adjacent edge pairs. It only escapes the continuum test as its range goes to zero. The extra continuum regularity does real work.

## Return to the edge

With a common $q$ the derivative field $Y=\partial_x F$ on one section satisfies

$$
 E[Y(f)Y(g)]=\frac q2\langle f,|\partial_x|g\rangle.
$$

This is exactly the periodic [minimum action polarization](clock-proof.md) times $\gamma=q/2$. For a physical period $T$ insert frequencies $2\pi|n|/T$ and use orthonormality with respect to physical time. Under power normalization $q$ has action units. A common volume-independent scale when varying $T$ is an additional consistency requirement. The stationary restriction of a classical Gaussian sheet already gives this covariance.

In [56O's strip weight](phasebridge-proof.md) the denominator of the squared-gradient integral is $a_{\rm sheet}=2q$. In [42M's traveling-wave convention](reflection-proof.md) the **additional** identification of a real-time field, Weyl source, power and Hamiltonian fixes its energy divisor $a_{\rm wave}=4\gamma=2q$. These numerical factors agree under that normalization. A unit-mass auxiliary oscillator with a factor $1/2$ in its kinetic term would call $a_{\rm sheet}/2$ its own action coefficient. Treating those auxiliary canonical coordinates as the physical traveling wave without matching units would introduce a factor-of-two error.

The overall transformation $F\mapsto cF$ multiplies $q$ by $c^2$ while preserving all the structural assumptions. There is no numerical quantum, count readout or selection of physical analytic continuation in this derivation.
