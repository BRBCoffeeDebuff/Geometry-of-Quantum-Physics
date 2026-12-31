# Perfect correction and almost perfect correction have different costs

[Reader](finitering.md) · [Literature](finitering-protocol.md) · [Checks](finitering-check.md)

## Model

Fix total excitation $N=2j>0$ on two equal-frequency bosonic modes, store $B$ and receiver $A$. The Schwinger operators $J_+=B^\dagger A$, $J_-=J_+^\dagger$, $J_z=(B^\dagger B-A^\dagger A)/2$, $J_x=(J_++J_-)/2$, $J_y=(J_+-J_-)/(2i)$ have spin $j$ and dimension $D=N+1$. They commute with the free energy $\hbar\Omega N$ (vacuum offset omitted). Angles are dimensionless. Let

$$
U=e^{-i\theta J_y},\quad V=e^{i\phi J_x},\qquad \theta=a/\sqrt j,\quad\phi=b/\sqrt j .
$$

The source controls $I,U,V$ in a uniform three-path superposition. No access to either optical mode remains after mixing. The partner, prepared jointly with the modes and independently of the path, follows the [48F](turnmemory-proof.md) message rules. The controlled mixer, memory manipulation and initial preparation are supplied. Controlling a passive operation coherently is itself a physical requirement. Only the exchange between $A,B$ is closed energetically.

Condition on classical outcomes of the common instrument, which commutes with the optical marks. For each pure component $\psi$ of the blank and message, return is $F=\|(I+U\otimes R+V\otimes S)\psi\|^2/9$ for arbitrary unitaries $R,S$ on at most $d$ levels. Conversely each such vector can be prepared directly here. There is no auxiliary vacuum splitter or teleportation requirement. This is a different physical implementation of three marks.

## 1 · Exact cost

Perfect return forces both product unitaries to fix $\psi$ because the sum of the three squared pair distances is $9(1-F)$. The optical reduction $\rho$ then commutes with $U,V$. If neither $m\theta$ nor $m\phi$ is in $2\pi\mathbb Z$ for integers $1\le m\le N$, the two spectra separately have no repetitions. Hence $\rho$ commutes with $J_y,J_x$ by interpolation and therefore also $J_z$. Its diagonal elements in the $J_z$ basis must all agree since $J_+$ connects neighbors. Thus $\rho=I/D$, requiring $d\ge D$ by Schmidt rank. The nonresonance test holds at $a=b=\sqrt\pi$ because equality would make $\pi$ rational. The maximally entangled state on $D$ levels attains one with $R=\bar U,S=\bar V$ in the paired basis. Every exactly successful component leaves the optical density unchanged. In particular the mean gain vanishes and the marginal number distribution is uniform before and after.

More generally the least exact dimension is the smallest dimension of a common nonzero invariant subspace. Necessity follows by taking the support of $\rho$ and sufficiency by using a maximally entangled pair on that subspace. If one gate is idle an eigenvector of the other suffices. Two rotations by $\pi$ commute for integer spin and anticommute for half-odd-integer spin. In the latter case a vector of definite $U$ eigenvalue together with its $V$ image spans an invariant pair since $V^2=-I$. Dropping the nonresonance assumption really matters.

## 2 · A finite error witness

Let $\lambda$ be the minimum of $\sum_{W=U,V}\|WXW^\dagger-X\|_2^2$ on traceless matrices with Hilbert–Schmidt norm one. Then

$$
1-F\ \ge\ \frac{\lambda}{18}\left[1-\frac dD\right]_+ .
$$

In a Schmidt basis with weights $p_i$, the modulus squared of $\langle W\otimes R\rangle$ is bounded by $\sum_{ik}\sqrt{p_i p_k}|W_{ik}|^2=\operatorname{Tr}\sqrt\rho\, W\sqrt\rho W^\dagger$. Indeed Cauchy–Schwarz gives this factor times its analogue for $R$, and the latter is at most one by $2\sqrt{p_i p_k}\le p_i+p_k$. Consequently the squared movement of $\sqrt\rho$ under conjugation is at most twice the squared movement of the joint vector. Its traceless part has squared norm $1-(\operatorname{Tr}\sqrt\rho)^2/D\ge1-d/D$. Add the two movements and use the three-vector identity. The bound survives mixtures and arbitrary classical information.

