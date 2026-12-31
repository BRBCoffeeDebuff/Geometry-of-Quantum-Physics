# 59G · Sharp saving bound without an assumed law of grouping

[Reader](unusedport.md) · [Checks](unusedport-check.md) · [Literature and protocol](unusedport-protocol.md)

### Measurement and price

Start with the uniform aligned input on $m\ge2$ arms. A complete report from an efficient positive diagonal instrument has normalized conditional amplitude vector $v$, entries $v_i=\sqrt{x_i}$ with $\sum x_i=1$. The posterior has mean $1/m$ in each arm. Let $C=(E A-1)/(m-1)$ with $A=(\sum_i v_i)^2$. This is the mean relative pair coherence. Equality among the pairs is unnecessary for the bound. The reference probe reveals the path with probability $1-C$, otherwise leaving the input unchanged. For equal pair factors it gives exactly the same unconditional channel.

Write $B=\sum_i x_i^2$. Relative to that reference the saving in total expected squared share movement is
$$
S=(1-1/m)(1-C)-(EB-1/m)=E[1-B-(A-1)/m].
$$
This is dimensionless. It multiplies the common $H^2\log(n)/\pi$ in the leading action difference under the [exact recording and smooth schedule assumptions](jumpcost-proof.md). No signed action or detection time is being measured by the following optical experiment.

### Conditional recombination

For each report choose reference index $j$ with probability $x_j$. Pass that path untouched and project the other paths onto their equal superposition and its orthogonal complement. The probability in the orthogonal outputs is
$$
d_j=1-x_j-\frac{(\sum_{i\ne j} v_i)^2}{m-1}
=\frac1{m-1}\sum_{i<k,\ i,k\ne j}(v_i-v_k)^2 .
$$
Define $W=E\sum_j x_j d_j$. At constant pair factor $C$, a fixed reference gives $E d_j=(m-2)(1-C)/m$ for every $j$. This unweighted observation alone has no discriminatory power between instruments with identical mean output. The setting dependence of the joint statistic supplies the difference.

Direct expansion gives the identity
$$
\frac{m-1}{m}W-S
=\frac2m E\left[(\sum_i v_i)(\sum_i v_i^3)-1\right]
=\frac2m E\sum_{i<k} v_i v_k(v_i-v_k)^2\ge0.
$$
Hence $S\le(m-1)W/m$. Equality requires every report to have equal amplitudes on its positive support. The [list probes](shortlist-proof.md) meet it. For $m\ge3$, mixing a partial list with the full reveal or silence device at the same pair overlap fills the straight segment between their scores. At any interior $C$, the neighboring list sizes give the largest possible $S$ by 59D. Thus the upper bound at a specified **allowance** $W\le w$ is precisely the smaller of $(m-1)w/m$ and that largest saving. At $C=0,1$ the largest saving is zero. With two paths $W=0$ identically, so this test cannot identify whole-path outcomes.

### Zero score and failure cases

For $m\ge3$, $W=0$ forces the uniform vector or a vertex on each report. Indeed every coordinate with $x_j>0$ forces all other amplitudes to be equal. With two such coordinates a third index ties both equalities together. With just one such coordinate the state is a vertex. The mean shares and coherence then fix the probabilities. No exact regrouping premise is needed in this experiment. This identifies the conditional wave under calibration, without establishing a microscopic click mechanism.

Phase alignment matters for the price. With probability $1-C$ draw independent fair signs for all paths, otherwise apply no change. Report the signs. All shares stay uniform, so $W=(m-2)(1-C)/m$, but $S=(m-1)(1-C)/m$ for the **observed** mean coherence. This violates the bound for $C<1$. Concealing reports can also change the conditional state. In all cases a loss counted as darkness can defeat the test unless bounded.

For a fixed physical choice independent of the report, take $J$ uniformly random, retain the report and score $m x_J$ on an unused outcome and zero otherwise. Conditional expectation gives $W$ with no discarded trials. The range is now $[0,m]$. Using the report for an actual random switch keeps the range at $[0,1]$ when the optical state is held intact.
