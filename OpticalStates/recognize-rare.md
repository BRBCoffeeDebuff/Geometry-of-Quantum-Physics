# 39U · What happens when false alarms become very rare?

[Reader](recognize.md) · [States and notation](recognize-proof.md) · [Resource screen](recognize-cost.md) · [Controls](recognize-rare.csv)

Demanding fewer false alarms drives the number of recognized photons down too. The useful comparison is the multiplier of $d\log(1/d)$. Even the leading multiplier depends on **which** resources we limit. The following limits hold with the mode, weight and a positive coupling strength fixed. They are not estimates of absolute error at an ordinary laboratory rate.

## 1. All measurements on one fixed Gaussian pointer

Write $L=\log(1/d)$, $a_0=\log(1/q)>0$. For the states in [§3](recognize-proof.md#3-the-state-that-a-position-reading-discards),
$$
\lim_{d\downarrow0}\frac{p_*(d)}{dL}
=\frac{4b}{w a_0}.
$$
For comparison, position gives $2\eta$, level alone gives $2b/(w a_0)$ and exact quadrature gives $2b$. These follow from the formulas there and $\varphi(h)/\Pr(Z>h)\sim h$ with $h_d^2\sim2L$. In the worked example the four constants for level, position, best pointer and sharp quadrature are about 0.7325, 1.3115, 1.4650 and 1.5469.

**Upper bound.** Set $M=\sqrt\rho F\sqrt\rho$, so $0\le M\le\rho$ and $\operatorname{tr}M\le d$. The success probability equals $(1-b)\operatorname{tr}M+(b/w)\operatorname{tr}(X^2 M)$. As forms $X^2\le4N+2$ with $N=a^\dagger a$, by nonnegativity of the conjugate quadrature square. Since $\rho$ has a geometric tail all these traces are finite. At $n=\lceil L/a_0\rceil$,
$$
\operatorname{tr}(NM)\le nd+\operatorname{tr}[(N-n)_+\rho]
=nd+\frac{q^{n+1}}{1-q}\le d[n+q/(1-q)].
$$
This proves the limiting upper bound including any measurement chosen as a function of $d$.

**Lower bound.** Take $m=\lfloor(L+\log(1-q))/a_0\rfloor$ and $k=\lfloor\sqrt m\rfloor$ for sufficiently small $d$. Form a unit vector $u$ with equal positive components on $m,m-2,\ldots,m-2(k-1)$. Every selected level has $p_j\ge d$, so $F=d|\rho^{-1/2}u\rangle\langle\rho^{-1/2}u|$ is a valid finite-rank effect. Then $M=d|u\rangle\langle u|$ exactly. The diagonal part of $\langle X^2\rangle_u$ gives $2m+O(k)$. The two neighboring bands contribute $2m(1-1/k)+O(k)$. Since $k\to\infty$ and $k/m\to0$, their sum is asymptotic to $4m$. This gives the matching coefficient without interchanging limits in a numerical truncation.

For $x=1/w$ we have $a_0=2\operatorname{atanh}x$ and $x<\operatorname{atanh}x<x/(1-x^2)$. Thus at **every** finite nonzero variance ratio and $b>0$ the general readout has a strictly higher leading coefficient than position, and a strictly lower one than complete quadrature access.

## 2. Counterexample with the same average field budget

The exact quadrature comparison still bounds any independent pointer preparation and auxiliary measurement coupled only through this $X_c$. A hidden classical quadrature can simulate the output. But the sharper fixed-pointer multiplier need not survive if only the mean is fixed.

Give the apparatus an independent classical setting $j=1,2,\ldots$ with probability $2^{-j}$. At setting $j$ prepare a pure Gaussian with position variance $2/j$ and momentum variance $j/8$. The unconditional mean outgoing blank energy is $42\sum j2^{-j}/8=10.5$. This distribution of preparations is fixed once, for all $d$.

For small $d$, use position tails only when $j=\lfloor\sqrt L\rfloor$, of probability $p=2^{-j}$. Always report no on every other trial. In the active setting allow false-alarm rate $d/p$. Count every trial. The total false-alarm probability is exactly $d$, and power is
$$
p\,T\left(d/p,\frac{bV}{V+2/j}\right)\sim 2b\,d L ,
$$
since $\log(p/d)=L-o(L)$ and $2/j\to0$. This attains the ideal leading coefficient under the mean field budget. It does not reach a finite-budget exact quadrature measurement. The same construction works at any positive mean budget by multiplying the momentum variances by a common positive factor and reducing position variances reciprocally.

**What was added?** Access to the preparation label and no peak limit on mean energy by setting. A separate cap on each setting changes this conclusion for centered minimum-uncertainty Gaussian lotteries. Every weaker pointer output can be simulated from the strongest setting by rescaling the position to unit input variance, attenuating the displacement with a beam splitter and adding vacuum. This gives the strongest allowed fixed Gaussian measurement as an upper bound on the whole flagged Gaussian lottery. A cap of 10.5 per setting restores the first section's optimum, achieved without a flag. This comparison gives no general theorem for all non-Gaussian peak-limited preparations.

The [table](recognize-rare.csv) reports normalized probabilities, the explicit finite block witness, the analytic upper bound and two controls. The column fixed_flags uses the countable distribution just described. The column randomized changes the distribution itself with $d$, using active probability $1/L$ and inactive energy $10.5/(2L)$, allocating the remainder to the active setting. At $10^{-4}$ this second strategy underperforms plain position detection. At $10^{-80}$ its normalized score exceeds the fixed pointer upper bound. Such rates illustrate a mathematical limit only. The arithmetic deliberately keeps missed trials. Dropping them would change both probabilities.