**Rational check for $N=3$.** Under conjugation the matrix space is spin $j$ times its dual, with integer spins $\ell=0,\ldots,2j$ once each. This follows also by counting $J_z$ difference weights $D-|m|$ and subtracting successive multiplicities. Drop the scalar block. At equal angles the gap operator in each remaining block is

$$
4I-2\cos(\theta J_x^{(\ell)})-2\cos(\theta J_y^{(\ell)}) .
$$

In [certified_gap](finitering.py) interpolate $\cos(\theta\sqrt x)$ at $x=k^2$ for $0\le k\le\ell$ using Chebyshev polynomials of $c=\cos\theta$. A common diagonal change of basis removes ladder square roots, leaving rational matrices for rational $c$. At $c=.12328$ exact elimination gives strictly positive leading pivots after subtracting $1.751I$ on each block. The change of basis preserves leading minors of the Hermitian original. The alternating cosine series using $3.14159<\pi<3.14160$ gives $|\cos\sqrt{2\pi/3}-.12328|<10^{-5}$. Since $|T'_k|\le k^2$ on the unit interval and the original spectral projectors are orthogonal, the eigenvalue change is at most $4\ell^2\,10^{-5}<.001$. Thus $\lambda>1.75$, sufficient for the [test](finitering-test.csv).

## 3 · A classical message suffices in a growing, balanced family

Put $m=J_z$ in the number basis, $s=j^{2/3}/2^{2/3}$, and take normalized real amplitudes $f_m\propto\exp[-m^2/(4s^2)]$ on that grid. This is a form of the known [planar squeezed family](finitering-protocol.md). For clarity the needed order bound follows directly. The squared-amplitude moments of order $k$ are $O(s^k)$ for fixed even $k$ by comparison with Gaussian integrals. The norm of the first difference is $O(1/s)$ by Cauchy–Schwarz on unit intervals of the interpolated Gaussian and integration of its squared derivative. End terms are exponentially small. Each step coefficient $\sqrt{(j\mp m)(j\pm m+1)}$ differs from $j$ by $O(1+m^2/j)$ by rationalizing. Consequently

$$
\|(J_\pm-j)f\|=O(j/s+1+s^2/j)=O(j^{1/3}).
$$

Hence $\operatorname{Var}J_x+\operatorname{Var}J_y=O(j^{2/3})$. Choose phase corrections cancelling the mean generator on each path. The spectral inequality $|e^{iu}-1|\le |u|$ and the pair-distance identity give

$$
1-F\le\frac{a^2\operatorname{Var}J_y+b^2\operatorname{Var}J_x}{3j}=O(j^{-1/3}).
$$

The bound uses a specific state and fixed angles $a,b$ in the rescaled convention. It is not claimed optimal. Compactness ensures that at each fixed finite size with nonresonance this classical protocol still falls short. An increasingly accurate limit does not imply an exact finite realization.

## 4 · Energy audit

In units of $\hbar\Omega$, $n_A=j-J_z$. Its mean gain on $U$ is $(1-\cos\theta)\langle J_z\rangle+\sin\theta\langle J_x\rangle$, and on $V$ replace $\theta,J_x$ by $\phi,J_y$. The store loses the same amount. With the planar state $\langle J_y\rangle=\langle J_z\rangle=0$, $\langle J_x\rangle=j+O(j^{1/3})$. The first gain grows like $a\sqrt j$, the second vanishes. The initial spread is asymptotic to $s$, larger in order. A large mean shift can coexist with high overlap because the number distribution is broader still. These are differences of means. A projective number reading before the operation would change this preparation.

With all $N$ in the store instead, a definite $U$ path gives a binomial transfer with parameters $N,\sin^2(\theta/2)$ by expanding a rotated power of $B^\dagger$. Its mean tends to $a^2/2$ and the limiting law is Poisson. At $a^2=\pi$ neither a fixed count nor a full transfer follows. A classical pair of complex amplitudes reproduces the mean rotation under the matching initial intensities and relative phase, but needs a separate detector model for counts. Equal frequency, the ladder and the action scale have been assumed throughout.
