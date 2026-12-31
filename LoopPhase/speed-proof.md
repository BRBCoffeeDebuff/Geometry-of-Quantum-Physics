# 29U · Least rotation and sharp uniform approximation

[Read the physical explanation first](speed.md) · [Protocol and prior work](speed-protocol.md)

## 1. What is charged

Use $n\ge2$ arrival basis states, $s=\lambda t$ with $\lambda>0$ and one time-dependent joint unitary from identity with a fixed product ancilla. Any mixed ancilla may be purified with a passive reference. Compare channels **from launch**, accessible at arbitrary stopping times without earlier measurements. No divisibility constraint on the approximation. Use absolutely continuous paths, allowing corners. At almost every s charge

$$
h=iU'U^\dagger,\qquad b=(\max\operatorname{spec}h-\min\operatorname{spec}h)/2,
\qquad A=\int b\,ds.
$$

Suprema and infima replace extrema if necessary. This is the least operator norm after subtracting a scalar. The physical generator in the specified frame is $\hbar\lambda h$. Thus $A$ is an angle, and $\hbar A$ has action units. It is neither deposited energy nor the work of implementing the control. Count all controls in that frame. An external source of instantaneous random jumps changes the model. A cap $b\le g$ is an essential bound. The zero-cap device stays at identity.

Write $Z|j\rangle=e^{2\pi i j/n}|j\rangle$ and $|+\rangle=n^{-1/2}\sum_j|j\rangle$. Keep the [29T](when-proof.md) dephasing law

$$
K_{ij}(s)=e^{-s r_{i-j}},\qquad r_k=\sin^2(\pi k/n),\qquad
\Phi_s(\rho)=\sum_l p_l(s) Z^l\rho Z^{-l}.
$$

Here $p_l=n^{-1}\sum_k e^{-s r_k}\cos(2\pi k l/n)$. This is the heat flow from 0 with generator $(S+S^T-2I)/4$ for cyclic shift S. Equivalently take a Poisson count of mean $s/2$ and add that many fair signed steps modulo n. The two directions coincide for n = 2. This proves positivity for $s>0$ and normalization. The Fourier outcomes $Z^l|+\rangle$ have probabilities p on input $|+\rangle$. The same intensities arise for ordinary classical phase modulation.

## 2. The entire curve, compared to a destination

**Claim.** At every regular point the minimum speed of an exact realization is

$$
v(s)=\left\|(\sqrt p)'\right\|_2=\frac12\sqrt{\sum_l (p_l')^2/p_l}.
$$

One realization attains it everywhere on $s>0$. For an arbitrary joint pure evolution on the uniform input project onto the fixed Fourier outputs, retaining the environment. Block norms are $\sqrt{p_l}$. The derivative of a norm has magnitude at most that of the vector derivative. The squared derivative norms of the blocks sum to the squared joint speed, which is at most $b^2$ in the scalar gauge above. This proves necessity for any dilation, including ones without the phase symmetry.

For sufficiency put $x=\sqrt p$. Define a real orthogonal bath evolution by $R'=(x'x^T-xx'^T)R$, $R(0)=I$. It sends $e_0$ to x by normalization and uniqueness. In each arrival sector conjugate R by the fixed diagonal matrix with entries $e^{2\pi i jl/n}$. The joint unitary starts at identity, and the output bath vectors have exactly Gram matrix K. Its Hermitian generator has extreme eigenvalues $\pm\|x'\|$ by the two-dimensional rotation formula. This works for any absolutely continuous unit x with $x(0)=e_0$. At zero the derivative need only be integrable.

For prescribed snapshots only, the minimum angle is the sum of $\arccos \sum_l\sqrt{p_l(s_i)p_l(s_{i+1})}$, including the initial point. Necessity follows by length on the sphere. Shorter great-circle arcs between consecutive nonnegative vectors stay nonnegative and attain it. The least peak is the largest arc divided by its own time interval. For one endpoint this recovers [Fung and Chau Eq. (52)](speed-protocol.md), $\arccos\sqrt{p_0}$. For n = 2, 3 the conditional off-center direction is fixed and escape increases, hence the endpoint suffices. For $n\ge4$ a distance-two outcome has probability of order $s^2$ and a neighbor of order s. The direction changes on any initial interval. Uniqueness of the shorter arc gives strict excess length.

