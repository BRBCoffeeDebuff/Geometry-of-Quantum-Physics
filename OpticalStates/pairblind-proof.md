# 42A · Identical single-resonator number laws with different total occupations

[Picture](pairblind.md) · [Prior art](pairblind-protocol.md) · [Independent checks](pairblind-check.md)

## Measurement and states

Use ordinary bosonic Fock space over $\mathcal H=L^2(0,\infty)$ in the [41W convention](polescan-proof.md). All comparisons are on fresh independent copies. At one registered time the passive receiver counts a single stored oscillator. It does not read the output field. Its one-particle amplitude, dropping a common phase, is

$$
 L_{a,b}(f)=\sqrt{b/\pi}\int_0^\infty\frac{f(x)}{x-z}\,dx,\qquad
 z=a-ib,\quad a,b>0.
$$

The row has norm at most one, so can be completed to a normalized output by adding vacuum input. Denote its representing ket by $k$. The normalized symmetric pair wave is

$$
 \Psi(x,y)=C^{-1}(x-y)^2 h(x)h(y),\qquad
 h(x)=P_2(x-2)\,1_{[1,3]}(x),\qquad P_2(t)=(3t^2-1)/2.
$$

Here $C$ is the $L^2$ norm of the numerator. Let $R(x,y)=\int\Psi(x,s)\overline{\Psi(y,s)}\,ds$. It has trace one. Compare A, exactly one photon with density $R$, to B, vacuum with probability one half and state $\Psi$ with probability one half. Both have the same first-order coherence $R$, since the pair alone contributes $2R$. Both have mean number one and the same mean energy. Their total number variances are respectively zero and one. They have orthogonal supports in Fock space.

## The coincidence zero

Put $H(z)=\int h(x)/(x-z)\,dx$. The zeroth and first moments of $h$ vanish. Polynomial division gives $\int x^j h(x)/(x-z)\,dx=z^jH(z)$ for $j=0,1,2$. Applying two possibly different rows to the pair gives

$$
 (L_{a,b}\otimes L_{a',b'})\Psi
 =\frac{\sqrt{bb'}}{\pi C}(z-z')^2H(z)H(z').
$$

The squared difference is the familiar bosonic coincidence node in [other optical settings](pairblind-protocol.md). Here the moment cancellations transport that node to **every** identical resonator pair. For the same row the amplitude is zero. For two different rows it need not vanish. Splitting equally before two distinct chambers adds a factor $1/2$ to the probability of occupying both for a pure pair, after including both particle assignments. B has another factor $1/2$ from the vacuum mixture.

Write $p=\langle k,Rk\rangle$. For B the probability of storing two is $\tfrac12|(L_{a,b}\otimes L_{a,b})\Psi|^2=0$, and the mean is $p$. Hence both A and B have number probabilities $(1-p,p,0,0,\ldots)$ for every setting. Vacuum ancillas cannot add a photon. Both stored density matrices are diagonal in number by total number symmetry, so even full tomography of this one stored oscillator on each run cannot distinguish the two. Different settings measured jointly, a different deadline or measurement of the rest of the field fall outside this statement.

## Minimal one-body rank

The functions $h,xh,x^2h$ are independent. The coefficient matrix of $(x-y)^2$ on these functions is invertible. Thus the pair has Schmidt rank three and $R$ has rank three.

Conversely let A be any one-photon state of rank at most two. Suppose an arbitrary positive Fock state of finite mean number agrees in count law at every setting on an open scan. The means agree, so by [41W](polescan-proof.md) its entire first-order coherence equals A's one-photon matrix. It has mean one. All occupied modes must lie in the support $S$ of that matrix, since the mean occupation of the orthogonal complement is zero and the corresponding number operator is positive.

If any sector $n\ge2$ has nonzero probability, pick a pure component of that sector of positive weight. Number measurements after passive optics are insensitive to coherences between different total numbers. Positivity and the complete absence of two or more stored photons imply that contracting any two particles of that symmetric wave with the same receiver row gives zero for every setting. Indeed the squared norm of that contraction times $n(n-1)$ is its stored second factorial moment. This argument applies separately to each finite sector and requires no global finite second moment.

Contract the other $n-2$ particles with fixed vectors so as to leave a nonzero symmetric two-tensor on $S$. It defines a nonzero homogeneous quadratic in at most two variables. Over the complex numbers it factors into two linear forms. Therefore $L_{a,b}(u)L_{a,b}(v)=0$ on the whole scan for some nonzero $u,v\in S$. After removing the common factors these are holomorphic functions of $z$. A product that vanishes on an open set has a factor vanishing identically. Injectivity of the [Cauchy transform](polescan-proof.md) gives a contradiction. No sector above one is present. Mean one then rules out vacuum. This proves exact certification at ranks one and two and sharp failure at three.

The result is conditional on measuring a passive linear output with true number resolution, no hidden channels outside the scan model and finite mean. It cannot be inferred from a single threshold click alone. Even exact single-photon number would not imply fixed energy for a broadband superposition.
