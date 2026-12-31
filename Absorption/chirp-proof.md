# 30H · Unknown spectral phase and the measure class of a clock

[Example and scope](chirp.md) · [Screen](chirp-protocol.md) · [Known-phase problem](roll-proof.md)

## Relative time labels and a nuisance parameter

Write $y=e/B-6$ with $B=2\pi\hbar/\tau$, and $f(y)=\cos^2(\pi y/2)$ on $[-1,1]$, zero elsewhere. Choose the early or late pulse j = 0 or 1 with equal priors. Its normalized amplitude is
$\sqrt{f(y)}\,e^{-2\pi i j y}e^{i\beta b(y)}$. The carrier phase is immaterial. The unknown phase changes neither the energy distribution nor the orthogonality of the pair at fixed $\beta$. Take $b(y)=y^2$ first. The clock law R has bounded support, with preparation independent of j and $\beta$. A pure preparation can be represented by its constant unit amplitude in $L^2(R)$. Allow arbitrary degeneracies. A purification with a zero-energy register gives upper bounds for mixtures.

As in [30D](bands-proof.md), the stationary accepting effects act within total-energy sectors. For total $6+x$, use $a$ for the clock energy and $y=x-a$. The incident columns in $L^2(R)$ are

$$
v_{j,\beta,x}(a)=\sqrt{f(x-a)}\,e^{-2\pi i j (x-a)}e^{i\beta b(x-a)}.
$$

The integration measure is $dx\,dR(a)$, also when R is singular. The available output on a valid report has the specified exclusive meter gain 5, remaining energy $1+x$, and no signal. All needed output levels and energy-degenerate memory are assumed. The upper bounds hold even if these resources are restricted.

## An interval of unknown phases

For an effect reporting j, its positive square root must annihilate every wrong column if wrong reports are forbidden. Nonnegativity gives that conclusion at almost every x for each $\beta$. Intersect the full-measure sets for a countable dense sequence of coefficients in the allowed interval, then use norm continuity to get one full-measure set of x for the interval. At such x the closed span of the wrong columns is exactly

$$
\overline{\{v_{1-j,0,x}(a)\,F(b(x-a))\}} ,
$$

where bounded measurable F suffice. To see this, push $f(x-a)dR(a)$ forward under b. Orthogonality of any square-integrable function to the exponentials on an interval makes the Fourier transform of a finite complex measure vanish there. Compact support in b gives an entire transform, hence the measure is zero. This proves density. It needs a set of coefficients with a finite accumulation point, not a minimum phase range. A finite calibration set is different.

For an injective b on the illuminated offsets the correct-to-wrong phase ratio is a function of b. The correct vector then belongs to the forbidden span. Thus an unknown cubic phase over an interval excludes any nonzero error-free report, even with a continuous initial clock. The same holds for an unknown extra linear delay. This is a requirement on a **single fixed** instrument, not a bound on adaptation given the coefficient.

For $b(y)=y^2$ the only possible distinct points with equal b are the reflections $a$ and $2x-a$. Decompose $R=R_s+p(a)\,da$ with $R_s$ concentrated on a Lebesgue-null Borel set S. For almost every x,

$$
R(2x-S)=0,\qquad
\int_{\mathbb R}R(2x-S)\,dx=\int dR(a)\int {\bf1}_S(2x-a)\,dx=0 .
$$

On the singular component b is therefore one-to-one up to null sets, without a partner of positive conditional weight in the continuous component. More explicitly the image under b of the portion in S is disjoint in measure from the image of its complement, since its entire preimage lies in $S\cup(2x-S)$. On that image take F equal to the correct-to-wrong ratio on the unique occupied sign of y and zero elsewhere. The two inverse branches $a=x\pm\sqrt b$ make this a measurable choice. The instrument kills the correct vector restricted to S too. **Any purely singular R, including a countable ladder or a singular continuous law, gives zero unambiguous success.** The success contribution from mixed spectral types cannot exceed the mass of the absolutely continuous part.

## Achievability with a density

For a coherent reference use the absolutely continuous component only. At fixed x, change coordinates from a to $r=|x-a|>0$ with two branch labels. Both Jacobians have magnitude one. Let $m_\pm=f(\pm r)p(x\mp r)$. The nuisance phase is common to both entries, even for an arbitrary even function of y. Read the two-dimensional sign pair separately at every $(x,r)$. [Binary unambiguous discrimination](bands-proof.md) gives the following achievable contribution per $dx\,dr$,

$$
m_++m_- -|m_+e^{-2\pi i r}+m_-e^{2\pi i r}|.
$$