The speed is at most $1/\sqrt{8s}$. Indeed the Poisson score $k/s-1/2$ has variance $1/(2s)$, and its conditional expectation given the final port is the port score $p'_l/p_l$. Conditioning cannot increase the second moment. Conversely the escape probability $E(s)=1-p_0(s)=s/2+O(s^2)$ gives the binary lower bound $v\ge E'/(2\sqrt{E(1-E)})$. Thus $v\sim1/\sqrt{8s}$. The exact path has finite length on compact intervals and infinite initial peak. This is the established short-time obstruction in the present variables.

## 3. A sharp minimax statement

Let $D_g$ be the infimum over all devices with cap g of $\sup_{s\ge0}\frac12\|\Phi_s-\Psi_s\|_\diamond$. One device has to work at every stopping time. **For every n and $g\ge1$**

$$
\boxed{D_g=\max_{0\le a\le3/8}
  \{E(a/g^2)-\sin^2(a/g)\}
=\frac{1}{16g^2}+O(g^{-4}).}
$$

The numerical protocol proposed large g. The following analytic estimates include the g = 1 stress case. No optimality assertion for the schedule at smaller positive g.

**Lower bound.** For input $|+\rangle$ the initial matched fraction is 1. By the two-block length argument, the unmatched fraction at s is at most $\sin^2(gs)$ for $gs\le\pi/2$. One outcome difference lower bounds half diamond distance. Take $a=g^2s$. The expression in braces is strictly concave on this interval since E is concave and $2a/g\le.75$. Its derivative changes sign from positive to negative, using $g\sin(.75/g)\ge\sin(.75)>.5$. Uniform Taylor expansion gives the displayed leading term by maximizing $a/2-a^2$.

**Construction.** For phase mixtures with probabilities p and q, half diamond distance is exactly total variation. The triangle inequality gives one direction, the uniform input and Fourier outputs the other. Thus it suffices to move a real unit vector with squared entries q. Put $\epsilon=1/g$, $r=\epsilon^2$, $A_1=3/8$, $B=5/8$. Let w be the nonnegative unit vector uniform on the distinct nearest neighbors. In the formulas below the component y excludes coordinate 0. Restore the central component as $\sqrt{1-\|y\|^2}$. Use

1. $y=\sin(a\epsilon)w$ through $A_1$.
2. Interpolate y **linearly** between this value and $\sqrt{p_{\ne0}(Br)}$ over $[A_1,B]$.
3. Use $x=\sqrt{p(ar)}$ thereafter.

First segment speed is g. The last is at most $g/\sqrt{8B}$. Write $N(s)$ for total mass on the neighbors. On the first segment one jump alone gives $N(ar)\ge(ar/2)e^{-ar/2}\ge a^2r\ge\sin^2(a\epsilon)$ since $e^{-3/16}/2>3/8$. The only excess q mass is at zero. Thus the error there is exactly the claimed difference.

## 4. Why the joining segment cannot spoil the maximum

Here are uniform bounds with slack so that the grid is dispensable. Define
$$
F(a)=E(ar)/r,\quad c=\sin(A_1\epsilon)/\epsilon,\quad
d=\sqrt{N(Br)/r},\quad m=4(d-c),\quad L(a)=c+m(a-A_1).
$$
The neighbor amplitude is $\epsilon L(a)$ along w. By Taylor inequalities for sine and the one-jump lower bound,
$$
.375-.009r\le c\le .375-.008r,\qquad
d\ge\sqrt{5/16}\,e^{-5r/32}\ge .559-.088r,\qquad m\ge .416.
$$
The mean of $r_k$ is $1/2$ and its second moment is between $3/8$ and $1/2$ (expand the squared cosine). As $0\le r_k\le1$, Taylor bounds on $1-e^{-ar r_k}$ give
$$
a/2-a^2r/4\le F(a)\le a/2-(3/16)a^2r(1-a/3),\quad
F'(a)\le1/2-(3/8)ar(1-a/2).
$$

