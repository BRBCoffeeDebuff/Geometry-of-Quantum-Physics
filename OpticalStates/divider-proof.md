# 44E · An action unit from one angular sweep, conditional on equality

[Read first](divider.md) · [Prior work and fixed comparisons](divider-protocol.md) · [Checks](divider-check.md)

## From wave geometry to two experimental numbers

For a real pulse history of finite [boundary action](../ActionScale/boundary-proof.md), its least Dirichlet energy filling supplies a squared norm. Use two orthogonal copies of the same time profile. A real lossless rotation of an input with one empty channel gives the normalized pair $(\sin u,\cos u)$, $0\le u\le\pi/2$. Let $p=\sin^2u$, $q=1-p$. These are calibrated **wave** fractions. The derivative in $u$ has norm one. Rotating the first output phase and removing the common phase component gives $(iq\sin u,-ip\cos u)$, squared norm $pq$. Here $i$ denotes the quarter-turn on both real quadratures. With mean incident action $\mu$ the mean squared lengths are $\mu$ and $\mu pq$. Neither length depends on a photon scale.

Now take two nonnegative calibrated readings $X,Y$ in action units, for example energy divided by a fixed angular frequency. Denote the total by $S=X+Y$ and imbalance by $Z=qX-pY=X-pS$. This is the linear combination conjugate to those two phase shifts **if** the readings measure their generators. That physical identification needs a model. The following theorem uses the readings themselves, without assuming conjugacy, a Hilbert space of quantum states or a lattice.

## Statement

Let $P_p$ be the joint reading law for each setting. Assume

1. The entire law of $S$ is independent of $p$, with finite positive mean $\mu$. Separate trials suffice. At $p=0$ always $X=0$, and at $p=1$ always $Y=0$.
2. Relative to a fixed dominating measure on readings let $f_p=\sqrt{dP_p/d\nu}$. Assume continuity on the closed interval in real $L^2(\nu)$, local absolute continuity inside it, and finite costs below. A dominating probability can be used by mixing a countable dense set of settings under Hellinger continuity. The derivative is with respect to $p$.
3. Average uniformly in $p$. Define

$$
 C=\int_0^1 4pq\|f'_p\|^2\,dp,\qquad
 D=\int_0^1\frac{E_p[Z^2]}{pq}\,dp .
$$

$C$ is squared statistical speed in angle averaged over wave fraction. $D$ uses a **second moment about the calibrated fraction**. A deterministic bias contributes to it. $C$ is dimensionless and $D$ has units of action squared.

Then $\mu^2\le CD$. **Equality holds exactly when**, for a common $a>0$, the sum is $S=aN$ for some nonnegative integer random variable $N$ and

$$
 P_p(X=ak,Y=a(n-k)\mid N=n)={n\choose k}p^kq^{n-k},\qquad 0\le k\le n.
$$

The unit is unique and measured by $a=\mu/C=D/\mu$. The distribution of $N$ is arbitrary with finite positive mean. This statement concerns distributions, including their atoms. It gives no microscopic decomposition of a pulse.

## Proof

For a bound $L$ multiply $Z$ by $1_{S\le L}$. Differentiate its bounded expectation on compact interior intervals. The derivative of $Z$ is $-S$. Integrating, both endpoint terms vanish by continuity and the empty-port conditions. Thus

$$
 \int_0^1 E_p[S1_{S\le L}]\,dp
 =2\int_0^1\langle f'_p,1_{S\le L} Z f_p\rangle\,dp .
$$

The right side is absolutely integrable by the two weighted costs. Passing to infinity by monotone convergence on the left and weighted $L^2$ convergence on the right gives $\mu$. No second moment of $S$ is needed. In fact the identity holds even for a varying total law with $\mu$ replaced by its setting average. Completing a square gives, for every proposed $a>0$,

$$
 aC+D/a-2\mu
 =a\int_0^1\left\|2\sqrt{pq} f'_p-\frac{Z}{a\sqrt{pq}}f_p\right\|^2\,dp. \tag{1}
$$

Cauchy–Schwarz yields the inequality and positivity of both costs. At equality choose $a=\mu/C$. The integrand vanishes almost everywhere, so

$$
 2f'_p=\left(\frac{X/a}{p}-\frac{Y/a}{q}\right) f_p,\qquad
 dP_p=(2p)^{X/a}(2q)^{Y/a}\,dP_{1/2}. \tag{2}