It is strictly positive wherever both masses are positive and $2r$ is not an integer. If the density part has nonzero total mass, take a positive-measure bounded subset where it is bounded below. That set has positive intersection with its translate by $2r$ for all sufficiently small r, by continuity of translation in $L^1$. The pulse is positive near zero. Thus a coherent choice gives strictly positive success, independent of the quadratic coefficient. This proves an existence criterion for arbitrary energy laws **when coherence may be prepared**. It need not hold for every mixed state at those populations.

The direct integral of the two-dimensional contractions needs a place to preserve orthogonality of different r values at fixed x. One implementation keeps r in a degenerate register behind the two public labels. It is an extra memory assumption. No measurement of which sign of y was taken precedes interference. There is no claim of an optimal uniform rate over all possible non-diagonal readers for a bounded coefficient interval.

For a pure uniform reference on $[0,W]$, $W=.75$, compatible totals run from $x=r$ to $W-r$. The rate is

$$
H_{\rm pair}=2\int_0^{W/2} f(r)(1-2r/W)(1-|\cos(2\pi r)|)\,dr
=.110258853821\ldots .
$$

All residual energies are nonnegative since the signal itself starts at 5. At an exactly known coefficient any phase can instead be compensated by an energy-diagonal unitary, recovering [30G](roll-proof.md).

## What a finite experiment can reject

Take the three initial energies $a_i=0,.375,.75$ with arbitrary populations $p_i$. Fix the input independently of the initial clock and randomize $\beta$ as the sum of two independent uniforms on $[-L,L]$, $L=128$. The modulation phase is internal to the signal preparation. It rotates no part of the clock. For the difference of the two phase-averaged unnormalized input density matrices at x, diagonal entries vanish. Off-diagonal magnitudes are

$$
2\sqrt{p_i p_j f(x-a_i)f(x-a_j)}|\sin(\pi d)|
\,\mathrm{sinc}^2\!\left(Ld(2x-a_i-a_j)\right),
\quad d=|a_i-a_j|,\quad\mathrm{sinc}(t)=\sin(t)/t .
$$

For correct C and wrong B probabilities, $C-B$ is at most half the integrated trace norm of this difference. The observable difference of the two valid-report effects is a contraction. Bound the half norm by the sum of absolute upper-triangle entries, take $f\le1$ and integrate using $\int_{\mathbb R}\mathrm{sinc}^2(t)\,dt=\pi$ (Parseval for a box). The result is bounded by

$$
\sum_{i<j}\sqrt{p_i p_j}\,b(d_{ij}),\qquad b(d)=\pi|\sin(\pi d)|/(Ld).
$$

Write $u=b(.375)$ and $v=b(.75)$. The largest eigenvalue of the symmetric three-site matrix with off-diagonals $b(d)/2$ and zero diagonal is $(v/2+\sqrt{v^2/4+2u^2})/2=.048931754754\ldots$. Purification permits arbitrary degeneracies and mixtures within the three energies. The restriction is on the initial energy differences of every participating reference, not on the number of lamps. For independent scores in $[-1,1]$ use adverse means $p=.048931754754\ldots+.005$, $q=H_{\rm pair}-.005$. At $n=16000,k=1280$, Hoeffding gives size at most $e^{-(k-np)^2/(2n)}$ and miss probability at most $e^{-(nq-k+1)^2/(2n)}$. See [the power table](chirp-cost.csv). Its null simulation illustrates a bounded distribution at the envelope, not an asserted physical saturator.

## Independent controls

[Code](chirp.py) propagates the two phase-bearing inputs through the same report rotations, integrates the allowed interval in x and includes all unmatched weight as blanks. [Paired data](chirp-data.csv) agree with a separate scalar integral within $10^{-9}$. The quartic control cancels. The chosen cubic control makes .005516 wrong reports per launch. Erasing the reference phase makes correct and wrong equally likely.

[Three-level controls](chirp-control.csv) include a second fixed reader trained on precisely two possible coefficients, −8 and 8. At each total its two rows are chosen in the orthogonal complements of the respective wrong columns for both coefficients. Row norms $1/\sqrt2$ suffice for contraction by the Frobenius bound. Both promised cases give .12897 correct and numerical zero wrong. At an unlisted zero setting it gives .04147 wrong. This demonstrates why testing a few settings cannot certify an interval. It is not a numerical proof of an infinite-dimensional kernel. Going from 128 to 256 integration nodes per segment changes these tabulated scores by less than $10^{-9}$.

A [separate calculation](chirp-bound.csv) diagonalizes the full phase-averaged matrices for the 30G clock. With unrestricted valid readout its best signed score is about .04233. [Changing the number of reference levels](chirp-sites.csv) tests uniform discrete clocks with the same end energies and permits wrong labels. The 512 and 1,024 point rules differ by below $10^{-6}$ in all these latter checks. Refined quadrature can see a nonzero signed score in a device that could never give an error-free reading on the entire coefficient interval. Those are different objectives.
