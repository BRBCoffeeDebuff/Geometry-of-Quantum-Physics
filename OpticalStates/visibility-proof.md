# Two exact setting counts for an adjustable path marker

[Reader](visibility.md) · [Literature and scope](visibility-protocol.md) · [Verification](visibility-check.md)

## Apparatus and result

Use $M\ge3$ input times, one exit including both ends, a stable input of at most $D\ge1$ photons with arbitrary unobserved internal states and arbitrary internal dimension. The unused ports are vacuum. At the recorded exit a single time goes to

$$C e_i=(e_i\otimes a+e^{i\phi_i} e_{i+1}\otimes b)/2,$$

with independent auxiliary unit vectors $a,b$ common to the apparatus and overlap $\langle a,b\rangle=\rho$ made real by a phase, $0\le\rho\le1$. They are tensor factors independent of the incoming labels, not random vectors conditioned on the pulse. Both marker components are counted with the same response. The other exit has the relative minus sign, completing an isometry. Independent losses at known positive efficiencies can be inverted on finite count tables. Use all launches.

Among designs using **strictly positive** overlaps the minimum number of distinct $\rho$ that identifies the incident total number law for all such sources is

| Record at each overlap | Required values |
|---|---:|
| Single total | $\lfloor D/2\rfloor+1$ |
| Separate odd and even counts, or the complete timing record | $\lfloor D/4\rfloor+1$ |

Phase patterns are a separate resource. Without knowing the preparation, a sufficient phase average uses independent uniform $(D+1)$st roots on all $M-1$ overlapping links, at most $(D+1)^{M-1}$ patterns per overlap. Continuous independent uniform phases work too. No minimality is claimed for these patterns. The lower bounds survive arbitrary scans of the link phases. No analyzer mixing the output times after this interferometer is included.

## Sufficiency

By [the cut argument](slotphase-proof.md) average over phases to remove unequal time occupations. This also works for complete timing or a total since the counted output effects only weight times diagonally. All remaining products have equal counts of leftward and rightward crossings on each link. Number coherences vanish. Take the generating variables on even and odd output times to be $1+4x,1+4y$. The diagonal of the one-body generating matrix is $a_0=1+x+y$ and successive link magnitudes enter the formal polynomial as squares $U=\rho^2x^2,V=\rho^2y^2$ after the path phases cancel. Each pair of opposite crossings costs degree two. The result is a single polynomial $P(a_0,U,V)$ of weighted degree at most $D$ with weights $(1,2,2)$, independent of the setting. This reasoning does not require symmetry of the time state by itself. The incoming generating function is $P(z,0,0)$.

For total counts, $x=y$. At each fixed $x$ the polynomial in $\rho^2$ has degree at most $\lfloor D/2\rfloor$. Interpolate to zero. Then $a_0=1+2x$ gives the whole incoming polynomial.

For the two groups consider the difference of two possible polynomials. At overlap $r>0$, write $U=X^2,V=Y^2$. Equality of the measured laws implies that the difference vanishes at $a_0=1+(X+Y)/r$ for all formal $X,Y$. Evenness gives all four choices of signs. Thus it is divisible by

$$H_r=\left[(a_0-1)^2-(X^2+Y^2)/r^2\right]^2-4X^2Y^2/r^4.$$

At distinct positive overlaps the corresponding linear factors are all distinct. Their product has degree four per setting. A nonzero difference therefore cannot survive $4L>D$ with $L$ settings. This argument extends [48Q](parityfour-proof.md) to every finite cap and pulse length.

## Necessity with physical sources

Use just three consecutive input times, which can be embedded in any longer pulse. As in [48R](fullclock-proof.md), let $B$ be the middle single-photon generating polynomial. Let $U$ be the difference between the outputs from a pair at inputs 1 and 2 with identical labels and the pair with orthogonal labels. Define $V$ by reflection. For the complete timing record, at a probe overlap $\rho$ we have $B=1+x+y$, $U=\rho^2 x^2$, $V=\rho^2 y^2$, where $x,y$ use the **two middle output times** only. The expressions do not depend on any phase. At the entrance, before passage, their total generating polynomials are $z,0,0$ respectively.

For a single total, use the signed combination $(B-1)^2-4U/r^2$ at each design value $r$. It vanishes there because $x=y$. For full arrival data, use $H_r$ with $(B,U,V)$, which vanishes there even for independent output variables. Products of signed combinations are physical signed sums. Give separate factors mutually orthogonal sets of internal labels, within each monomial, so the probability generating functions multiply by independence. Sums and subtractions mean signed preparation weights. Constants denote vacuum. Each quadratic factor uses at most two photons, each quartic at most four.

Take the product over all settings. At any one setting its own factor is zero. At the entrance the product is $(z-1)^{2L}$ or $(z-1)^{4L}$ respectively, which is nonzero and changes the single weight. The total signed mass is zero. Normalize the positive and negative parts by their equal mass. These are two genuine mixtures with equal data at every tested overlap. They obey the cap whenever the corresponding degree is at most $D$. With no setting there is trivially no identification. This construction needs enough independent labels, so smaller internal dimension may weaken the lower bound.

At $\rho=0$ the one-exit effect for total counting is $I/2$, giving uniform binomial thinning without a phase scan. Complete marking is a useful limiting case and changes the setting problem.

## Marker, splitter and common phase

With early intensity fraction $p$ and no marker, an input at time $i$ goes to $(\sqrt p\,e_i+\sqrt{1-p}\,e^{i\phi_i} e_{i+1})/\sqrt2$. The **total** effect has diagonal $1/2$ and links $\sqrt{p(1-p)}/2$, identical to a balanced marker of overlap $2\sqrt{p(1-p)}$. Hence all total count statistics agree, even without phase averaging. The time weights change with $p$ so the odd/even proof for markers does not automatically transfer.

A single random path phase $\pm\arccos\rho$ instead makes only the mean one-body effect identical. For the [48R pair](fullclock-proof.md) the total generating difference with a real marker and efficiency $\nu$ is $\nu^4(z-1)^4(1-\rho^2)/480$, by substitution in its signed identity. With a random phase alone it is zero on every launch setting. A classical field predicts the same mean intensity equivalence. A nonlinear click probability can distinguish different intensity fluctuations even under classical Poisson detection. No quantum departure is inferred.
