# Timing, numerical checks and a possible experiment

[Reader](randomdial.md) · [Proof](randomdial-proof.md) · [Literature and protocol](randomdial-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B randomdial.py
OPENBLAS_NUM_THREADS=1 python3 -B randomdial_plot.py
~~~

[Code](randomdial.py) · [Plot](randomdial_plot.py) · [62 cases](randomdial-data.csv)

The code integrates squared amplitude sums with $E e^{ixt}=\exp(i\pi x)\operatorname{sinc}(\pi x)$ using $\operatorname{sinc}(y)=\sin(y)/y$. It separately integrates matrix exponentials by 24- and 64-node Gauss–Legendre rules. At the faster rate 13 the coarse error reaches $5.06\times10^{-5}$. The fine rule agrees to within $2\times10^{-16}$ here. The smooth failure uses 96 and 192 nodes on its support. These are numerical cross-checks at tolerance $10^{-8}$, not rigorous error enclosures.

The independent final test transforms eight control histories and checks every probability against a product of measurement operators. All six orders and an additional triple $(\pi/6,0.431,5.935)$ are tested. The table gives the worst count error, the untruncated cap and the maximum vector distance at this additional triple. Seed 55517 produces four complex basis changes. Tilting the generators towards a different basis introduces interactions. At the first such tilt of 0.4 the worst count error is 0.46010, with a vacuous bound. All drift rows intentionally break the group law and violate the claimed implication outside its domain. Empty fields do not represent observed zeros.

## Two different experimental goals

For disjoint arms with any common integer rate $k\ne1$, $Z=E|e^{ikt}-e^{it}|^2/36=1/18$ and $M=0$. In 100 independent random reference trials the probability of no event under that specified alternative is $(17/18)^{100}<0.0034$. For example, zero events reject a rate-seven drive at 1% if the independently guaranteed event probability remains above $1-0.01^{1/100}$. Fix the alternative in advance. This small comparison alone does not validate the general structure.

For the full inequality take a separate campaign with one preselected final order. With zero reference and zero pair events in a million independent trials each, simultaneous upper rates of $1-(1/300)^{1/10^6}$ give $q\le0.03471$. Reject compatibility if the observed full-error fraction in 2,000 independent final trials minus $\sqrt{\log(300)/4000}$ exceeds the computed cap. Use exact binomial upper limits with nonzero events. The family error budget is 1% before systematics. For a combined campaign split the budget before collection and recompute. Missing trials count against exclusion. Use independent controls for probe visibility, phase drift, timing, losses and consistency of repeated increments. Propagate additional confidence allowances.

The reference must track the actual duration. A common timing density at least $c$ times uniform permits replacing $Z,M$ by upper rates divided by $c,c^2$ for independent draws. No positive $c$ exists for a digital grid. Timing uncertainty in a fixed held-out operation cannot be ignored for unbounded rates. A verified generator bandwidth or a separate instrument-error bound could address that in practice.

Classical propagation through the complete interferometer predicts these intensity fractions. Standard quantum evolution gives the corresponding control probabilities. This is a conditional test of a laboratory mechanism. No fundamental discriminator or lab data are claimed.
