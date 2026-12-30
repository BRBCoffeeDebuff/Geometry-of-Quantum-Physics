# Classification from a ray stabilizer, normalization and one comparison standard

[Reader](idlepaths.md) · [Checks](idlepaths-check.md) · [Literature and protocol](idlepaths-protocol.md)

### Assumptions and result

Use [53E](rankread-proof.md) without any chord expense. Add ray invariance of the source under $H=S(U(1)\times U(m-1))$, the stabilizer of the input ray in $SU(m)$, $m\ge3$. This includes relative phases of the marked coordinate. The remaining paths can undergo arbitrary special-unitary mixing. This is stronger than saying that the label alone stays constant. For example the coherent combination of both signs in 53E generally fails this ray hypothesis.

For some nonnegative integers $r,s$ with $h=r+s>0$, the orbit on its closed span is unitarily equivalent to
$$x\ \longmapsto\ \Phi(x)=x^{\otimes r}\otimes\bar x^{\otimes s},\qquad x=ge_1.$$
The reader on that orbit has $q_i=|x_i|^2$ and ranking exponent $\gamma=2/h$. The phase character on rephasing $x$ is $d=r-s$. No finite-dimensional assumption on the original Hilbert space is required. This identifies a cyclic representation up to unitary equivalence, without specifying physical factors or a response on other states.

### Reduction to a scalar function

The action on $v$ of $H$ is a continuous one-dimensional character. The subgroup $SU(m-1)$ has trivial character since its Lie algebra is its own commutator and the group is connected. The quotient records the first phase $e^{i\phi}$, hence the character is $e^{id\phi}$ for an integer $d$. Thus $\Psi(x)=U(g)v$ is well defined for the **unit vector** $x=ge_1$ and $\Psi(e^{i\phi}x)=e^{id\phi}\Psi(x)$. Inner products, linear in the second variable, depend only on $z=x^*y$, since any two vector pairs of the same Gram matrix are related by a unitary, made special unitary on a spare dimension. Write this inner product as $F(z)$. It satisfies $F(1)=1$, $F(\bar z)=\overline{F(z)}$ and $F(e^{i\phi}z)=e^{id\phi}F(z)$.

All calibrated examples for one path now lie on one ray. The repeated comparisons give $q_i=f(|x_i|^2)$ with $f(t)=|F(\sqrt t)|^\gamma$ by [53E, Step 1](rankread-proof.md). Every probability vector of squared entries is achievable by completing a unit column. Compare $(a,b,1-a-b,0,\ldots)$ with $(a+b,0,1-a-b,0,\ldots)$. Since calibration gives $f(0)=0$, normalization gives $f(a)+f(b)=f(a+b)$. Nonnegativity implies monotonicity, and $f(1)=1$ fixes rationals then all reals. Thus $f(t)=t$. This short proof needs only a **common coordinate response** once granted. Operationally, invariance of a given port's response to rephasing it and mixing its complement, plus permutation covariance on ordinary input rays, gives the same scalar reduction directly. Those are substantive reader assumptions.

The overlap $F(t)$ on positive real arguments is real, continuous and never zero, hence positive by $F(1)=1$. Therefore
$$F(z)=|z|^h e^{id\arg z},\qquad h=2/\gamma>0,\qquad F(0)=0.$$

### A small circle forces integer powers

Put $r=(h+d)/2$, $s=(h-d)/2$ for now real. Choose $0<t<1/2$ and $x(\theta)=(\sqrt{1-t},\sqrt t\,e^{i\theta},0,\ldots)$. The kernel along this circle depends on the difference angle through $z=1-t+t e^{i\theta}$. Every Fourier coefficient of $F(z)$ must be nonnegative. It is the squared norm of a Fourier component of $\Psi(x(\theta))$, or equivalently the limit of quadratic forms on regular polygons.

Write $u=t/(1-t)$. With powers defined near one,
$$F(z)=(1-t)^h(1+u e^{i\theta})^r(1+u e^{-i\theta})^s.$$
For every positive integer $j$, the coefficient at $j$ divided by $(1-t)^h$ is $\binom rj u^j+O(u^{j+2})$ by two absolutely convergent series. The coefficient at $-j$ has leading factor $\binom sj$. Positivity for all sufficiently small $u$ forces every binomial coefficient of each exponent to be nonnegative. A negative exponent fails at $j=1$. A noninteger positive exponent $r$ fails at $j=\lfloor r\rfloor+2$, and likewise for $s$. Thus both are nonnegative integers. This special argument is an application of [positive kernel tests](idlepaths-protocol.md).

Now $F(z)=z^r\bar z^s$ everywhere. The displayed product wave has exactly this Gram kernel. Sending each orbit vector to its counterpart preserves norms of finite sums and hence gives a unitary between closed spans, intertwining the actions. Conversely every such product with $h>0$ meets the assumptions using the stated reader. The whole orbit is no larger than the corresponding finite product of symmetric powers. Any invisible orthogonal complement is unrestricted.

### What is doing the work

The scalar proof uses at least three paths. In two paths $f(t)=t^2/(t^2+(1-t)^2)$ also normalizes. This is a counterexample to that **step**, with no assertion that it obeys the entire kernel and ranking hypothesis. With misses, even the ordinary coordinate wave permits $q_i=|x_i|^4$ and the rest missing. A common response derived from inaccessible wave overlaps is a physical restriction. A direct empty-path assumption on the output achieves the probabilities more simply but does not characterize the whole complex wave.
