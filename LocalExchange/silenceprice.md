# 91N · The price of staying silent

[Index](README.md) · [Prior work and test design](silenceprice-protocol.md) · [Program](silenceprice.py) · [Data](silenceprice-data.csv) · [Limits](silenceprice-limits.csv) · [Controls](silenceprice-random.csv) · [Power](silenceprice-power.csv) · [Replay](README.md#replay)

**How often can a reader be both prompt and right?** Compare a test of interference with a separate attempt to read the same signals. A reader can hide some difficulty by saying nothing. To see the trade, keep a record of every missed answer and every mistake.

With four equally likely signals and a 37.5% return averaged over two orthogonal reference settings, a reader that makes no mistakes must stay silent on at least half the trials. Force an answer every time and at least 6.69% must be wrong. Ignoring which reference settings were used gives only 16.67% and 1.82% respectively.

![A return gives different bounds for calibrated references and for an uncalibrated mixture](silenceprice.png)

This is an application of the [known geometric uncertainty relation and discrimination bounds](silenceprice-protocol.md). One extra calibration number tells us how much the test settings duplicate each other.

## The two measurements

Let $L$ have the $m$ unit signal vectors as its columns. The receiver gets just one such signal with equal prior probabilities. Use a single excitation in known modes and an apparatus initially uncorrelated with the label. Include all outcomes in three unconditional rates $c,e,f$ for correct, erroneous and blank, summing to one. A blank includes any missed deadline or ambiguous readout.

In the other arm, combine the same signals coherently with amplitudes $v_j$ of modulus $1/\sqrt m$. The return to the equal-sum port is $\|Lv\|^2/m$. Average over the reference settings and write
$$
 Q=\mathbb E vv^\dagger,\quad B=L^\dagger L/m,\quad R=\mathrm{tr}(QB),\quad
 \|Q\|\le r\le1,\qquad a=\frac1{mr}.
$$
Complex conjugate both matrices if needed to match the phase convention of [91M](phaseecho.md). For $k$ orthogonal reference vectors with equal weights $r=1/k$. Without calibration one can always use $r=1$. If $r=1/m$ then $Q=I/m$ and the test is insensitive.

The following bounds use the same signal Gram matrix in both arms.
$$
 \boxed{\displaystyle
 e\ \ge\left[\sqrt{(1-a)(R/r-f)_+}-\sqrt{a(1-R/r)}\right]_+^2.}
$$
In particular $e=0$ requires $f\ge (R-1/m)/(r-1/m)$ if $r>1/m$. At fixed $f$ the right side increases with $R$, so a lower bound on the return suffices. These are constraints on probabilities, not deterministic minimum counts in a finite batch.

### One angle calculation

An isometry can store the reader's answer in orthogonal flags. Equivalently stack the square roots of its measurement effects times $L$ in separate blocks. Stack those rows as conjugated vectors on the input index, divide by $\sqrt m$, and keep the row and flag as auxiliary coordinates. The resulting unit vector has reduced matrix $B$. A test of $E=Q/r$ on the input index has success $R/r$ and commutes with the answer flags. Blanks contribute at most $f$.

On the conclusive part let $\Pi$ project onto the input coordinate equal to the announced answer in each flag. The conditional probability of $\Pi$ is $c/(1-f)$. Every unit vector in its range gives probability $a$ for $E$ because the diagonal of $Q$ is constant. Let $b$ be the conditional probability of $E$. Then $b\ge(R/r-f)/(1-f)$.

Project the normalized conclusive vector onto the correct subspace and normalize again. The inner product of the two unit vectors is $\sqrt{c/(1-f)}$. Split it using $E+(I-E)$ and apply Cauchy–Schwarz to the square roots of the two effects. This gives
$$
 \sqrt{c/(1-f)}\le \sqrt{ab}+\sqrt{(1-a)(1-b)} .
$$
For $b>a$ the right side decreases with $b$. Taking the complementary squared length gives the displayed bound. If $c=0$ or $f=1$ it holds directly. This is the ordinary angle inequality. It does not require modeling the internal timing of the reader.

### Equality and a counterexample to overinterpreting it

For $1\le k<m$ take $P$ to project onto $k$ Fourier columns, $Q=P/k$, $a=k/m$. For $R\in[1/m,1/k]$ and $0\le f\le (R-1/m)/(1/k-1/m)$ take $e$ at the bound and $c=1-e-f$. Use the columns of
$$
 L=\begin{pmatrix}
 \sqrt c I+\sqrt{\frac{e}{a(1-a)}}(P-aI)\\
 \sqrt{f/a}\ P
 \end{pmatrix}.
$$
Read upper rows as labels and lower rows as blanks. Each column has the stated three probabilities because $P_{jj}=a$ and $\|(P-aI)|j\rangle\|^2=a(1-a)$. Projecting onto $P$ gives $R=r[f+(\sqrt{ac}+\sqrt{(1-a)e})^2]$ as required. This construction shows sharpness for those reference mixtures in the unrestricted mode problem. It need not obey the phase speed or intensity limit.

If the receiver is also given the label down a separate wire, it can report perfectly while the interferometer is unchanged. That breaks the shared-input assumption. The same mistake would arise by comparing many-copy classical waveform identification to single-excitation interference.

## Experimental comparison

At $m=4,r=.5$ and $c\ge e$, the angle inequality gives $R\le.25(1+f+2\sqrt{ce})$. For $c<e$ one needs care with this inversion. The linear test below then follows directly from $R\le.5$ and $f+2e>1$. For $c\ge e$, apply $2\sqrt{ce}\le .2c+5e$ to get in all cases
$$
 R-.2 f-1.2 e\le.30 .
$$
For example $f=.1875,e=.03125,c=.78125$ reaches equality at $R=.375$.

Use the [registered](silenceprice-protocol.md) fair random arm choice. In interference trials score one for a return, zero otherwise. In reading trials score zero for correct, $-.2$ for blank and $-1.2$ for a mistake. On the ideal tapping and counting apparatus a single excitation gives a single outcome with its calculated probability times efficiency, silence with remaining probability and no doubles, with intentionally blank modes counted separately then grouped with silence. Monitor recovery and gate limits, independent dark signals, spurious excitations and phase matching. Count multiple hits as nonreturn or blank. Independently bound the adverse mean effect of mismatched preparations, reference errors and readout by .004. Reject above a mean of .16532340 in 100000 independent trials, one-sided risk .005. This tests the specified common preparation and receiver, including absence of the side channel. It offers no test of quantum theory in isolation.

[Forecasts](silenceprice-power.csv) for the wire control with efficiency .93 gave power .9544 with simulation standard error .0012. At .90 none of 30000 runs rejected. A linear optical device driven by coherent waves gives the same ideal normalized port fractions. A rule for turning analog readings into individual decisions is extra physics.

For [91M](phaseecho.md), without extra reference calibration, an error-free device must miss at least one launch in 3000 in expectation. A compulsory answer gives only **.0833 forced mistakes per million** at the conservative return floor. This weak guarantee would be difficult to exploit. The [one-cycle bound](phasebudget.md) instead forces at least .8418% errors if every trial receives an answer.

Run **python3 -B LocalExchange/silenceprice.py** in the [pinned environment](README.md#replay), seed 91014. [Mode examples](silenceprice-data.csv) include five and seven labels. [600 additional trials](silenceprice-random.csv) check arbitrary amplitudes and reference mixtures against the formula with $10^{-8}$ tolerance. [Limits](silenceprice-limits.csv) separate always answering from never making a mistake.

**Decision.** Return probabilities constrain actual answers conditionally. The test says nothing about why one physical record appears, and it does not guarantee a single reader can achieve every deadline's best performance.
