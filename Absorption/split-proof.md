# 30F · Why discrete optimality ends at half a bandwidth

[Explanation](split.md) · [Literature and frozen test](split-protocol.md) · [Initial-clock problem](span-proof.md)

## Statement and existence

Use [30E's apparatus](span-proof.md) with all needed outgoing energies, including two stationary report directions per total, exact energy conservation, a pure independent reference, equal-prior delays and no errors. Time-shifted pure inputs occupy a flat band of unit width. Write $u(a)=e^{2\pi i a}$ and $Z(x)=\int_{[x-1,x]}u(a)\,dR(a)$ for any probability measure R supported in $[0,W]$. The minimum blank fraction is $J(R)=\int |Z(x)|\,dx$.

For $1/2<W\le1$ an optimizer exists and every optimizing law has both endpoints in its support. It has **no atom strictly between them** and has positive weight there. Consequently no finite or purely atomic reference attains the optimum. Finite references approximate it arbitrarily well. The lower endpoint $W=1/2$ is excluded. There the two endpoint masses are optimal.

For weak convergence of measures on the compact clock interval, $Z(x)$ converges except possibly when one window edge hits an atom of the limiting measure. Those x form a countable set. Dominated convergence on $[0,1+W]$ gives continuity of J. Compactness gives existence and finite approximations follow by replacing each short interval by one site. This does not require compactness of the space of optical implementations. The score is attained in the abstract class allowing spectral measures, as in 30D.

## No unused span

Translating a whole law by t multiplies $Z(x-t)$ by $u(t)$ and leaves J unchanged. If the actual span is less than W, translate the left edge of support to 0. Average these translated laws for t uniformly on $[0,\delta]$ within the available slack. The triangle inequality cannot increase J.

The inequality is strict. For $0<x<\min(\delta,1/2)$ the nonzero contributing vectors, after removing the common phase $u(x)$, are

$$
F(y)=\int_{[0,y]}e^{2\pi i(a-y)}\,dR(a),\qquad 0<y=x-t<x .
$$

They have strictly negative imaginary part because there is positive mass below each such y. Yet their directions tend to the positive real axis as $y\downarrow0$ by the shrinking arc. They cannot be on one fixed ray for almost every y in that interval. Thus averaging gives strict improvement on a set of positive length. The new law is a permitted coherent preparation with these energy probabilities. It is not a randomized, unread phase setting.

## Splitting an interior atom

Suppose mass p at $a\in(0,W)$ is replaced by $p/2$ at each of $a-\epsilon,a+\epsilon$. Put $v=p u(a)$, $L=\int_{[0,a)}u\,dR$ and $R_+=\int_{(a,W]}u\,dR$. For $W\le1$ the leading change in J is

$$
J_{\rm new}-J_{\rm old}=-\epsilon\,[D(L,v)+D(R_+,v)]+o(\epsilon),\qquad
D(b,v)=|b|+|b+v|-2|b+v/2|.
$$

Indeed, outside intervals of radius $\epsilon$ around a and $a+1$, both new sites lie in the window or both outside it. The combined arrow changes by at most $p(1-\cos(2\pi\epsilon))=O(\epsilon^2)$. At entry, ignoring the atom itself, the other arrows tend to L uniformly across the shrinking interval. After removing the named atom, the remaining mass near a tends to zero by continuity on decreasing sets. This includes any other atoms accumulating there. The opposite window edge lies strictly outside the clock support for small enough $\epsilon$. The old arrow changes from zero to v halfway through the interval. The new one is $v/2+O(\epsilon)$ throughout. Integrating gives the first term. At exit the same reasoning uses $R_+$, reversing the two old halves. The midpoint inequality gives $D\ge0$, strictly if b is not collinear with v.

For $W<1$ at least one side of an interior atom has length strictly below $1/2$. It has positive mass by the full span result. After rotating v to the positive real axis, the imaginary contributions from that side have one strict sign. Thus at least one deficit is positive. No such atom is optimal. [30E](span-proof.md) excludes a law consisting solely of the two endpoints for $W>1/2$.

At $W=1$ the only remaining possibility is an atom at $1/2$ with other mass solely at 0 and 1. Any further interior mass would again give a strict imaginary part on one side. Write the three populations as $p,q,r$. Their blank probability is

$$
J=\tfrac12(p+r+|p-q|+|r-q|)\ge\tfrac12(1-q+|1-3q|)\ge1/3.
$$

This candidate also loses. Equally spaced levels $0,1/4,1/2,3/4,1$ with weights $(3,1,3,1,3)/11$ have successive prefix lengths $(3,\sqrt{10},1,0)/11$. By reflection $J=(4+\sqrt{10})/22<1/3$. No extension above one bandwidth is made.

These arguments exclude atoms in the interior. They do not establish absolute continuity, a particular density or uniqueness. They also do not demand that either endpoint itself be an atom. A mixed reference supported on countably many energies cannot do better because purification preserves that energy law.

## A certificate that covers untested energies

At $W=3/4$ let $N=256$, $h=W/N$ and $a_j=jh$. Use the [integer witness](split-witness.tsv). Its first 257 weight entries are nonnegative integers, normalized by their actual sum 1,000,000,000,001. The corresponding pure reference has the square roots of these probabilities as amplitudes. For these weights the success $1-J$ is achievable by the [matched reciprocal measurement](bands-proof.md). Integrate lengths exactly up to outward rounding on the 513 intervals cut out by the sites and those sites plus one.

For the converse choose a complex test function d constant on those same intervals, with real and imaginary parts given by the last two witness columns divided by $10^{12}$. Check $|d|\le1$ by integer squares. For **any** R, not only the discrete one, Fubini and projection give

$$
J(R)\ge \int g(a)\,dR(a)\ge\min_{0\le a\le W}g(a),\qquad
g(a)=\operatorname{Re}\!\left(u(a)\overline{V(a)}\right),\quad
V(a)=\int_a^{a+1}d(x)\,dx .
$$

Within each clock cell V is linear because both moving ends stay in fixed intervals. We have $|V|\le1$ and $|V'|\le2$. Thus $|g''|\le4\pi^2+8\pi<65$ in each cell. Subdivide every cell into m parts. Linear interpolation from the values at subdivisions gives the rigorous lower bound

$$
\min g\ \ge\ \min_{0\le i\le Nm}g(ih/m)-65(h/m)^2/8 .
$$

This follows from the second derivative remainder for interpolation within each part. The possible kinks at clock sites are already included in the mesh. It is also why a dense optimization over prepared sites alone would have been insufficient.

### Verifying without the optimizer

Run from the root with Python assertions enabled.

~~~sh
python3 -B Absorption/split_cert.py
~~~

The [checker](split_cert.py) uses only integers and fractions. It verifies a bracket of width $10^{-30}$ for $\pi$ using Machin's identity and alternating arctangent sums. A rotation by $2\pi W/(Nm)<.02$ uses the degree-16 Taylor polynomial with remainder at most $.02^{17}/17!$. At scale $S=10^{22}$ each approximating rotation differs in norm from the exact one by less than $2/S$ including truncation. The current vector norm is checked to be at most two. Another $2/S$ suffices for rounding both coordinates after multiplication. The accumulated phase-vector error is bounded by $8Nm/S$. The primal integral of this error costs at most the same amount, since each unit of mass is active for a length of one. The projection error has the same bound since $|V|\le1$. Upper lengths use integer square roots plus one unit. Endpoints are printed with outward rounding.

The original floating-point candidate had 78 directions exceeding the unit disk after conversion to integers. The integer check rejected it. Reducing the target radius by $2\,10^{-12}$ before truncation fixed this. [Optional conic generator](split_cone.py) and [mesh diagnostics](split-cone.tsv) are for finding candidates only. The primal and dual estimates in that diagnostic table use solver arithmetic and the grid restriction. They are not the rigorous bounds.

At $m=256$ the [verified interval](split-data.csv) for the unrestricted success is

$$
0.582198930881\ \le\ H_{\max}\ \le\ 0.582208200201 .
$$

The left endpoint bounds the actual finite witness from below. The direct unitary calculation gives .58219893088146. The gap to any other design is at most .000009269320. No physical accuracy at this scale is assumed.

## Independent challenges

[Simulation](split.py) uses the full reciprocal instrument on the 257-site preparation, 385 [individual weight splits](split-check.csv) and 15 [slack tests](split-slack.csv). In each of the 55 examples with $1/2<W<1$ the smallest tested split improved the answer rate. Some larger splits failed. At W = 1 the centered three-site exception has zero linear gain and requires the different competitor above. No finite sample proves the continuum result.

**Withdrawn experiment.** Let C and B denote true correct and wrong rates with at most two occupied initial energies. [30E's overlap bound](span-proof.md) gives $(\sqrt C-\sqrt B)^2\le1/2$. If $B\ge.0003$, even hiding .00005 of the wrong outcomes leaves the probability of observing none at most $(1-.00025)^{25000}$. Otherwise the observed correct probability is at most $(\sqrt{.5}+\sqrt{.0003})^2+.00005$. The upper binomial tail at 13,375 is below .00063. These disjoint parameter cases give a size bound of .00193. Assumptions are independent identically prepared launches and independent classification errors within the stated budget.

For the alternative clock use [the three-level cancellation weights](span-proof.md) at .75. The nominal correct rate is $c=1-.75/(1-\cos(.75\pi))$. Under allowed relabeling of correct as wrong with joint probability $\epsilon=.00005$, zero observed errors has probability $(1-\epsilon)^{25000}$. Given none, each report is correct with probability $(c-\epsilon)/(1-\epsilon)$. Multiplying by the required upper binomial tail gives [power .28650](split-cost.csv). This simultaneously minimizes the correct and maximizes the wrong probability within the budget. Even the zero-wrong event alone requires $\epsilon\le1-.95^{1/25000}$ to reach .95 power. Report selection is particularly fragile to accidental coincidences, vacuum misclassification and reference leakage. No laboratory data were taken. The mathematical attainment result is independent of this failed trial design.
