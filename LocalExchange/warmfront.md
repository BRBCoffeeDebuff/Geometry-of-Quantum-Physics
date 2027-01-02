# 85F · One photon spread over a warm detector

[Index](README.md) · [Prior work and test design](warmfront-protocol.md) · [Program](warmfront.py) · [Data](warmfront-data.csv) · [Splitter](warmfront-checks.csv) · [Pairs](warmfront-pairs.csv) · [Clicks](warmfront-clicks.csv) · [Trials](warmfront-trials.csv) · [Replay](README.md#replay)

Spread one photon across 64 paths with a fixed phase pattern. Or send it along one randomly chosen path. Each path gets the same average light in the two preparations. In a uniform warm background **even the full list of counts made separately on the paths has the same law**. A receiver that first brings the fixed pattern back into one output can do much better.

At the noise and loss below, the maximum difference between alarm probabilities on light and blank trials is **38.4 percentage points** for the known pattern and **5.32 points** for the random path. Local counts alone achieve at most the latter on either input. This is ordinary interference with a number-state input. The photon can have a definite relative phase pattern even though its mean electric field is zero.

![Best contrast for a known mode, blocks of four and separate path counts, with bounds for partial coherence](warmfront.png)

## Preparation and the comparison

There are $n$ orthogonal modes at the same frequency. A blank is vacuum on every input. The signal is exactly one photon, with density matrix $G$ on the one-photon space, $G\ge0,\operatorname{tr}G=1$. No idler or path label is available. Each receiver mode is
$b_j=\sqrt\eta\,a_j+\sqrt{1-\eta}\,e_j$
with identical $0<\eta<1$, independent thermal bath modes and unused outputs traced out. The blank return has independent geometric counts with mean $\mu=(1-\eta)\langle e_j^\dagger e_j\rangle>0$. Take $\eta=.60,\mu=.25$ unless specified. Counts are per mode per gate. The signal adds $\eta$ photons on average over all returned modes in both cases.

The [prior illumination solution](warmfront-protocol.md), especially Shapiro Eq. (22), contains the required channel. Its idler blocks are images of single-photon matrix units. The following argument isolates the signal-only implication. The input is already quantized. [85D](warmkick.md) analyzed a classical lottery over local unitaries on a preexisting spin array. Replacing the lottery by a coherent incident wave changes that premise.

## A purity law for the best pair of alarm rates

Identical thermal baths are invariant under passive mode rotations. Rotating the returned modes to diagonalize $G$ is therefore equivalent to rotating the incident state before loss. Let the eigenvalues be $\lambda_j$. In this basis the input is a random choice of a single occupied mode. For one mode the count generating functions for vacuum and one incident photon are

$$
 P_0(z)=\frac1{1+\mu(1-z)},\qquad
 P_1(z)=P_0(z)-\eta(1-z)P_0(z)^2 .
$$

For instance expand $z^{b^\dagger b}$ as the normally ordered exponential of $-(1-z)b^\dagger b$. At order $k$ only zero or one signal annihilator can contribute. The factorial moments are $k!\mu^k+k^2\eta(k-1)!\mu^{k-1}$ for $k\ge1$, using the thermal moments for the rest. Summing first near one and continuing gives the formulas. Both returns are diagonal. Dividing coefficients and mixing over the occupied mode gives the exact count likelihood relative to a blank,

$$
 L(K)=1+\frac{\eta}{v}\sum_j\lambda_j(K_j-\mu),\qquad v=\mu(1+\mu).
$$

A mode sorter followed by number measurements attains every optimal likelihood test. Accept $L>1$ for maximum contrast, or the largest values first at fixed false-alarm probability, with ties randomized as necessary. No collective readout of this one return can improve on the full eigenbasis counts since the two states commute. Site counts without sorting instead use $G_{jj}$ in place of the eigenvalues. Indeed local counting ignores the independent phase rotations of each path, which dephase the input in that basis by covariance.

Write $P=\operatorname{tr}G^2$, $Z=\sum_j\lambda_j(K_j-\mu)$ and $D$ for optimal event difference. Then

$$
 \boxed{\quad \frac{\eta\sqrt{P}}{2\sqrt v\sqrt{9+1/v}}
 \le D=\frac{\eta}{2v}E_0|Z|\le
 \min\left(1,\frac{\eta\sqrt{P}}{2\sqrt v}\right).\quad}
$$

The likelihood variance is exactly $\eta^2P/v$. Independence gives $E_0 Z^2=vP$ and
$E_0 Z^4=3v^2P^2+v(1+6v)\sum_j\lambda_j^4\le(9+1/v)v^2P^2$
by differentiating $\log P_0(e^t)$ four times. Cauchy–Schwarz gives the upper bound and Hölder gives $E|Z|\ge(EZ^2)^{3/2}/\sqrt{EZ^4}$. At fixed positive background and transmission the contrast vanishes **exactly when purity vanishes** along the sequence. Purity alone need not determine the finite contrast. At $\mu=0$ a nonempty output reveals survival with probability $\eta$ at any rank. Zero transmission always erases the signal.

## Worked examples and reproducible checks

An equal-amplitude wave with known phases has rank one. Randomizing the relative phases independently gives $G=I/n$. Keeping coherence in blocks of $b$ sites, with independent phases between blocks and $b\mid n$, gives $m=n/b$ equally occupied modes. Recombining a pure wave only within those blocks and then counting also yields the same count law in the concentrated ports. The sum $K$ over the $m$ active output modes has a negative binomial blank law and the test is $K>m\mu$. At $m=64$ that means at least 17 counts, giving .43363 on blanks and .48686 on pulses. At $m=1$ it means any count, giving .20 and .584. These are different thresholds. The quoted difference maximizes contrast, with no fixed small false-alarm budget.

Run **warmfront.py** per the index. The [splitter check](warmfront-checks.csv) builds each fixed-total sector by applying the rotated creation operators to vacuum and tracing out one output. No likelihood drives this calculation. Thermal tails are below $2.1\times10^{-13}$. [Two-mode checks](warmfront-pairs.csv) assemble off-diagonal blocks too, testing the complex held-out matrix with $G_{11}=.35,G_{12}=.21-.27i$. The optimal difference is .33755, versus .3072 for direct counts. Matrix and count checks pass $10^{-8}$. [Independent count draws](warmfront-trials.csv) use the splitter probabilities for the occupied mode and thermal noise elsewhere, seed 8506, 120,000 shots per arm, each marginal within six standard errors. These are simulation controls.

## A two-port experiment with every event kept

Prepare a heralded single photon split equally between two modes. Randomly choose either a fixed relative phase or an independent uniform relative phase without changing throughput. Recombine with the calibrated inverse splitter. Add equal independent thermal noise as in the model. Neutral loss after recombination can be included in the effective $\eta$ and $\mu$ by multiplying both pre-loss values by the detection efficiency. Include an independent spurious click probability $d=.002$ per detector per gate. The probability that every detector in subset $A$ is silent is

$$
 \left(\frac{1-d}{1+\mu}\right)^{|A|}
 \left(1-\frac{\eta}{1+\mu}\sum_{j\in A}G'_{jj}\right)
$$

where $G'$ is in the recombined basis. Set the sum to zero for blanks. Inclusion–exclusion gives [all four records](warmfront-clicks.csv).

| Preparation | No click | First only | Second only | Both |
|---|---:|---:|---:|---:|
| Blank | .63744 | .16096 | .16096 | .04064 |
| Fixed phase | .33147 | .46693 | .08370 | .11790 |
| Shuffled phase | .33147 | .27531 | .27531 | .11790 |
| Reversed phase | .33147 | .08370 | .46693 | .11790 |

Use matched versus shuffled first-counter probability **including both clicks** as the single primary comparison. The predicted change is .191616, versus zero if the paths were already converted to a random site upstream. The other settings are controls. At 50,000 independent gates per arm the two-sided .001 Hoeffding allowance on the difference is .01233. Predefine a common timing gate from separate jitter calibration, count coincidences within that same gate, space gates beyond detector recovery, log missed or dead gates, and retain all heralds. Independently bound vacuum and multiphoton fractions with source characterization. A contamination probability $\epsilon$ in each arm shifts the difference by at most $2\epsilon$. Check phase jitter, mode overlap, effective loss, bath statistics and spurious rates independently. Reject a model only beyond its calibrated probability interval widened by the statistical and contamination allowances. Unmeasured setting-dependent loss invalidates this test. The thermal coincidences here are expected even for a single incident photon.

A conventional coherent classical field can also show a first-order interference contrast. Matching these four probabilities would need a specified source and count law. This experiment separates two optical preparations and tests premature path selection. It does not determine an action scale or establish a new photon theory.
