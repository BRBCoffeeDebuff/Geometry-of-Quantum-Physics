# 35G · One real generating-function value controls complex coherences

[Physical reading](floor.md) · [Prior work and frozen settings](floor-protocol.md)

## Scope

Assume the same integer-valued total number $N$ on calibration and test inputs in distribution, with known mean $L\in\{1,2,\ldots\}$. Take a passive rotation with a common single-particle overlap $s$ on every occupied input, with $|s|<1$. The [beam-splitter derivation](weak-proof.md) gives $G=\mathbb E s^N$. An independent calibration diverts with probability $1-r$, $0<r<1$, so the dark probability is $q=\mathbb E r^N$. This assumes loss and false events have been accounted for. It places no upper cutoff or variance bound on $N$.

The minimum is $r^L$, attained only at fixed $N=L$ by strict convexity. This step is prior work. Write $\epsilon=q-r^L$. A bound for the whole matrix follows by applying the next result entry by entry. Identical columns have trivial overlap one.

## An elementary complex bound

For any $|s|<1$,

$$
 |G-s^L|\le
 \frac{|1-s|^2}{(1-r)^2}
 \max\left\{1,\left(\frac{|s|}{r}\right)^{L-1}\frac{1-r}{1-|s|}\right\}\epsilon . \tag{1}
$$

When $r=|s|$ the coefficient is best possible, including for complex $s$. Equal mass at $L-1$ and $L+1$ attains it. The usual convention $0^0=1$ applies when evaluating powers at zero.

Draw the straight line through the function $z^n$ at $L-1,L$ and subtract it. The expectation of the line is $z^L$. The remainder divided by $(1-z)^2$ is a polynomial with nonnegative coefficients,

$$
 \begin{cases}
 \sum_{k=n}^{L-2}(k-n+1)z^k,& n<L-1,\\
 0,& n=L-1,L,\\
 \sum_{k=L-1}^{n-2}(n-1-k)z^k,& n>L.
 \end{cases}
$$

This is just summation of its second differences. For $|s|\le r$ take absolute values term by term. For $|s|>r$ the low-index case costs at most $(|s|/r)^{L-1}$. For the upper case start a geometric weight proportional to $r^k$ on indices $k\ge L-1$. Tilting it by the decreasing weights $(n-1-k)_+$ cannot increase the average of the increasing sequence $(|s|/r)^k$. This follows by the sign of the product of their differences on two independent indices. The original average is exactly the second expression inside the maximum. Taking expectations proves (1). The two neighboring counts have just the single nonzero polynomial term $z^{L-1}$ in the upper count, giving the claimed equality.

For the weak-transfer family take $r_L=1-B/L+O(L^{-2})$ with $B>0$ and fixed labels. For any distinct pair $s_L=1+b/L+O(L^{-2})$ with $\operatorname{Re}b<0$. All coefficients in (1) stay bounded, since the ratio to power $L-1$ tends to $\exp(B+\operatorname{Re}b)$. If $\epsilon_L\to0$ then $G_L\to e^b$ for each pair, hence uniformly on any **fixed finite** list. Conversely matching even one real nonzero vacuum-to-outer comparison in this limit forces $\epsilon_L\to0$ by exchanging the two real bases in (1). No claim of a uniform rate over growing or nearly degenerate families is required.

## The preselected comparison

Take $A=1/4$, $L=64$, $a=\sqrt{255/256}$, $s=(509+i\sqrt3)/512$ and $r=|s|$. The conditional six-pair score at number $n$ and its mean are

$$
 P_n=\frac12+\frac{a^n+\operatorname{Im}s^n}{4},\qquad P=\mathbb E P_N .
$$

The real spoke satisfies $\mathbb E a^N\ge a^{64}$. With $C=|1-s|^2/(1-r)^2\simeq1.335957$, (1) yields

$$
 P\ge P_{64}-C(q-r^{64})/4.
$$

Thus $P>.75$ whenever $q<r^{64}+4(P_{64}-.75)/C\simeq .70974398594$. The [trial design](floor-test.csv) tests this sufficient bound against $q=r^{64}$, with midpoint $h$ and $n=\lceil\log(100)/(2(h-r^{64}-.001)^2)\rceil$. This uses a one-sample directional Hoeffding inequality. The conclusion predicts what the calibrated passive model must do. Measuring the actual six-pair score in a different apparatus needs its own uncertainty budget.

## A sharp threshold for this specific score

**Exploratory follow-up.** An [independent optimization](floor-lp.csv) suggested a supporting plane through counts 0, 108, 109. The following argument certifies the result for unbounded counts. Define $\mu,\beta$ by equality at $n=108,109$ in

$$
 r^n\ \ge\ 1+\mu n+\beta(P_n-3/4). \tag{2}
$$

Equality at zero is automatic. The [integer arithmetic certificate](floor_certificate.py) with [interval endpoints](floor-certificate.csv) proves $\mu\simeq-.00434697$, $\beta\simeq-4.84835$, and a strictly positive slack above $.000003$ at all other integers below 1,100. It encloses the square roots by scaled integer square roots, propagates the real and imaginary powers by interval operations rounded outwards at scale $10^{42}$, and solves the two equations enclosing their nonzero determinant. For $n\ge1100$ the right side is bounded by $1+1100\mu-.75\beta<0$, using $P_n\ge0$. Thus no truncation assumption appears.

For $P\le.75$, averaging (2) gives $q\ge q_*=1+64\mu$. Solve for weights on 0, 108, 109 with mean 64 and score .75. The same certificate proves all three are strictly positive, approximately .40779135, .55074240 and .04146624. These attain $q_*$, with

$$
 .721793754178 < q_* < .721793754179 .
$$

The supporting inequality also allows uncertainty in the mean. For an upper bound $L_+$ on the true mean at the **fixed optical settings**, $P\le.75$ implies $q\ge1+\mu L_+$. For a lower bound $P>.75+\delta$ instead use $q<1+\mu L_++\beta\delta$. Any uncertainty in $r,a,s$ must be propagated as well. For example a base error at most $\xi$ in the closed unit disk changes any expected power by at most $L_+\xi$ by telescoping. Use the sum of the two test-base errors times $L_+/4$ on $P$. A nominal optical parameter cannot be substituted for a calibrated one.

## Negative controls and reproducibility

Set $m=r^{64}$. Weight zero by $m/(1+m)$ and 128 by $1/(1+m)$. The same dark probability $m$ results with a larger mean and $P=.74665$. Even at exact mean, change all the outer rotations to the **same** phase. The calibration remains intact while the cyclic imaginary part vanishes, so $P=(2+a^{64})/4<.75$. This breaks the specified path coupling. The [phase-forgotten input](weak.md) preserves all calibration and path predictions while hiding the phase on the tap. None of these is a counterexample under the full premises.

[Code](floor.py) · [Sources and controls](floor-data.csv) · [Propagation](floor-propagate.csv) · [Two-count cases](floor-pairs.csv) · [Scaling](floor-asymptotic.csv) · [Figure](floor_plot.py)

Direct normalized creation amplitudes agree within $10^{-10}$ with the independent generating functions for the selected numbers. A linear fractional program rescales probability weights by the dark excess, optimizes the component along the neighboring-count error, and finds the sharp pair constant to $10^{-9}$ at five cutoffs. The three-count threshold uses a separate linear program followed by the integer proof. Two-count sweeps check every lower count and higher counts through 512, saving every fourth higher count for the plot. The Poisson table truncates at 299, well beyond its mean of 64. No random samples enter these tables.
