# A brightness threshold for identifying pure optical states among all states

[Reader's version](dimsphere.md) · [Prior theorems](dimsphere-protocol.md) · [Tests](dimsphere-check.md)

## Statement

Use $d\ge2$ bosonic modes and every coherent reference $z$ with $\|z\|^2=t>0$, including its common phase. The reported probability is $\langle z|\rho|z\rangle$. No excitation cutoff or mean-energy bound is imposed. Let the target be a unit pure state whose **first nonzero** sector has total excitation $s$.

1. For **$0<t<d+s$**, agreement throughout that sphere with any positive operator of trace at most one forces equality to the target projector. There is no exceptional target in this class.
2. For **each $t\ge d+s$** there is a target starting at $s$ and a distinct normalized rank-$d$ mixture with identical probabilities on the sphere. In particular, if no lower sector restriction is made, the exact universal interval is $(0,d)$. The blank itself has a competitor at every $t\ge d$.
3. Two arbitrary mixtures need not be distinguishable at any single prescribed strength. This remains true below the threshold.

The main ingredients are established sphere geometry and probability normalization. Unlike [46E](jointscan-proof.md), this result assumes positivity for every proposed competitor. [46F](oneshell-proof.md) treated two pure states.

## 1. What a sphere weighs

Write $z=\sqrt t\,u$ for a complex unit vector $u$. With the common Gaussian removed, the target has amplitude $f(z)$ and the competitor has vector amplitude $G(z)=(g_j(z))$. Indeed a spectral decomposition of the positive operator gives one holomorphic amplitude for each eigenvector multiplied by the square root of its eigenvalue. Countably many suffice. By Cauchy–Schwarz the vector is entire and bounded on bounded sets, since the sum of squared coefficient norms is the trace and the coherent series has squared norm $e^{\|z\|^2}$. We assume
$$
 |f(\sqrt t\,u)|^2=\|G(\sqrt t\,u)\|^2.
$$
Use normalized surface measure. For a coefficient of $z^\alpha/\sqrt{\alpha!}$ with $|\alpha|=n$, the squared norm of the basis function on the sphere is
$$
 w_n=\frac{t^n(d-1)!}{(d+n-1)!},\qquad \frac{w_{n+1}}{w_n}=\frac{t}{d+n}.
$$
Distinct monomials are orthogonal by phase rotations. The norm follows by integrating against the unit complex Gaussian, whose squared radius has moment $(d+n-1)!/(d-1)!$. Denote by $a_n,b_n$ the surface squared norms of the degree-$n$ pieces of $f,G$, respectively. Their total surface weights agree. The target trace is $\sum a_n/w_n=1$ and the competitor trace is $\sum b_n/w_n\le1$.

## 2. A quotient that can shift weight only upward

On the **unit** sphere away from the target zeros put
$$
 h(u)=G(\sqrt t\,u)/f(\sqrt t\,u).
$$
It has norm one and its components satisfy the tangential Cauchy–Riemann equations, abbreviated CR, on that open set. We show that $h$ in surface $L^2$ contains only holomorphic homogeneous components of degree $0,1,\ldots$. This step rules out hiding a downward shift at the zeros.

**The exceptional set is small enough.** Write $D=2d-1$ for the real sphere dimension. At each zero of $f(\sqrt t\,u)$ some holomorphic derivative of order one less than the order of the zero vanishes with nonzero gradient. Consequently the zero set on the sphere is covered by the intersections with the regular parts of countably many complex hypersurfaces (take every such derivative, including order zero). Each regular part has real dimension $D-1$. On each local connected chart the real analytic function $\|u\|^2-1$ cannot vanish identically, because on a nonconstant holomorphic chart the squared norm has strictly positive complex Hessian in immersed directions. Here $d-1\ge1$ is essential. Its zero set therefore has zero $(D-1)$-dimensional measure in the chart. Countably many charts suffice. Thus the original exceptional set has zero Hausdorff measure in dimension $D-1$.

**Passing across zeros.** Cover this compact set by finitely many small balls of radii $r_i$ with $\sum r_i^{D-1}$ arbitrarily small. Cut off in these balls by a smooth product that is zero on them and one outside their doubles. The integral of the absolute gradient is at most $C\sum r_i^{D-1}$ by the product rule. In weak integration by parts against a smooth test function, the derivative of the cutoff costs at most that bound times a fixed constant, since each component of $h$ is bounded by one. The volume omitted also vanishes. Thus $h$ is CR distributionally across the whole sphere, without extending it continuously at the zeros.

**Spectrum.** [Ahn et al., Thms 1.1–1.2](https://arxiv.org/pdf/1812.02114#page=2) give the complete orthogonal harmonic decomposition into bidegrees $(p,q)$ with tangential Laplacian eigenvalues $2q(p+d-1)$. Pairing the weak CR equation with derivatives of each smooth harmonic kills every $q>0$ component. Only holomorphic polynomials remain, degree by degree. Apply the argument componentwise and sum squares. In particular under $u\mapsto e^{i\theta}u$ the multiplier $h$ has no negative frequencies and its degree-zero part $h_0$ is a **constant vector**.

Let $P_k$ project onto frequencies at most $k$ of that common rotation. With the arguments $\sqrt t\,u$ understood, $G=hf$ gives
$$
 \sum_{n\le k} b_n=\|P_k(hP_k f)\|_2^2
 \le\|hP_k f\|_2^2=\|P_k f\|_2^2=\sum_{n\le k}a_n .
$$
Indeed multiplication cannot lower frequency here. The series of $f$ converges uniformly on the sphere, so polynomial truncations suffice to justify the product. In particular $b_n=0$ for $n<s$ and $G_s=h_0 f_s$.

## 3. Normalization makes the threshold sharp

For $t<d+s$ the cost $c_n=1/w_n$ increases strictly for $n\ge s$. For either nonnegative sequence $x=a,b$, expand
$$
 \sum_{n\ge s}c_n x_n=c_s\sum_{n\ge s}x_n+
 \sum_{k\ge s}(c_{k+1}-c_k)\sum_{n>k}x_n .
$$
Tonelli applies even without an energy bound. All the competitor tails are at least the target tails, so the competitor trace is at least one. The trace bound forces equality throughout. In particular $b_s=a_s>0$, so $\|h_0\|=1$. Since the total surface norm of $h$ is one, every other component vanishes. Each $g_j$ is a constant multiple of $f$ on the sphere and hence everywhere by homogeneous expansion. The competitor is exactly the target projector.

For the opposite direction let $t\ge d+s$. Choose an integer $k>t-d-s$, and $k\ge1$. Take the normalized pure amplitude with weight $1-\lambda$ at $s$ excitations of path one and weight $\lambda=(t-d-s)/k$ at $s+k$ excitations, with any relative phase. Set
$$
 g_j(z)=z_j f(z)/\sqrt t,\quad 1\le j\le d.
$$
Their squared moduli sum to $|f|^2$ on the sphere. In the normalized monomial basis multiplication by $z_j$ raises the index with factor $\sqrt{n_j+1}$. The total squared norm becomes $(d+s+\lambda k)/t=1$. The $d$ functions are independent since a nonzero entire factor cannot kill a nonzero linear polynomial. This gives a rank-$d$ competitor, including at equality. Below the threshold this same trick applied to the degree-$s$ target costs trace $(d+s)/t>1$.

For **the blank** use the uniformly mixed one-excitation state with surface weight $w_1=t/d$. At $t=d$ this equals $w_0=1$. For $t>d$ mix it with the uniform state on an excitation sector $n$ large enough that $w_n<1$. Their constant surface weights bracket one. This works on every direction because uniform sector states are invariant under passive mixing. The resulting state is orthogonal to the blank.

For **two mixtures** take the example from [46F](oneshell-proof.md) in the first two modes when $d=2$. For general $d$ use the difference
$$
 (|z_1|^2-|z_2|^2)(\|z\|^2-t)
$$
before restoring the Gaussian. This is a finite diagonal Hermitian form in the normalized monomials, of trace zero by interchange of modes 1 and 2. Its positive and negative parts have equal nonzero trace. Divide by that trace to obtain two states agreeing on the sphere. If positivity itself is dropped, adding this signed form to the blank leaves its trace and surface readings unchanged. For $d=1$ even pure uniqueness can fail below strength one, as [46F](oneshell-proof.md) shows. Losing the common phase again hides coherences.

## 4. What small errors do and do not imply

At a fixed covered target, sequences of normalized competitors whose scans converge pointwise throughout the sphere to the target scan must converge in trace norm. To see this, extract a diagonal subsequence with convergent matrix elements in a countable number basis. Positivity and every finite partial trace bound give a positive limit of trace at most one. Uniform operator norm at most one extends matrix element convergence to coherent vectors by norm approximation. The theorem forces the limit to be the target projector. Hence the overlaps with the target tend to one, and trace distance is bounded above by the square root of one minus that overlap, by convexity and the pure-state distance formula. Apply the same argument to every subsequence. This is qualitative, with no uniform rate over targets. The [high-excitation pair](oneshell-proof.md) precludes such a rate without restrictions.

This result uses only optical state space and calibrated probabilities. There is no dynamical selection of a particular result, no derivation of positivity from the temporal minimum, and no implication that a physical surface stores the quantum state.
