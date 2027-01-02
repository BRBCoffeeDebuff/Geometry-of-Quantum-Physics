# A two-event bound at the entrance

[Picture](onein.md) · [Prior calibration results](onein-protocol.md) · [Checks](onein-check.md)

## Hypotheses

Consider any number-preserving collector (including its unused outputs) with vacuum auxiliaries, independent of the input. Let $K$ count what reaches the observed port. After averaging over settings suppose every one-photon input has transmission $1/2$ and every two-photon input has $\Pr(K=2)\ge b$, with $0<b\le1/4$. Assume passive linear propagation on higher sectors. [48N](slotphase-proof.md) supplies sharp $b=3/16$ for arbitrary labels and $1/4$ for a common internal state using three independent equally spaced phase choices at each relevant link, $M\ge2$. No phase grid of increasing size is required for high occupations in this test.

Split that output equally with vacuum, then detect with identical independent efficiency $0<\eta\le1$ over the entire gate. All counts, rates and efficiencies here are dimensionless. With $q$ any click, $r$ both detectors and $P_1$ the **incident** probability of one,

$$P_1\ \ge\ \frac2\eta(q-Cr),\qquad C=\frac{2}{\eta b}-2.$$

If $b$ is sharp, this is the smallest penalty among affine bounds exact at vacuum and one. The coefficient on $q$ and intercept are forced. We make no claim to the whole feasible set at large $r$.

## Proof

The ordinary conditional probabilities given $K=l$ are

$$f_l=1-(1-\eta)^l,\qquad g_l=1-2(1-\eta/2)^l+(1-\eta)^l.$$

These follow by inclusion and exclusion for the two silent events. The two individual exclusive records have probabilities $(q-r)/2$ each, and neither has probability $1-q$. The total measurement commutes with number.

On an incident $n$ sector, $\mathbb E K=n/2$ by applying the one-body identity to each tensor marginal. For $n=0,1$ the asserted equality follows. For $n=2$ put $B=\Pr(K=2)$. Then $\Pr(K=1)=1-2B$, $q=\eta-\eta^2B$, $r=\eta^2 B/2$. The difference $q-Cr=\eta(1-B/b)$ proves the bound and sharpness. Mixtures of vacuum, singles and a minimizing pair remain tight.

Here is why a larger occupation cannot invalidate it. For $l\ge2$ the ratio $f_l/g_l$ is nonincreasing. In fact $g_l/f_l=2[1-(1-\eta/2)^l]/[1-(1-\eta)^l]-1$. The quotient of the two brackets is half the quotient of geometric sums. At each step the ratio of the appended terms is at least the preceding ratio of sums. For $\eta=1$ use the displayed formula directly. Also $g_l$ increases by event inclusion. Hence

$$\frac{f_l+\eta}{g_l}\le\frac{f_2+\eta}{g_2}=\frac6\eta-2<C.$$

So $f_l-Cg_l\le-\eta$ at two or above. This crude step by itself does **not** close the argument. At $n=3$ the mean alone permits probability $3/4$ at one and $1/4$ at three. The same monotonicity for $(f_l+3\eta)/g_l$ starting at three gives $f_l-Cg_l\le-3\eta$ for $l\ge3$, since

$$f_3-(8/\eta-2)g_3=\eta(-9+6\eta-\eta^2/2)\le-3\eta.$$

For every $n\ge3$ and $0\le l\le n$, combine these estimates in a straight line,

$$f_l-Cg_l\ \le\ \eta\frac{n-2l}{n-2}.$$

The right side is positive at zero, equals $\eta$ at one, is at least $-\eta$ at two, and never falls below $-3\eta$. Taking expectations gives zero. This proof uses no independence among the arrivals at the collected port and no high-order phase assumption.

## Necessity of the pair premise

A pair on adjacent times with antisymmetric temporal and internal factors gives $B=3/16$ for every mask. A pair in one time gives $1/4$. For the two mixtures in the picture, the outgoing laws for $(0,1,2)$ are both $(.35,.50,.15)$, since the means are .8 and both pair probabilities are .15 after mixing. Singles in the second mixture can occupy one basis slot. Thus even varying a scalar attenuation, scanning the phase and resolving **total** output number cannot settle which source was used. A common internal state would eliminate the first source but has to be established separately.

A classical random coherent wave with fixed or fluctuating intensity gives independent Poisson clicks conditional on the wave. If $x$ is the conditional click probability at one arm then $q=2\mathbb E x-\mathbb E x^2$, $r=\mathbb E x^2$, so $r\ge(q+r)^2/4$. This is the standard intensity comparator. The witness bounds a number weight under quantum measurement assumptions. It does not by itself exclude every classical source and detector model.