$$

For rigor restrict to $S\le L$ on each compact interior interval. Divide the first equation by its positive scalar solution, a bounded invertible multiplication there. The derivative of this quotient in $L^2$ vanishes. Restore all finite readings and all interior $p$ by exhaustion. This avoids differentiating a log at zero probability.

Disintegrate $P_{1/2}$ at $S=s$. By invariance of that marginal the conditional mean of the multiplier in (2) equals one. This holds at once for all rational $p$ off one null set of totals. Extend by continuity for each fixed finite $s$. With $t=s/a$, $r=\log(p/q)$ and $M(r)=E_{1/2}[\exp(rX/a)\mid S=s]$ this says

$$
 M(r)=\left(\frac{1+e^r}{2}\right)^t\quad (r\text{ real}).
$$

**Where integers enter.** Since $0\le X\le s$, $M$ is entire. By the identity theorem the differential equation $(1+e^r)M'=t e^r M$ holds on the complex plane. At $r=i\pi$ write $M=(r-i\pi)^k h$ with $h(i\pi)\ne0$ and $k$ a nonnegative integer. This is possible since $M(0)=1$. Comparing leading coefficients gives $-k=-t$, including $t=0$. Thus $s/a$ is an integer. This is a compact-support proof of a [known convolution-power obstruction](divider-protocol.md). It uses no physical complex time. By the binomial theorem and uniqueness of bounded moment transforms the center distribution is binomial with parameter $1/2$. Equation (2) gives the stated division at every interior setting. The endpoints follow from the hypotheses.

Conversely the binomial law gives $E_p[Z\mid S]=0$, $E_p[Z^2\mid S]=aS pq$, and (2) upon direct differentiation inside the interval. Thus $D=a\mu$ and $C=\mu/a$. The square roots are continuous up to the endpoints by truncation of the total law. On compact interior intervals derivative tails have squared norm bounded by a constant times the omitted mean number, proving local absolute continuity. This proves both directions.

## Which premise supplies the physics?

One sufficient physical postulate is that for one common conversion $a$ the statistical angular sensitivity costs at most the wave rotation in units of $a$, and the normalized mean-square imbalance costs at most that same rotation, $aC\le\mu$ and $D/a\le\mu$. Equation (1) then forces both equalities. Even their sum suffices. The two lengths computed above motivate these tests. The boundary minimum alone gives neither test. In particular replacing a phase-generator variance by the second moment is a substantive extra step unless the average split has already been justified.

**Failure on centering.** Set the proposed unit to one. Deliver the whole fixed amount $t>0$ to the first output with probability $r=p^t/(p^t+q^t)$ and otherwise to the second. Then $r'=t r(1-r)/(pq)$. The two centered cost densities are identical,

$$
 4pq\|f'_p\|^2=\frac{\operatorname{Var}_p Z}{pq}
 =\frac{t^2 r(1-r)}{pq}=t r'.
$$

Both integrals equal $t$, even at $t=3/2$. But the raw cost also contains $t^2\int(r-p)^2/(pq)\,dp>0$ for $t\ne1$. This is a counterexample to using only pooled centered fluctuations. Even for two integer units, using a binomial with success odds $2p/q$ instead of $p/q$ fools the centered test.

One can instead suppose **pointwise** $4pq\|f'_p\|^2\le\mu/a$ and $\operatorname{Var}_p Z\le a\mu pq$. Centering the cross term in (1) is harmless because $\langle f_p,f'_p\rangle=0$. The integrated derivative of $E_p X$ is then bounded above on any interval by $\mu$ times its length. This follows by the truncation above using a constant sum law. The full interval attains the bound, so $E_p X=p\mu$ everywhere. Hence $E_p Z=0$ and the raw theorem applies. This stronger local premise needs its own reason.

## Scope

Exchange of ports sends $p$ to $q$ and $Z$ to $-Z$. Changing meter units by a factor $b$ scales $D$ by $b^2$, $\mu$ and $a$ by $b$ and leaves $C$ fixed. A completely blank input fixes no scale. Ordinary deterministic classical division at a nonzero fixed total puts its probability on a different point at every setting. Such a family has no Hellinger continuity. A finite-resolution noisy instrument requires its own forward model. These exclusions matter. No universal value of action or source of irreversible records has been proved.
