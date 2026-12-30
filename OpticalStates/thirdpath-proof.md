# 44I · A third path fixes the amount without fitting a mean

[Explanation](thirdpath.md) · [Prior work](thirdpath-protocol.md) · [Numerical checks](thirdpath-check.md)

## Precise implication

Take the [two-port assumptions of 44H, Eqs. (1)–(2)](sameblank-proof.md) at fixed incident action $s>0$ without its mean condition. In particular the same strictly increasing dimensionless response $h$ applies to all arms, settings and tested preparations. Choose $h(0)=0$. We know only the **labels** $h(s)=n\in\mathbb N$ and $h(X)\sim\mathrm{Binomial}(n,p)$, and the probability $G(d)=(1-d)^n$ of an empty port receiving wave fraction $d$. Write $x_j=h^{-1}(j)$ for $0\le j\le n$ on the occupied levels. The positions of those levels are unknown.

For this same source choose one splitter with $m\ge3$ positive wave fractions $p_i$ summing to one. Require nonnegative readings $X_i$ with $\sum X_i=s$ on **each trial**. Suppose for every phase vector

$$
 \left|E\exp\left(i\sum_i \phi_i h(X_i)\right)\right|^2
 =G\left(1-\left|\sum_i p_i e^{i\phi_i}\right|^2\right)
 =\left|\sum_i p_i e^{i\phi_i}\right|^{2n}. \tag{1}
$$

This extends the same phase rule to simultaneous shifts in all arms and identifies the probability of **all** action returning with the binary blank law at the total displaced wave fraction. Orthogonal modes have additive squared norms in the [boundary description](../ActionScale/boundary-proof.md), giving that fraction on reversal. Extending the blank law to the union of the displaced modes remains a physical assumption. The equality includes common shifts. Invariance of its left side under a common shift is a requirement even if the optical right side depends only on relative phases.

Then $x_j=aj$ for $a=x_1=s/n$, and the joint distribution is
$$
 P(X_i=ak_i\text{ for every }i)=
 \frac{n!}{\prod_i k_i!}\prod_i p_i^{k_i},\qquad \sum_i k_i=n,\quad k_i\in\mathbb Z_{\ge0}.
$$
The spacing is common across all positive totals meeting these conditions with the same $h$. One positive triple per total suffices to identify spacing. The conclusion for another set of fractions requires (1) at that set. The result assumes no mean response, optimal statistical sensitivity, prior linear conversion or probability continuity.

## Proof

**All labels are integers and sum to $n$.** Write $K_i=h(X_i)\in[0,n]$. Setting just $\phi_i=2\pi$ gives unit modulus, so $K_i$ lies in one translate of the integers. Vary only $\phi_i$. The coefficient at frequency $n$ on the right of (1) is $[p_i(1-p_i)]^n>0$. On the left it can arise only from labels differing by $n$. This forces both 0 and $n$ to occur and makes the translate integral. On events with $K_i=n$, strict increase and nonnegative conservation force all other readings to vanish. Thus every vertex $n e_i$ occurs. Varying all phases together gives a characteristic function of modulus one everywhere for $\sum K_i$. This bounded variable is constant, for example by the zero second derivative of its squared magnitude at zero giving zero variance. Its value at a vertex is $n$.

**All partitions appear with determined weights.** Form the homogeneous probability polynomial $H(z)=E\prod_i z_i^{K_i}$ and $L(z)=\sum_i p_i z_i$. Write $F^*(z)=F(1/z_1,\ldots,1/z_m)$ for real coefficients. Fourier equality on the torus is an identity in Laurent polynomials,
$$
 HH^*=L^n (L^*)^n.
$$
By [standard phase retrieval factorization](thirdpath-protocol.md), or directly by unique factorization in the polynomial ring localized at the variables, $H$ can contain only the factors $L$ and $L^*$ apart from a monomial. They are irreducible since $L$ is linear and not a monomial and inversion is a ring automorphism. They are not associates when $m\ge3$. Indeed their exponent sets $\{e_i\}$ and $\{-e_i\}$ would have to be translates. Matching the coordinate minima would require translating the second by the all-ones vector, giving total degree $m-1$ instead of 1.

Thus $H=z^b L^r (L^*)^{n-r}$ for some $0\le r\le n$. The scalar is one by evaluation at all ones. The minimum exponent of each coordinate in $H$ is zero by the vertices. The coefficients are positive on the product support so $b_i=n-r$ for all $i$. Its total degree is therefore $r+(m-1)(n-r)$. Equating to $n$ gives $(m-2)(n-r)=0$. Hence $H=L^n$. The multinomial theorem gives the weights and every allowed partition has positive probability.

**Conservation fixes the actual amounts.** In three distinct positions compare the occupied patterns
$$
 (j,1,n-j-1),\qquad (j+1,0,n-j-1),\qquad 0\le j<n
$$
with all other labels zero. Both pay $s$. Subtract their sum equations to obtain $x_{j+1}=x_j+x_1$. Since $x_0=0$, this fixes the entire ladder. The binary law from 44H now also has equally spaced actual readings. Its mean $sp$ follows. Across totals, the same strictly increasing response has only one preimage of label 1. Conversely, multinomial allocation on this lattice satisfies (1) by expansion. This completes the conditional proof.

At $n=1$ the only records are the vertices with probabilities $p_i$. At $n=2$ exchange of two equal labels already strongly constrains the amounts. At $n=3$ binary partitions alone can support the [uneven levels](sameblank-proof.md) $0,.6,2.4,3$. The triple $(1,1,1)$ would pay 1.8 instead of 3. A zero fraction removes a path from the degree argument. With just two active modes the two factors become associates. Vacuum cannot determine $a$. All units rescale if the readings rescale.

## What fails with separate phase changes

For $n=3$ and equal wave shares the ordinary masses at the six permutations of $(2,1,0)$ are all $1/9$. Increase each even permutation by $1/9$ and decrease each odd permutation by $1/9$, or reverse the signs. All weights stay nonnegative. Swapping the two other positions changes the sign while fixing the selected one. Consequently each port histogram is unchanged, including all its Fourier data. All records still conserve three units. This control breaks permutation symmetry of the joint table.

The change of the phase amplitude is, up to sign,
$$
 (z_1-z_2)(z_2-z_3)(z_3-z_1)/9 .
$$
At the three cube roots of unity the ordinary amplitude vanishes and the altered squared magnitude is $3^3/9^2=1/3$. Thus even full individual histograms fail to imply the joint law. This is an artificial distribution, with no claim of an optical realization.

If injectivity is lost, move a small amount between two positive outputs of a multinomial record, randomizing the sign. A nondecreasing response constant on a narrow interval around each positive label retains all phases and all empty events. For instance at unit spacing move .2 with plateaus of half-width .2 and leave single occupied outputs unchanged. The total is conserved but the amounts need not be integer. See also the [two-port plateau](sameblank-proof.md).
