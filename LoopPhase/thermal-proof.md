# 29G · An equilibrium identity and its two-sided error limit

[What to measure](thermal.md) · [Prior results](thermal-protocol.md) · [Solver](thermal.py)

The experimental simplification is that the same hidden state has different frequencies of occurrence in two preparations. We use that change of frequency to evaluate a nonlinear average without matching a calorimeter reading to an individual clock tick.

## 1. The thermal comparison

Let $P_c,P_w$ be the joint laws of physical energy $E\ge0$ and integer label $n\ge0$ in equilibrium at $\beta_c>\beta_w$, where $\beta=1/(k_BT)$ has inverse energy units. Define $\tau=\beta_c-\beta_w$ and independently fix a candidate energy $\epsilon>0$. Assume finite partition functions and the same density of states and label kernel. Then, as in [Shirts, Eq. (5)](thermal-protocol.md),

$$
dP_w=\frac{e^{\tau E}}{\mathbb E_c e^{\tau E}}dP_c.
$$

This classical probability relation suffices. It also applies to a quantum thermal state of a fixed H and any temperature-independent label effects $F_n$: for a discrete energy projector $P_E$ use weight $e^{-\beta E}\operatorname{Tr}(P_E F_n)$. An initial projective energy measurement leaves the ensemble unchanged. This joint law describes that sequential experiment even if H and the label effects need not commute. It is not an assertion of simultaneous unmeasured values.

Write $c_0,w_0$ for the nontrivial empty probabilities. Require $E=0$ on $n=0$. Then $\mathbb E_c e^{\tau E}=c_0/w_0$. For cold nonempty preparations define $Z=\tau(E-\epsilon n)$ and $m=\mathbb E_c[Z\mid n>0]$. We have

$$
B=\frac{c_0}{1-c_0}\,
\frac{\mathbb E_w[e^{-\tau\epsilon n}\mathbf 1_{n>0}]}{w_0}
=\mathbb E_c[e^Z\mid n>0],\qquad
m=\frac{\tau(\mathbb E_c E-\epsilon\mathbb E_c n)}{1-c_0}.
$$

The observed weight in the numerator is bounded by one even with infinitely many labels. Assume both cold means finite. Strict convexity gives $B\ge e^m$ with equality precisely for constant Z on the nonempty portion. Thus **$B=1$ and $m=0$ force $E=\epsilon n$ almost surely**, including the empty state. The converse is immediate. For a full-rank discrete Gibbs state every mismatched block has $\operatorname{Tr}(P_E F_n)=0$, forcing $F_nP_E=0$ there by positivity. Completeness gives the clock projections on the full thermal support. This last statement does not determine the post-measurement state or where energy is sent.

If the cold mean differs, equality leaves a common offset on the nonempty part. Without the empty premise one measures the ratio of the nonempty exponential moment to $\mathbb E_c[e^{\tau E}\mid n=0]$. At $\tau=0$ the test vanishes. Tiny contrasts are poorly conditioned. In the presence of finite exponential moments the excess above $e^m$ begins quadratically in $\tau$ at fixed cold preparation. All exponents are dimensionless.

## 2. The best lower limit for errors of either sign

Assume $m=0$ and let $p$ be a lower bound on $\Pr_c(|Z|\ge r\mid n>0)$, $r>0$. Put $b=\log(\sinh r/r)$ and $p_*=b/(r+b)$. Then $0<b<r$, and the smallest possible B for a real discrepancy of mean zero is

$$
F_r(p)=
\begin{cases}
p e^{-r}+(1-p)\exp(rp/(1-p)),&0\le p\le p_*,\\
p\cosh r+(1-p)e^b(1-b),&p_*\le p\le1 .
\end{cases}
$$

This is a joint two-tail calculation. The separate one-tail problem is covered by [Pinelis, Theorem 2.1](thermal-protocol.md).

**Proof.** For $0\le y\le b$ the tangent to the exponential is $L_y(z)=e^y(1+z-y)$. Outside $(-r,r)$ the smallest gap above this tangent occurs at $-r$ or $+r$ by monotonicity on either side of y. The difference of those gaps (positive endpoint minus negative) is $2(\sinh r-r e^y)\ge0$. Hence for **any** mean m,

$$
B\ge e^y(1-y+m)+p[e^{-r}-e^y(1-r-y)].
$$

The square bracket is strictly positive. For zero mean take $y=\min(b,rp/(1-p))$, using b at $p=1$. Direct substitution gives the formula. In the first branch use masses $p,1-p$ at $-r,rp/(1-p)$. In the second put mass $1-p$ at b and masses $(p\pm(1-p)b/r)/2$ at $\mp r$, respectively. Nonnegativity is exactly the branch condition. These distributions have mean zero, probability p outside the open interval and meet the lower limit. The limit increases strictly with p by the positive gap. ∎

The extremizers are realizable with a common positive density of states. Assign all nonempty preparations to one label with $\epsilon n\ge r/\tau$, let $E=\epsilon n+Z/\tau$ and include a zero state. Multiply cold probabilities by $e^{\beta_c E}$ to get the phase volumes. This uses arbitrary positive volumes, not a promise of integer degeneracies at prescribed parameters. The bound applies unchanged to a discrete quantum system. The exact cases establish optimality under the stated moment information. For a mean lower bound $m\ge-d$ the proof still gives $B\ge F_r(p)-d e^y$. This last relaxation need not be optimal.

## 3. Devices and failed premises

