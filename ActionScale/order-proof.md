# 33B · Two slopes and a finite set of possible comparisons

[Reader's example](order.md) · [Prior results and design](order-protocol.md)

## Data and assumptions

For labels low and high, measure angular gaps $\omega_A,\omega_B>0$ by separate time evolution. In quantum language $K_i=\omega_i|1\rangle\langle1|$ generates that evolution in inverse seconds. On independently equilibrated samples measure the two additive mechanical gaps $\epsilon_A,\epsilon_B>0$ in joules. These observables use the same two labels. Model their equilibrium probabilities by a product Gibbs law at common $0<\beta<\infty$. Define

$$
r=\omega_B/\omega_A,\qquad s=\epsilon_B/\epsilon_A,\qquad
\frac{\epsilon_B/\omega_B}{\epsilon_A/\omega_A}=\frac{s}{r}.
$$

The conventional isolated two-level Hamiltonian gives $\epsilon_i=\hbar\omega_i$. Keeping the two descriptions distinct is an identifiability exercise. The mismatch cases are deliberately broken models, which can also represent errors in clocks or thermometry. No new quantum time law is claimed.

**Extra order condition.** For each permitted group, every individual string with larger total angular gap has probability no greater than a string with smaller total. Degenerate strings need not be equally weighted. On a state diagonal in the clock basis this is passivity with respect to the sum of the $K_i$. Indeed a reversal allows a swap that reduces its expectation. In the other direction any unitary gives a doubly stochastic population transformation. Every permutation has expectation at least the oppositely sorted value, hence so does each convex combination. Physical passivity concerns the mechanical Hamiltonian and follows separately from Gibbs weights. Both assertions about ordering can be formulated without unitaries.

## Exact interval with at most N elementary clocks

Differences in excitation counts of the same sign cannot produce an inversion. Opposite signs reduce after exchanging the two patterns to $m$ more A and $n$ fewer B, $m,n>0$. They need at least $m+n$ clocks, with that many sufficient. For the particular strings $X$ with all A excited and all B low and $Y$ with the reverse pattern,

$$
K_X-K_Y=\omega_A(m-nr),\qquad
\log(P_X/P_Y)=-\beta\epsilon_A(m-ns).
$$

An inversion occurs exactly when $(m-nr)(m-ns)<0$. This is the interval in [Skrzypczyk et al., Eqs. (8)–(9)](order-protocol.md) with the angular generator used for their ordering. Multiplicities of a total occupation are irrelevant to individual string probabilities. This is why comparing two histogram bins with different multiplicities can give a spurious reversal.

Let $L_N$ be the largest positive $m/n<r$ with $m+n\le N$, or zero if absent. Let $U_N$ be the smallest such ratio strictly above $r$, or infinity. Then all order checks up to $N$ pass **if and only if**

$$
L_N\le s\le U_N .
$$

Every fraction below $r$ imposes a lower bound and every one above it imposes an upper bound. At the endpoints population equality causes no strict inversion. At a clock tie the clock comparison imposes nothing. If $r=a/b$ is reduced, adding equality of populations at ties forces $s=r$ for $N\ge a+b$. This extra condition is akin to structural stability under splitting a degeneracy in either direction. An unresolved frequency difference is no proof of an exact tie.

The increasing map $x\mapsto x/(1+x)$ sends $m/n$ to $m/(m+n)$. The two strict neighbors of $r/(1+r)$ among reduced fractions in $[0,1]$ of denominator at most $N$ therefore give both endpoints by the inverse map, even if the center itself belongs to the list. This is the usual Farey sequence. By density of the rationals, the intersection of these intervals over all finite $N$ is $\{r\}$. Thus the extra order assumption forces equality of the two action scales. Arbitrary common rescaling remains possible if the absolute energy reference is unknown. Infinite temperature or a joint pure ground state loses this inference.

The [solver](order.py) forms the transformed intervals and checks them against raw allocations through 64 clocks. For $\sqrt2$ signs are obtained by squaring positive operands. It independently tensors single-clock probabilities, sorts every labeled string by clock total and checks neighboring groups against the running minimum through size ten at two temperatures. The tolerance $10^{-11}$ separates ties from inversions in these finite cases. The [cost search](order-cost.csv) moves through increasing totals and checks the first numerator strictly above the smaller transformed ratio. That numerator cannot decrease when the denominator grows. Exact rational and quadratic comparisons identify the first strict witness. An initial output underflowed at 1,253 clocks. The stored probabilities use decimal exponentiation of floating log probabilities to retain the scale. No probabilities are used to locate the rational witness.

## Why the swap is not a free engine

When $P_X>P_Y$ and $K_X>K_Y$, exchanging the two strings changes $\langle K\rangle$ by $(P_X-P_Y)(K_Y-K_X)<0$. However Gibbs weights force $E_X<E_Y$. The mechanical energy change is $(P_X-P_Y)(E_Y-E_X)>0$. A cyclic device with all other parts restored must supply this energy. Using the first sign to infer extracted work would presuppose the missing connection. The same counterexample works for a classical joint probability table. It does not imply that an isolated quantum system can assign two different physical Hamiltonians to the same evolution.

## One predeclared sampling decision

At $m=5,n=3$ and $1.49\le r\le1.51$, X has the larger clock total with margin at least .47 in A units. Thermally prepare the labeled devices, isolate them and count all joint states. Fresh runs must establish the same free clock spectrum, absence of residual interactions, common temperature, positive finite gaps, equilibrium, and readout stability. Perform spectroscopy using a separate time reference and calorimetry independent of the assumed frequency conversion. Calibrate confusion and erasures including false positives from the much more common other strings. An absolute error of $10^{-4}$ is already too large to imply the 1% relative guarantee for the patterns here.

Write $p_x,p_y$ for true probabilities and put tildes on recorded probabilities. Require $|\tilde p_i-p_i|\le.01p_i$ in each case, identically and independently across groups. Keep all groups, including misses, in the absolute rates. Under the clock ordering $p_x\le p_y$, so the recorded fraction among the two special labels obeys

$$
q=\frac{\tilde p_x}{\tilde p_x+\tilde p_y}\le \frac{1.01}{1.01+.99}=.505 .
$$

Given the total $D$ of both labels in a million groups, the X count is binomial $(D,q)$. Reject for an upper tail at .505 of at most .001, with no rejection at $D=0$. Conditioning supplies a test statistic, with acquisition fixed before looking at any counts. Unconditional size is at most .001 for any distribution of $D$ under this model. No conditioning on remote settings or suppression of misses is involved.

For the alternative, $p_x=3^{-5}(1+2^{-1.8})^{-3}$ and $p_y=p_x2^{5-3(1.8)}$. Even the lowest $q$ is above .56396. For each $D=2000,\ldots,5000$ evaluate the exact binomial rejection threshold and conditional power at the lowest $q$. Multiply the smallest power by one minus the two exterior tail bounds for $D$, using $.99(p_x+p_y)$ for the low tail and $1.01(p_x+p_y)$ for the high tail. The [computed bound](order-test.csv) is .9846195, using floating-point binomial tails. This is one test with three model controls, not four experimental discoveries. Seed 3302001 controls only the synthetic multinomial counts.

With separate baths replace $s$ by $s\beta_B/\beta_A$ in the probability comparison. A ratio 1.2 of inverse temperatures makes $s=1.5$ look like 1.8 exactly. Its reciprocal masks the mismatch. If common temperature or the rare-event response is uncertified, there is no inference about action scales. Even perfect statistics only test the additional order premise. The smaller estimator under a trusted product Gibbs model is $\log(P_{B,0}/P_{B,1})/\log(P_{A,0}/P_{A,1})$, from individual clocks alone.
