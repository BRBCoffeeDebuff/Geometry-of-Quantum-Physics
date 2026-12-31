# 35S · From ordered quiet rates to equally spaced energies

[Short version](order.md) · [Prior results and frozen comparison](order-protocol.md) · [Tests](order-data.csv)

## Assumptions

Use a single occupied input, monochromatic light of angular frequency $\omega>0$, and a set of admissible **measured** energy totals $E\ge0$ in joules. Include zero. Work with a given energy, or with regular conditional kernels and assumptions on every attained daughter used in the argument. There is no assumption of an initial grid.

1. A filter of depth $u$ seconds keeps wave power fraction $s=e^{-2\omega u}$. Its rejected energy is exactly zero with probability $b_u(E)>0$ given total energy $E$. A blank at the first tap leaves the same response for the second. Depths add, so $b_{u+v}(E)=b_u(E)b_v(E)$. Blank probability is one for zero energy and at zero depth.
2. At a common depth the chance of silence strictly decreases with energy. For a comparison of several colors require this **same ordered response** on the union of calibrated energies. At one color only its own ordering is needed. Energy is sufficient for this response even when an earlier split and its total are known.
3. At a balanced first split write the two branch energies as $Y$ and $E-Y$, with $0\le Y\le E$. They sum on every launch. As in [35R](retap-proof.md#which-premise-connects-the-two-experiments), grouping all descendants of each branch leaves this joint law unchanged as later taps vary. For a tap on **either** branch and for each tested depth, a quiet monitor is equally likely as for the direct route of equal wave fraction, conditional on $E$. Use every depth or a sufficiently long list as specified below.
4. Apply the same balanced comparisons to energies arising from the first split and repeat on smaller levels. This **closure under subdivision** can be supplied by independently preparing those totals or by verified conditional comparisons on daughter beams. It is stronger than matching the first split at one large total. It does not require sending two independent preparations into the same filter.

These are hypotheses about a family of instruments, not standard conservation laws. In particular no condition $b_u(E+F)=b_u(E)b_u(F)$ has been imposed. There is no Hilbert space, energy generator, supplied action constant, mean split or count distribution among these assumptions.

## One color

There is a nonnegative strictly increasing rate $r(E)$ in inverse seconds with $r(0)=0$ and $b_u(E)=\exp[-2ur(E)]$. Indeed $-\log b$ is additive and nonnegative in depth, so monotone, hence linear. Set $h(E)=r(E)/\omega$. A monochromatic tap is quiet with probability $s^{h(E)}$. Write $x=h(E)$ and $K=h(Y)$. By the two routes,

$$
 0\le K\le x,\qquad \mathbb E s^K=\left(\frac{1+s}{2}\right)^x. \tag{1}
$$

Likewise for $L=h(E-Y)$. We do **not** know yet that $K+L=x$.

**Counting the steps.** The [35R proof](retap-proof.md) applies to the variable $K$ alone since it lies in $[0,x]$. Thus $x=n$ is an integer and $K$ is binomial with parameters $n,1/2$. The same holds for $L$. A short continuum proof is to set $H(z)=\mathbb E e^{zK}$, entire because $K$ is bounded. Then $(1+e^z)H'=xe^zH$ on the negative real axis and by analyticity everywhere. Comparing leading terms at $z=i\pi$ shows that the order of vanishing of $H$ there is exactly $x$. Thus $x$ is a nonnegative integer. Binomial expansion and transform uniqueness finish. The finite proof needs $s=4^{-j}$ through $j=2N$ if $h(E)\le N$ is independently assured. Without a known bound use all positive integer $j$ or an interval. A bound on joules alone does not supply a numerical bound on $h$ without rate information.

**From steps to joules.** Every label $k\in\{0,\ldots,n\}$ has positive probability. Strict ordering gives exactly one energy $e_k$ with $r(e_k)=k\omega$ and
$$
0=e_0<e_1<\cdots<e_n=E.
$$
All the complementary readings also belong to this list. Reflection $y\mapsto E-y$ reverses the order and maps this finite set onto itself. It must exchange $e_k$ and $e_{n-k}$. Therefore $e_k+e_{n-k}=e_n$. By repeating on all smaller levels, $e_j=e_1+e_{j-1}$ for $j\ge2$. It follows that **every attainable total at this color is $n\epsilon_\omega$ with $\epsilon_\omega=e_1$**, and the distribution of energy between the two ports is the ordinary binomial allocation. Strict ordering on the common domain of this tone ensures the same $e_1$ for different initial totals. If only vacuum is available nothing calibrates it.

As a check, even with unordered but distinct energies and the two binomial laws given, reflection is a weight-preserving involution with at most one fixed point. Equal binomial weights occur only at $k$ and $n-k$. Any two different such labels must be exchanged since fixing both would require two distinct energies at $E/2$. This is the only matching in the [exhaustive search](order-pairs.csv) through level eight.

**Other splits.** If the same route comparison holds at fraction $p$, substitute $1-p+ps$ for $(1+s)/2$. Then the tested arm receives $k\epsilon_\omega$ with probability $\binom nk p^k(1-p)^{n-k}$. For one step this gives chance $p$ at one detector and $1-p$ at the other. With physical wave power $p=|g|^2$ this recovers the binary squared-gain rule conditional on the supplied coupling. One balanced comparison alone cannot determine the response at 70/30. The calibrated wave power and the equivalence of the two monitor routes are real inputs.

## Does the same action work at every color?

For any two tested colors with nonzero levels write the common relation as

$$
 r(n\epsilon_\omega)=n\omega,\qquad
 r(m\epsilon_\nu)=m\nu.
$$

If arbitrarily high levels are attained at both, closure supplies all positive multiples. Strict order implies that $n\epsilon_\omega$ and $m\epsilon_\nu$ compare in precisely the same way as $n\omega$ and $m\nu$ for **every** $n,m$. By density of rational ratios (the [classical comparison by multiples](order-protocol.md#nearest-prior-work)) this gives
$$
 \epsilon_\nu/\epsilon_\omega=\nu/\omega,\qquad
 \epsilon_\omega=a\omega .
$$
The constant $a>0$ has units joule seconds. This proof uses no preassigned proportionality, energy conversion between colors or law for independent pulses. The nontrivial cross-color premise is that **a common depth probes a single ordered function of absorbed energy**. If $\nu/\omega$ equals a sampled rational $n/m$, exact agreement of the two rates and injectivity suffice. The comparison of one at $2\omega$ with two at $\omega$ is the smallest such example.

Conversely any $a>0$ works. On each monochromatic family use levels $n a\omega$, ordinary independent choices of the output for each of $n$ units and $r(E)=E/a$. This realizes the required identity. A classical meter programmed with those choices passes. No reported result gives an absolute numerical value for $a$. Nothing constrains untested gaps of the rate function. Neither a broadband distribution nor composition of interfering sources has been derived.

### Finite comparisons

Normalize the single payment at frequency one to one. For a second frequency $\nu=\sqrt2$, define $B$ to be the measured reference levels in that normalization. If its first $M$ levels are compared against $B$, its single payment $\epsilon$ must lie strictly between
$$
 \max_{b\in B,1\le k\le M,\ b/k<\nu} b/k
 \quad\text{and}\quad
 \min_{b\in B,1\le k\le M,\ b/k>\nu} b/k,
$$
using zero and infinity for missing bounds. These intervals are **exact** for the ordering requirement. For every interior $\epsilon$, interpolate a strictly increasing $r$ through $(0,0)$, the reference points $(b,b)$ and $(k\epsilon,k\nu)$. Use ordinary splitting on each finite ladder. This constructs serial, conservative and route-consistent alternative models on the specified monochromatic preparations. At a sampled equality the corresponding energy is forced instead. In the table adding frequency two uses its calibrated reference multiples. For a cap of one, that extra reference itself needs a separate calibration.

The [computed intervals](order-data.csv) through height eight permit $1.4<\epsilon<1.5$ for just two colors. A payment of 1.47 passes. With a tenth reference level the test compares $7\sqrt2<10$ against $7(1.47)>10$ and excludes it. A third tone at twice the reference supplies level ten by its fifth multiple, so height seven already suffices. At height 64 the two-color interval is $(41/29,58/41)$. Finite precision weakens comparisons of nearby rates. Strict order cannot certify the size of a gap in joules from a gap in rates without further calibration.

## Removing hypotheses

* **Only a top split.** Take energies $(0,1,1.7,2.7)$ with labels $0,1,2,3$. A binomial split of label three satisfies conservation and the two route identities even at every $p$. Retesting label two forces $1+1=1.7$, a contradiction. Its full blank law on both sides at balance is already impossible if that branch is split into label-one daughters as required by the recursive comparison. This counterexample models a top split and local binary blank readouts only. If a stronger device assumption already forces subdivision at lower levels, it is unavailable.
* **Only weak order.** For arbitrary original positive integer $N$, let unit size be $1+.2/N$ for the entire launch. At each daughter with $k\le N$ units its energy is $k(1+.2/N)$, and $\lfloor E\rfloor=k$. Use the common rate $r(E)=\omega\lfloor E\rfloor$ on the attainable energies. The unit size can be read back from any nonzero energy as $E/\lfloor E\rfloor$. Allocate the $k$ pieces by independent coins. All the one-color comparisons, conservation, serial composition and recursion hold at arbitrarily large totals. There are different energies at the very same level. The [flat response data](order-flat.csv) test the example. No strict order is available.
* **Only separate responses.** Allow $r_\omega(E)=\omega E/\epsilon_\omega$. Any positive payments work, independently at every frequency. A common monotonic receiver at the same physical depth does real work. A gain that changes with wavelength can fake a failure.
* **Only an average, or a meter with memory.** The [35R examples](retap-check.md#controls-that-expose-the-assumptions) apply. A monitor can record which route was taken and adjust its flag. Similarly a positive detection threshold can merge close readings or lose small amounts. A continuous range of calibrated totals at a single exact frequency is inconsistent with all the premises, since a strictly increasing rate cannot send it into the integers. In realistic light the bandwidth, unobserved loss and energy resolution have to enter the model before that observation could be used as a test.

## Independent checks and one decision

The [program](order.py) enumerates permutations rather than imposing the complement relation, computes optical probabilities by repeated creation operations and tests the generating identity against a direct optical filter at two depths, at three frequencies and fractions .3, .5 and .7. [Mode data](order-modes.csv) agree within $10^{-9}$. Cross-color bounds use exact fractions for candidate endpoints and separate comparisons of all pairs. No pseudorandom samples. [Reproduction instructions](README.md#replay).

The recurrence can use very rare events. At balance, a specified branch receiving level one out of $n$ has probability $n2^{-n}$. Even seeing this **once** with 99% probability costs [about $1.33\times10^{18}$ trials](order-rare.csv) at level 64. This is the cost of that sampling strategy. Checking near-equal divisions recursively or preparing lower levels directly can be easier.

For the single preselected test use an independently calibrated reference scale, a source supplying label one at frequency $\sqrt2$ relative to the reference, a direct energy absorber, and score $\min(E/2,1)$ in reference units. Establish the single level independently of the energy being tested, for example by source preparation and calibrated quiet response checks on separate trials. Ordinary quantum optics with a shared action gives .70710678. The alternative finite-ladder model gives .735. Below or at .72105339 choose the common scale and above it choose the stated alternative, using the exact [threshold](order-test.csv). With 16,134 independent launches and adverse bias .002 each, Hoeffding bounds each directional risk by .01. The score is bounded even if the source sometimes fails. Keep every trigger with a fixed score assigned to missing records. Include their rate, dark counts, source faults, recovery, frequency and reference calibration, missed energy and gain errors in the budget. A bound on mean absolute energy error alone contributes at most half that bound in reference units. The budget is precision intensive. Any unbounded calibration error withdraws the guarantee. This compares two fixed energy responses. A rejection does not identify which assumption or device failed. No other comparison was assigned a statistical test.