Use $\epsilon=1,\ \tau=\log 4,\ \beta_c=2\tau,\ \beta_w=\tau$. One empty state and 16 occupied microstates of energy one yield total cold weights $(1,1)$ and warm weights $(1,4)$. One empty state, two at energy .5 and 32 at energy 1.5 give cold weights $(1,.5,.5)$ and warm $(1,1,4)$. The clock groups both excited energies under label one. The mean energy within the cold active group is one for both models. This label is a coarse measurement. If it were already the exact generator frequency divided by a universal constant, the competing assignment would be excluded by premise.

* **Drop the mean.** Three empty states, eight at .5 and 64 at 1.5 yield $c_0=.5,w_0=.2$ but mean active cold energy $5/6$. Every nonempty energy differs from one.
* **Drop the empty reference.** Set $d=\log(1.25)/(2\tau)$. Give cold masses $.5,.25,.25$ to energies $d,.5-d,1.5-d$ with labels $0,1,1$. The cold overall mean is .5. The multiplier of active versus empty odds upon warming is $4(1.25)e^{-2\tau d}=4$. Both label histograms match the sharp device. The [simulation](thermal-data.csv) uses the corresponding positive phase volumes. A separate independent spectator of energies zero and .5 leaves the clock probabilities unchanged too, while adding .1 to the cold mean in the simulated example.
* **Drop stable labeling.** Treat one sixth of warm empty states as occupied in the sharp model. Its apparent empty probability becomes $1/6$, exactly counterfeiting the split. An initial trial flipping occupied labels toward empty moved the rate the wrong way. The retained control flips in the required direction.
* **Drop identification with the later report.** Return a random .5 or 1.5 after measuring a true one. The label score, the actual mean and even the reported mean survive. Reweighting the later report as though it were the Gibbs energy is invalid.
* **Continuous check.** Make the cold active energy uniform on $[.5,1.5]$. Its exact score is $\sinh(r)/r$ with $r=\tau/2$. [Quadrature](thermal-continuous.csv) refines from two through 64 nodes. The [independent moment programs](thermal-moment.csv) use grids $j r/k$ on $[-2r,2r]$, $k=12,48,192,768$. The two exact tail endpoints lie on every grid. Linear interpolation of the interior point preserves mass and mean and costs at most $e^r(r/k)^2/8$ by the interpolation remainder. At the finest spacing the largest gap was $1.165\times10^{-6}$, distinct from the $10^{-9}$ analytical and solver tolerance.

## 4. Binary instrument decisions

Take independent cold and warm bits per pair. Let A count 01 pairs, D count 10 pairs and $M=A+D$. Record 00 and 11 as well. The model gives

$$
s=\Pr(01\mid\text{bits differ})=\frac{4B}{1+4B}.
$$

Conditional on M the count A is binomial with parameters M and s. The count M has its own gate. The source and settings must remain independent between trials. Keep every run. Declare a fixed binary rule for missing, dark or repeated readouts in advance and publish their frequencies separately. The total change in s must be independently bounded by .002, including the error in temperature, label gain, missed and ambiguous readings. If that cannot be shown through a bypass, an independent thermometer and known labels, do not apply the thresholds. For instance, a dimensionless contrast error $\delta$ alone moves the sharp logistic probability by at most $|\delta|/4$. In the binary family with energies in $[0,2]$ and a true empty reference, changing the warm contrast alone changes the log odds by at most $2|\delta|$. Correlations from inadequate thermal reset also defeat the binomial counts.

* **Challenge sharp energy.** At the fixed step $s=.8$. For the split $s=5/6$. Take 17,352 pairs. Require $M\ge7674$. Reject the sharp model for upper tail probability $\Pr[\mathrm{Bin}(M,.802)\ge A]\le.005$. At the minimum M the cutoff is 6,245. This alone cannot attribute excess to energy fluctuations.
* **Exclude at least 50% wrong by half a unit.** Take $r=\log2,\ d=.05$. An independently established $m\ge-.05$ and the supporting-line bound give $B\ge1.06926124867$ for that error class. Take 393,432 new pairs and require $M\ge176404$. Reject the error class only if the mean gate below passes and $\Pr[\mathrm{Bin}(M,.8085000050209622)\le A]\le.0025$. At the minimum M the cutoff is 142,157. Exact values in [the design](thermal-cost.csv).
* **Mean gate for the second decision.** Pair two fresh cold preparations, measuring bounded calorimetry $0\le E_{\rm obs}/\epsilon\le2$ on one and n on the other. Score $\tau\epsilon(E_{\rm obs}/\epsilon-n)+.05 n$ in the stated units. Its ideal expectation is $(1-c_0)(m+.05)$. Allow total systematic bias .0025 in this score. With [505,768 pairs](thermal-mean.csv) require average at least .0125. For $m<-.05$ false acceptance is at most .0025 by one-sided Hoeffding, since the score range has length $3\log4-.05$ and the gap is .010. At the nominal fixed-step device the ideal average is .025 and the same bound controls false failure. A clipped meter with uncontrolled high-energy tails cannot supply this check.

The two declarations have total false-positive allowance .01 by addition. To reproduce power, the code uses the midpoint of the least favorable directional probabilities to choose a sufficient M by the binomial relative-entropy bound. For all M at least that large, the exact one-sided gate includes at least the rejection region of the midpoint test, with miss probability at most .02 at the planned alternative. At discordance probability at least .45 the chance of missing the M gate is at most .02. Also allowing .0025 for the second decision's mean gate gives at least .9575 power there and .96 in the first test. Other variants are diagnostics. The [800,000 simulated pairs per case](thermal-trials.csv) are independent draws from each model's canonical state list, with binomial standard errors reported separately. They are not observations of a physical detector.
