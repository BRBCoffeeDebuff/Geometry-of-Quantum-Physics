# Unrestricted common diagonal click effects

[Reader](freeclick.md) · [Checks](freeclick-check.md) · [Literature and protocol](freeclick-protocol.md)

## Claim

Use [56H's interferometer](darkweight-proof.md) with the isolated reference in levels zero and one. Let the local click effect on each output equal $f(N)$ for the same function, $f(0)=0$, $f(1)=\eta>0$, $0\le f(j)\le1$. Only the marginal effects matter. No monotonicity, loss formula or independence between the final two bits is needed. Write $B,D$ for unconditional bright and dark rates and $F$ for the single-photon Bell target probability before the final splitter.

$$
D=0\quad\Longrightarrow\quad F\ge 2B/\eta-1 .
$$

For $\eta\ge4/5$ a uniform robust version is

$$
F\ge 2(B-256D)/\eta-1 .
$$

The factor 256 is sufficient, with no optimality claim. The zero-dark line is sharp. We also show continuity of the bound as $D\to0$ at every fixed $\eta>0$. Negative lower bounds can be clipped to zero.

## One root

In a total-number sector $k\ge2$ the protected arm allows just two input columns. It suffices to treat a scalar unit vector $(a,b)$ in the order $|k,0\rangle,|k-1,1\rangle$, then take mixtures. With $p_j=2^{-k}{k\choose j}$ and $x_j=(k-2j)/\sqrt k$, the [two rates](splitbit-proof.md) are

$$
D_k=\sum_j p_j f(j)|a+b x_j|^2,\qquad
B_k=\sum_j p_j f(j)|a-b x_j|^2 .
$$

A zero $D_k$ forces $a=-b x_1$. There is no other zero of this linear function. The reader must therefore be blind to every $j=2,\ldots,k$. Hence

$$
B_k/\eta=4p_1 x_1^2/(1+x_1^2)\le 1/2 .
$$

Check $k=2,3,4,5$ directly. For $k\ge6$ use $4k/2^k\le3/8$. Equality at $k=4$ has equal absolute coefficients, so is an allowed channel with $\psi=|3\rangle,\phi=-|4\rangle$ for the two input states. Mixing it with the identity under the same reader attains the line everywhere between zero and one fidelity.

## Finite-error certificate

In total number one the bright and dark effects are $\eta$ times orthogonal projectors. In total zero they vanish. Thus it suffices to prove $B_k-LD_k\le\eta/2$ on every higher sector for $L=256$. Scaling the whole response by $4/(5\eta)$ reduces the assertion to $\eta=4/5$ when $\eta\ge4/5$.

**Finite part, $2\le k<100$.** For fixed $a,b$, the coefficient of each free $f(j)$ has sign given by $|a-b x_j|^2-L|a+b x_j|^2$. This is a concave quadratic in $j$ (or a negative constant). Its positive set on $2,\dots,k$ is an interval, possibly empty. The worst response sets that interval to one and the rest to zero. For each interval define $v_j=k-2j$, $m_1=4k$ and $m_j=5{k\choose j}$ on the interval, zero elsewhere. In coordinates $(a,b/\sqrt k)$ test the matrix

$$
2\cdot 2^k\operatorname{diag}(1,k)-
\sum_{j=1}^k m_j
\begin{pmatrix}1-L&-(1+L)v_j\\-(1+L)v_j&(1-L)v_j^2\end{pmatrix}.
$$

This is exactly $5\,2^k$ times the desired nonnegative difference as a quadratic form. Both diagonals and determinant are nonnegative in all 166,649 integer checks, including repeated empty intervals. The function validate in [the verifier](freeclick.py) generates the sums by subtracting prefixes. The [first 98 rows](freeclick-data.csv) include the minimum integer determinant and number of comparisons. Floating eigenvalues are illustrative only.

**Uniform tail.** For a fair sign walk $S_k$, writing $h=|k-2j|$ gives $h p_j\le1/2$. To verify, fix $h>0$. The ratio of masses at $h$ at steps $k+2$ and $k$ is $(k+2)(k+1)/((k+2)^2-h^2)$. The peak occurs at $k=h^2$ (possibly also two earlier). For $h=1,2,3$ check directly. For $h\ge4$ factorial Stirling bounds at $k=h^2$ give

$$
h p_j\le\sqrt{2/\pi}\,(1-h^{-2})^{-1/2}e^{-1/2}<1/2.
$$

Here use the factorial bounds with exponential corrections $1/(12m+1)$ and $1/(12m)$ for $m!$. The net correction in the binomial upper bound is negative. For the entropy exponent use $[(1+x)\log(1+x)+(1-x)\log(1-x)]/2\ge x^2/2$ at $x=1/h$, by differentiating twice.

For general $L>1$ let $z=(\sqrt L-1)/(\sqrt L+1)$ and $q=|a|/|b|$. If either coefficient vanishes, no term is positive. Otherwise positivity requires one fixed sign of $x_j$ and $zq<|x_j|<q/z$, by the reverse triangle inequality. There are at most $1+\sqrt k\,q(1/z-z)/2$ such indices. Completing the square in either variable bounds each positive difference by

$$
\frac{4L}{L-1}\min(|a|^2,|b x_j|^2).
$$

For one term use the geometric mean $|ab x_j|\le|x_j|/2$ and the walk bound. For all remaining terms use $|a|^2\le1$ and $p_j\le1/(2\sqrt k\,zq)$. Summing even if the response is one gives

$$
B_k-LD_k\le\frac{L}{L-1}\left(\frac1{\sqrt{k}}+\frac1{z^2}-1\right).
$$

At $k\ge100$, $L=256$, this is at most $(256/255)(0.1+64/225)<0.4$. This completes the certificate over unbounded occupation. The total weight of sectors above one is at most $1-F$, giving the claim.

For any fixed positive $\eta$, choose $L$ and a sector cutoff large enough that the entire tail costs at most $\eta/2$. On the finitely many lower sectors compactness of the unit spheres and response cubes implies that the maximum of $B_k-LD_k$ approaches the maximum with $D_k=0$ as $L$ grows. Indeed a contrary sequence would have $D_k\to0$ and a converging subsequence violating the zero-dark bound. If the constraint set is empty the penalized maximum goes to minus infinity. Thus for every $\epsilon>0$ some finite $L$ gives $F\ge2(B-LD)/\eta-1-\epsilon$ uniformly. This last argument is qualitative.

The use of higher response data has disappeared at the price of weaker sensitivity. Unmatched readers require a separate proof. The counterexample in the [checks](freeclick-check.md) shows why.
