# 27P · Solving the projection and trying to disprove it

[Short account](narrow.md) · [Metric theorem](narrow-proof.md) · [Test plan](narrow-protocol.md) · [Code](narrow.py) · [Plot](narrow_plot.py)

## A solution for every translate, without fitting a grid

Set the minimum width to one. Abbreviate the positive vacuum amplitude by $g=g_{1,0}$ and write $g_y=g_{1,y}$. The normalized odd combination of opposite real coherent pulses in these units is

$$
\psi_a(x)=\frac{g_{2a}(x)-g_{-2a}(x)}{\sqrt{2(1-e^{-2a^2})}}
=g(x)\frac{\sinh(ax)}{\sqrt{(e^{2a^2}-1)/2}},\quad a>0.
$$

Use $a=0$ for the limiting wave $xg(x)$, the first excitation. Set $v=|\psi_a|$ and $m(t)=E[v(Z+t)/g(Z+t)]$ for $Z$ standard normal. Since the product of the two Gaussian amplitudes is a shifted normal times a constant,

$$
\langle v,g_{2t}\rangle=e^{-t^2/2}m(t).
$$

For $a=0$, $m(t)=2\varphi(t)+t(2\Phi(t)-1)$ with standard normal density and CDF. For $a>0$, completing the square on the two half-lines gives

$$
m(t)=\frac{e^{at}(2\Phi(t+a)-1)-e^{-at}(2\Phi(t-a)-1)}
                {2\sqrt{\sinh(a^2)}} .
$$

The function is even and strictly increasing on the positive half-line by strict convexity after Gaussian averaging. The cusp in the absolute value gives

$$
m''(t)=a^2m(t)+2b_a\varphi(t),\quad b_a=a/\sqrt{(e^{2a^2}-1)/2},\quad b_0=1 .
$$

This follows by differentiating the display or adding the jump in first derivative at zero before convolution. In particular $m''/m$ strictly decreases for $t>0$ toward $a^2$.

Choose a positive $\beta$ solving

$$
m'(\beta)/m(\beta)=\beta\tanh(\beta^2).
$$

Such a root exists above $a$. For fixed $b$ consider
$W_b(t)=m'(t)\cosh(bt)-b\,m(t)\sinh(bt)$. Its derivative has the sign of $m''/m-b^2$. For $b=a>0$ it increases from zero. At $a=0$ the desired difference is positive at small $\beta>0$ since $m''(0)=m(0)$. For large $\beta$ the left side tends to $a$ (zero in the first-excitation limit) while the right side grows. At any positive root, $W_\beta(t)$ starts at zero and has a second zero at $t=\beta$. Its derivative changes sign at most once, from positive to negative, so $m(t)/\cosh(\beta t)$ is maximized exactly at $t=\pm\beta$.

Define

$$
p=C(g_{2\beta}+g_{-2\beta}),\quad C=\frac{e^{-\beta^2/2}m(\beta)}{1+e^{-2\beta^2}} .
$$

Then $\langle p,g_{2t}\rangle=2C e^{-(t^2+\beta^2)/2}\cosh(\beta t)$. The maximum result proves $\langle v-p,g_{2t}\rangle\le0$ for **all** translates, with equality at both generators of $p$. It follows that $v-p$ has nonpositive inner product with the cone and is orthogonal to $p$. This is sufficient for $p=\Pi v$. Uniqueness of the projection also forces uniqueness of the positive root above $a$ because distinct positive frequencies cannot give proportional hyperbolic cosines. The alternative density is $(2p-v)^2$. At $a=0$ the centers are $\pm1.75881129$ and both coefficients are 0.60931260.

For a narrower Gaussian $g_{s,0}$ with $s<1$, the projection is simply $\sqrt{2s/(1+s^2)}\,g$. The overlap with $g_y$ decays from this value as $\exp[-y^2/(4(1+s^2))]$, faster than $e^{-y^2/8}$ for the projected pulse. This verifies the same inequalities. At and above width one the input is fixed. [Width controls](narrow-squeeze.csv).

## The unconditional steering check

Let one preparation choose $|+a\rangle$ or $|-a\rangle$ with equal chances. Another prepares the normalized even or odd combinations with probabilities $(1+c)/2,(1-c)/2$, where $c=e^{-2a^2}$. These give the same density operator by expansion. The even amplitude is positive and belongs to the cone. The odd one changes. Write $P$ for the probability in $|X|\le0.5$, with no discarded runs.

