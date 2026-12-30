# A bound valid for every distribution of coherent pulse strengths

[Reader guide](pulsebudget.md) · [Protocol](pulsebudget-protocol.md) · [Rational checker](pulsebudget_exact.py) · [Experiments](pulsebudget-check.md)

Assume each launch has a classical label independent of the later splitter setting. Even let the receivers know this label. Conditioned on it, require the [45S number laws and response](separate-proof.md) at normalized action $\mu\ge0$. Other aspects of the receiver, including shared memory, may depend on the label. For finite phase choices we require local quantum measurements and conditional independence of the memory from the optical probes as before. After conditioning, neither receiver learns the setting except via its local input. Assume no peak power limit. We use dimensionless probabilities $r$ (average full rate), $C$ (balanced doubles), and
$$
 m_c=\mathbb E\min(\mu,13)\le\mathbb E\mu .
$$

## Three uniform bounds

For independent continuous random phases the following inequalities hold.
$$
 \begin{aligned}
 1.235432009\, r-C &\le .656360412+.047274474\,m_c,\\
 r-C &\le .503910805+.038833265\,m_c .
 \end{aligned}
$$
For independent choices among 24 equally spaced phases per arm, with quantum readout, the second inequality holds with .504 in place of .503910805. The bounded mean concerns the incoming pulse. It need not be estimated by the two receivers.

**Consequences for continuous phases.** If $r=.8$ and $\mathbb E\mu\le3.8$, the infimum of $C$ lies in $[.152342194,.152342196)$. If $r$ is free, the supremum of $r-C$ is between .651477209 and .651477212. The same enclosures hold under just $m_c\le3.8$. The exact optimizers are undetermined.

## Proof of the upper lines

For a fixed strength $x=\mu$, put $F_i(x)=\Pr_{\mathrm{Poisson}(x)}(n\ge i)$ and $H_i(x)=F_i(x/2)$. By [45S](separate-proof.md) the maximum conditional $a r-C$ for $a\ge1$ is the maximum over pairs $i,j$ of
$$
 W_{ij}(x)=a[F_i(x)+F_j(x)]/2-H_i(x)H_j(x).
$$
For each line $L+Bx$ above, $L+13B\ge a$. The trivial bound $a r-C\le a$ handles all $x\ge13$ even with imperfect phase averaging. For $x\le13$ and the continuous input, threshold 11 suffices since $2^{11}e^{-13/2}>2$. This follows from the likelihood ratio cutoff at $k=1/a$. The same cutoff gives a bound for the continuous comparator used in the finite-phase case.

For $i>0$, $F_i'(x)=\Pr_x(n=i-1)$, so $|F_i'|,|F_i''|\le1$ by differentiating once more and taking negative-index masses as zero. The constant threshold $i=0$ has zero derivatives. Thus $|H_i'|\le1/2, |H_i''|\le1/4$ and $|W_{ij}''|\le a+1$. On a cell $[u,v]$ the interpolation error of each smooth function $W_{ij}(x)-Bx$ above its endpoint chord is at most $(a+1)(v-u)^2/8$. This follows by comparison with the parabola of second derivative $-(a+1)$ that vanishes at both endpoints. We do **not** differentiate the maximum of crossing curves.

For 24 phases add the following uniform correction over the cell from [45S](separate-proof.md#finite-independent-turns)
$$
 \delta(v)=\sqrt{2F_{24}(v)}+2\sqrt{2F_{24}(v/2)} .
$$
The Poisson tails are increasing. The proof only uses this correction for $a=1$. It allows arbitrary phase-sensitive detectors. A finite alphabet argument based on replacing every strength by its average would be invalid.

The [checker](pulsebudget_exact.py) bisects $[0,13]$ until the larger endpoint bound over all 78 pairs, plus the interpolation error and applicable correction, is at most $L$. It bounds $e^{-x}$ by its alternating Taylor sums through 80 and 81, whose remaining term magnitudes decrease for these $x$. It rounds probability intervals outward at $10^{-15}$, multiplies nonnegative endpoints in the appropriate direction and rounds square roots upward with the integer square root. All acceptance decisions use integers and rational numbers. [Results](pulsebudget-proofcells.csv) cover the three continua with 184, 225 and 127 accepted cells. Averaging the proved inequality $a r-C\le L+B\min(x,13)$ over the labels finishes the proof.

## Matching examples and failures

Use two strengths $x<3.8<y$, choosing $y$ with probability $(3.8-x)/(y-x)$. Use thresholds $(i,3)$ at $x$, $(3,3)$ at $y$, randomizing the two station roles.

* For $i=2,x=3.68684733,y=4.38553155$ the rational calculation gives $r>.8,C<.152342196$. Disable both stations independently of the setting with a common coin on a fraction $1-.8/r$ to reach exactly .8 and reduce $C$. Both stations stay silent on vacuum. The certified interval therefore holds even with perfect darkness imposed on this optimum. The [fixed-pulse minimum](separate-vertices.csv) was greater than .15562475. Substitution of only the mean in that formula is false.
* For $i=0,x=2.09446259,y=4.18864201$ the score exceeds .651477209. This second example does click on vacuum. Its result concerns the unrestricted score. Do not assign its sharpness to a test requiring a quiet idle arm.
* For a rare flash of strength $y$ among vacuum launches with probability $3.8/y$ and zero doubles on vacuum, $r\le.5+.5(3.8/y)$ since a vacuum launch permits at most one expected click in that case. This schedule cannot maintain .8 in the rare limit. If clicks on vacuum are allowed, demanding low **overall** doubles still gives $r\le.5+.5(3.8/y)+C/2$ since on vacuum the two full responses and balanced responses use the same inputs.
* With no constraint even on $m_c$, take strength $x\to\infty$ with both thresholds $\lceil3x/4\rceil$. By concentration of a Poisson variable about its mean the full rates tend to one and the balanced rates to zero. A shared disabling coin brings the full mean down to .8. No positive universal coincidence floor survives for this selected statistic. Such bright pulses are readily distinguishable by other tests.