**Speed.** Restoring coordinate 0 multiplies speed by at most $1/\sqrt{1-\|y\|^2}$ by Cauchy–Schwarz. The squared length between the two y endpoints divided by r equals $F(B)+c^2-2cd$. This decreases in c and d in the stated range since $d>c>0$. Using their lower bounds and $F(B)\le.3125-.0579r$ gives at most $.033875+.0115r<.0454$. Squared norm is convex along the segment, so $\|y\|^2\le E(Br)\le .2546$ using $r\le1$ and the same bound. Thus
$$
\left\|dx/da\right\|^2\le16r(.0454)/(1-.2546)<r,
$$
equivalent to the desired speed cap.

**Error.** N is concave up to $s=B$. Let $b_k$ be the neighbor probability after k discrete steps. Then $4N''$ is the Poisson average of $b_{k+2}-2b_{k+1}+b_k$ by two differentiations. For $k=0$ this is at most $-1.5$ since $b_0=0,b_1=1,b_2\le1/2$. Otherwise it is at most 2. The zero-step weight is at least $e^{-5/16}>4/7$, proving concavity. It follows that the neighbor q mass $rL^2$ is at most N throughout, by convexity and the endpoints.

Let H denote the probability of being outside both the center and the neighbors. Both true and constructed far masses are at most $B^2 r^2/8$ by the second factorial moment of the jump count and linear interpolation of far amplitudes. If the q center is deficient, all excess lies in the far ports. Their total is at most $.048829r^2$. For $n\ge3$ the exact second moment is $3/8$, so the lower bound at $a=1/4$ alone is $r(1/16-3r/256)$. This exceeds the far mass. For $n=2$ there are no far ports.

If q has central excess, this excess plus all q far mass is $r(F-L^2)$. Bound the concave F by its tangent at $A_1$ and keep the square exactly. Then
$$
F-L^2\le F(A_1)-c^2+
  \frac{[F'(A_1)-2cm]_+^2}{4m^2}
\le .046875-.0163r+\frac{(.082r)^2}{4(.416)^2}\le .046875 .
$$
Indeed $F'(A_1)\le .5-.11425r$ and $2cm\ge8(.375-.009r)(.184-.080r)$. For every n the lower bound at $a=1/4$ is at least $r(1/16-r/64)\ge .046875r$. This covers both signs and proves the equality. The schedule allows a change of generator at each join, with no impulsive rotation.

## 5. Reproduction and limits

Run from the root with Python 3.12 and the [listed environment](README.md).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/speed.py
python3 -B LoopPhase/speed_plot.py
python3 -B LoopPhase/verify.py
~~~

[Length table](speed-length.csv) compares a folded difference of Poisson counts via scaled Bessel functions, an independent matrix exponential, and discrete arcs from conditioning on total count. The latter truncate at 95 and Bessel indices at absolute 80, only up to s = 32. Omitted mass is bounded by Poisson mean 16 tails above those cuts. Propagate the full rotation matrix with DOP853 in $\sqrt s$, independently of the exponential and arc calculation. Coarse tolerances can miss the column target. The solver refines from relative $10^{-6}$ to $10^{-12}$ with absolute tolerance a tenth as large. [Schedule](speed-data.csv) tests 1,251 uniform points, both joins, the optimizing root and a logarithmic tail. The grid cannot certify a continuum optimum. [Binary clipping](speed-clip.csv) keeps the missed angle. [Trial design](speed-cost.csv) uses exact binomial tails with seed 2912301 for the 50,000 simulations per row. These compare one observable on one fixed preparation. The upper bounds for all inputs require the proof.

The resource could be hidden by a pre-correlated input, a different time origin, an omitted generator or an ideal external bath. No projection, irreversible pointer, or selection of a realized outcome has been derived.