| $a$ | Opposite pulses | Even/odd, ordinary law | Even/odd, alternative | Change |
|---:|---:|---:|---:|---:|
| 0.10 | 0.375948 | 0.375948 | 0.378847 | 0.002899 |
| 0.28 | 0.331506 | 0.331506 | 0.351784 | 0.020278 |
| 0.50 | 0.241730 | 0.241730 | 0.290223 | 0.048493 |
| 0.80 | 0.117802 | 0.117802 | 0.181552 | 0.063750 |

[All contributions and coefficients](narrow-model.csv). To see the physical issue take a joint pure state $(|0\rangle|+a\rangle+|1\rangle|-a\rangle)/\sqrt2$. Ordinary remote measurement in the label basis or the sum/difference basis, with the usual conditional preparations and tag weights, supplies precisely the two lists. If the local meter applies its rule to those preparations as it does to direct ones, the local histogram depends on the distant choice **before looking at a single remote outcome**. There are no timestamps or misses in this ideal map that might explain this change. One can assign a fixed identical readout time to every trial and it persists. No claim of a Bell-local model follows. We reject the rule under those operational premises. No-signalling alone would not imply those conditional preparations or weights for an unrelated theory.

## Numerical and instrument checks

The [solver](narrow.py) computes all integrals to absolute and relative targets $10^{-12}$ and tests normalization, orthogonality and mixture identities through $10^{-8}$. Integrals on the half-line use $[0,14]$. All relevant Gaussian centers are below three in magnitude, so even the tail of a shifted squared amplitude is below $10^{-27}$ beyond that cut for unit width. Direct finite-grid CDF integration up to 12 for the simulated target differs by $1.5\times10^{-9}$. [Curves](narrow-curves.csv).

A separate nonnegative least squares fit on $[-12,12]$ uses translates centered on $[-6,6]$, without either analytic support location as input. [Four refinements](narrow-grid.csv) give final $L^2$ errors 0.000458 on the first excitation and 0.000825 on the odd state at 0.28. Convergence need not be monotone because neither support point falls exactly on a grid. A [cyclic finite model](narrow-metric.csv) checks 496 distinct pairs of random complex inputs and an exact grid translation. These numerical checks do not replace the global proof. The first code draft missed a Gaussian factor in the odd input normalization. Its norm assertion failed. The normalized difference above was restored before generating any random records.

In a local illustration, use one prepared excitation in a known temporal mode and a phase-stable balanced homodyne readout. The field is measured in units of vacuum RMS. Keep every launch and count membership in the central band. Blanks, flag failures and saturation count outside. Require a separately validated total systematic allowance 0.005 in absolute probability on each side, covering loss, preparation impurity, invalid trials, clock overlap, gain and nonlinear response. Check a blocked source, coherent displacements, electronic linearity, phase, source timing and known attenuation. Even a small vacuum admixture alters this test. Under the usual model its central probability rises by about 0.352 times the admixture.

For $n$ independent launches reject the usual specified prediction for a fraction greater than $0.0308595958+0.005+\sqrt{\log100/(2n)}$. A sufficient count for 95% power against this one stipulated alternative at size 1% is $\lceil(\sqrt{\log100}+\sqrt{\log20})^2/(2G^2)\rceil=93$ with $G=0.3256231484-0.0308595958-0.010$. Such a small theoretical count reflects the alternative's huge effect. It ignores the much larger cost of establishing the premises. It is not a recommendation to run this experiment. Coherent calibration of a bounded width alone cannot verify them, and the mixture comparison has already disqualified this alternative under conventional steering.

[Simulated records](narrow-test.csv) use seed 271600, 100,000 launches per case. The ordinary first excitation uses a signed square root of a three-degree chi-square, the alternative uses inverse CDF sampling. There were 3,094 and 32,447 central readings respectively. Gaussian electronic noise of RMS 0.1 gave 3,449. The vacuum calibration gave 38,273. A broken meter reporting zero throughout $|X|<1.25$ gave 33,142 and would falsely reject. Only the first-excitation central comparison is primary. The other trials are controls. No data here establish or suggest actual signalling or a failure of the Born rule.
