# 27Q · Finite precision, two unknown mixtures and an all-launch check

[Reader](intersect.md) · [Proof](intersect-proof.md) · [Frozen comparison](intersect-protocol.md) · [Solver and certificate](intersect.py) · [Plot script](intersect_plot.py)

## Nine bins and two inequalities

Use the normalized first excitation $T(x)=xg_0(x)$ in vacuum RMS units. Set $a=0.28$ and define the two unnormalized pairs by

$$
u_0=g_{2a},\quad v_0=g_{-2a},\qquad
u_1=u_0+g_4,\quad v_1=v_0+g_4 .
$$

Write $U_i,V_i,S_i$ for the reference laws with densities given by the normalized squares of $u_i,v_i,u_i+v_i$. The positive-sum conclusion of [the proof](intersect-proof.md#1-the-positive-sums-cost-no-new-calibration-laws) supplies these under exact metric and pulse premises. Alternatively require independent calibration of those six reference laws, budgeting any errors below. The unknown law $F$ belongs to the common difference. Suppose some $p_i,w_i$ between zero and one satisfy, in total variation,

$$
\left\|p_iU_i+(1-p_i)V_i-(1-w_i)S_i-w_i F\right\|\le \delta=0.001 .
$$

These inequalities need only hold for the following bins, in increasing order. The cuts are $-1.5,-1,-0.5,0.5,1,1.5,2,3$. Include both endpoints of the central bin and use a fixed adjacent bin for other boundary atoms. The two tails are retained. Invalid flags can be mapped to the last bin with zero central indicator only if their contribution and any deviation from the references are covered in the quoted budgets. A full record test should retain those flags separately.

| Score | 1 | 2 | 3 | 4, central | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $l_0$ | .777 | .201 | 0 | .777 | 0 | .762 | .577 | 0 | .777 |
| $l_1$ | −.777 | −.201 | 0 | .223 | 0 | −.762 | −.577 | 0 | −.777 |

The two score rows add to the central indicator. Write $\operatorname{osc}(l)=\max l-\min l$. The [rational certificate](intersect-certificate.csv) establishes for both rows

$$
\max(l_i U_i,l_i V_i)+\delta\,\operatorname{osc}(l_i)<l_i S_i.
$$

Each score uses only the corresponding pair. Since a total variation error $\delta$ can change the mean by at most $\delta\,\operatorname{osc}(l_i)$, we obtain $(1-w_i)l_i S_i+w_i l_i F<l_i S_i$. Thus $w_i>0$ and $l_i F<l_i S_i$, without dividing by any guessed branch rate. Adding gives

$$
F([-0.5,0.5])<l_0 S_0+l_1 S_1<0.071865 .
$$

The two rows were found by a dual linear search on nominal theory, then simplified to thousandths. The check uses only the displayed numbers. Each product $g_jg_k$ is an ordinary unit-variance Gaussian with mean $(j+k)/2$ times $e^{-(j-k)^2/8}$. The code brackets the exponential by adjacent Taylor polynomials through degrees 40 and 41, and brackets the Gaussian integral by integrating adjacent polynomials of degrees 100 and 101 in $x^2/2$. Taylor's theorem fixes the remainder signs. Machin's formula and alternating rational bounds on arctangent give the normalizing factor. All four strict inequalities have slack exceeding $0.000006$ after accounting for the 0.001 tolerance. The CSV prints decimal summaries. The assertions compare exact fractions.

Let $q$ be that central probability for $F$. Coarsening to this band and its complement cannot decrease affinity by Cauchy–Schwarz. By the metric bound the probability for $T$ is at most

$$
\sin^2\!\left(\min\{\pi/2,\arcsin\sqrt q+\arccos t\}\right),
\qquad t^2=a^2/\sinh(a^2).
$$

This overlap is fixed by the input vectors. By the power series, $\sinh z/z\le 1/(1-z^2/6)$ for $0\le z<\sqrt6$, so $\sqrt{1-t^2}\le a^2/\sqrt6<0.0321$. Evaluate the increasing bound at $q=0.071865$. Using $\sqrt q<0.2681$ and $\sqrt{1-q}<0.964$ at that endpoint gives an upper bound $(0.2681+0.0321\cdot0.964)^2<0.09$. The distance comparison with $T$ is exact in this calculation. An uncertain input ray or a slack in the angle inequality requires a further allowance.

## Separate optimization and conditioning

For independent numerical checks let $x_i=1/w_i$, $y_i=p_i/w_i$. Then $x_i\ge1$, $0\le y_i\le x_i$ and

$$
F=S_i+B_i(x_i,y_i)^T+e_i,\quad
B_i=[V_i-S_i,\ U_i-V_i],\quad
\|e_i\|_{\rm TV}\le\delta x_i .
$$

The vector $F$ is a probability vector. Absolute-value slack variables make these linear constraints. If the distance from $S_i$ to the first segment is at most $\delta$, a zero $w_i$ is possible and the corresponding comparison is dropped. The distance is computed from the breakpoints of a sum of absolute values. A second check solves the noiseless four-column system. The code uses a pseudoinverse $G$ of $[B_0,-B_1]$ in the full-rank cases. Relative to the known feasible ordinary solution, the four coefficients change by $G(e_1-e_0)$. For the sum $X=x_0+x_1$ this gives

$$
X\le X_{\rm ideal}+\delta X\operatorname{osc}(G_1+G_3)
$$

using one-based row numbering. For a score $h$ put $\gamma=h B_0 G_{1:2}$ with the first two rows. Its mean changes by $(h-\gamma)e_0+\gamma e_1$. Therefore the larger of the two score oscillations times $\delta X$ is a conservative error bound. If a zero branch cannot be excluded by the corresponding row bound or the denominator fails, the check returns the trivial bound. It is looser than the nine-bin certificate and helps locate poorly conditioned cases.

[All resolutions and alternatives](intersect-limits.csv) · [Nominal branch frequencies](intersect-weights.csv). For signed bins of width 0.125 to ±6 with both tails, the primary upper bounds for the first excitation are as follows. Linear programming here bounds the larger class constrained only by histogram agreement and then uses the two-event angle inequality. No claim is made that every endpoint extends to a global readout.

| Allowed mismatch | Same pair twice | Second pair with shared peak |
|---|---:|---:|
| 0 | 0.36196 | 0.04024 |
| 0.0001 | 0.36206 | 0.04546 |
| 0.001 | 0.36298 | 0.08791 |
| 0.005 | 0.36706 | 0.22728 |

At mismatch 0.001 the held-out background centers 1, 2 and 6 give 0.3630, 0.2346 and 0.0791. At fixed center 4 the held-out strengths 0.1, 0.5 and 0.8 give 0.2714, 0.0882 and 0.1600. A weaker pulse improves overlap with the first excitation but makes the difference branch increasingly rare. The first pair at the primary strength has $w=0.0725625$ and the second $w=0.0315194$ as consequences of the exact comparison. These are simulation inputs for the ordinary joint model only. They are unnecessary in the certificate.

## Simulated unconditional counts

Compare an isolated binary label measured in its original or balanced basis with the local meter fixed. Log label, local record, timing and failures on every launch. The tag frequencies must be estimated without postselection. [Complete binned counts](intersect-data.csv) · [Test](intersect-test.csv). The simulation uses known Hilbert rays, one ideal common time, no missing events, and ordinary joint weights in both models. In the broken control only the difference ray follows the 27P alternative. All other inputs are fixed by that rule. The code directly integrates the continuous functions as an independent check of the Gaussian products and uses multinomial counts from the joint laws. Tolerance $10^{-8}$, seed 271700.

For each pair compare the unconditional central rate after the balanced setting minus the original one. With $n=200000$ independent trials per setting, one-sided Hoeffding on the difference, Bonferroni over two pairs and adverse error $b=0.001$ per rate give a 99% rejection threshold $2b+\sqrt{\log(200)/n}=0.007147$. Require one difference above threshold to challenge unconditional equality. For the first pair the alternative predicts $D=0.0202781$, giving a sufficient count $\lceil(\sqrt{\log200}+\sqrt{\log20})^2/(D-4b)^2\rceil=61372$ per setting for 95% power. The second would require 703,383 for that guarantee.

| Pair | Model | Original central count | Balanced central count | Difference |
|---|---|---:|---:|---:|
| Original | Conventional | 66,175 | 66,461 | 0.001430 |
| Shared peak | Conventional | 30,212 | 30,005 | −0.001035 |
| Original | Reflected alternative | 66,438 | 70,751 | 0.021565 |
| Shared peak | Reflected alternative | 30,170 | 31,817 | 0.008235 |

These synthetic differences are an audit of the already rejected alternative. For a real anomaly check setting leakage, gain, mode changes, herald timing, all invalid and late records, and independent state preparation before any physical interpretation. Do not remove trials based on the other station. A null central result is insufficient to establish the nine-bin condition.

**Cost of checking the premise.** As a conservative illustration with no other calibration uncertainty, take four empirical nine-bin marginal histograms. By Hoeffding over all $2^9$ subsets and a union bound over four histograms, $n\ge\lceil\log(4\cdot2^9/0.01)/(2\cdot0.00025^2)\rceil=97,838,314$ per histogram suffices for simultaneous errors at most 0.00025 with 99% coverage. If each observed pair differs by at most 0.0005, the corresponding population mismatch is then at most 0.001. This is a coverage calculation, not the probability of passing. Identifying the conditional rays and matching them to the reference responses still requires independent tests. A detector with a hidden preparation label or a different response on missed trials escapes this inference.
