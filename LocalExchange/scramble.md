# 60K · Two thirds of the calibration error must show

[Index](README.md) · [Prior work and test design](scramble-protocol.md) · [Program](scramble.py) · [Data](scramble-data.csv) · [Spectrum and controls](scramble-tests.csv) · [Replay](README.md#replay)

Give two clocks the same number of evenly spaced labels, say 0, 1 and 2. When their sum is two, let the device choose uniformly among $(0,2),(1,1),(2,0)$. Do the same at every other sum. A linear meter with the same slope on both clocks survives that choice. A curved meter usually changes its total.

The surprise is a constant. With three or more labels on each side, the best test of [60J](forecast.md) always exposes **at least two thirds** of the mean squared departure from a common linear scale. More labels do not weaken the fraction. A quadratic distortion on both sides attains it.

![Full mixing has a constant gap and swapping the two sides has none](scramble.png)

## Model and optimality

Use the maximally mixed ensemble of 60J. Each local angular generator has labels $0,\ldots,d-1$ times the same frequency, without degeneracy. All contacts preserve the sum. On observables let $P$ replace each total-clock block by its normalized trace times identity there and remove inter-block terms. Uniform permutations within each sum after independent dephasing implement $P$ on average. Equivalently one can use uniform cyclic shifts of each block and a finite set of diagonal phases. This is a family of energy-basis controls in a model where the measured meter law is still unknown. Only the **clock** symmetry is imposed.

For any allowed averaged conjugation $T$, $PT=P$. As $P$ is an orthogonal projection in normalized trace, $\|TZ\|_2\ge\|PZ\|_2$. Thus no random choice has a larger 60J gap than $P$. This statement concerns the worst additive calibration direction for the specified ensemble, with arbitrary early forecasts.

## The calculation

Off-diagonal local terms vanish under $P$. A diagonal additive reading is $f(X)+g(Y)$ for two independent uniform labels. The antisymmetric part vanishes under conditioning on their sum. The two centered local parts are orthogonal before conditioning. Only a common centered reading $h(X)+h(Y)$ remains to consider. Remove the shared linear slope as well.

Let $Ch(s)=\mathbb E[h(X)\mid X+Y=s]$ and $R=C^*C$ with the probability-weighted inner products. The squared fraction retained under $P$ is $2\langle h,Rh\rangle/\|h\|^2$. The factor two follows because the original variance is $2\|h\|^2$ and the conditional mean is $2Ch$.

**An inverse on a finite path.** $Rh(i)$ averages $Ch(s)$ over $s=i,\ldots,i+d-1$. On moving from $i$ to $i+1$ one interval leaves the sum and another enters. For $0\le i<d-1$,

$$
(i+1)(d-1-i)\,[Rh(i+1)-Rh(i)]
=(i+1)\bar h-\sum_{k=0}^i h(k).
$$

Indeed the two disappearing and entering conditional averages are the prefix through $i$ and the suffix starting at $i+1$. Difference adjacent equations, with zero external flux. This gives $LRh=h-\bar h$ for the positive path Laplacian with successive conductances $(i+1)(d-1-i)$.

Its eigenvalues are the [uniform Hahn values](https://dlmf.nist.gov/18.22.E10) $m(m+1)$, $0\le m<d$. To verify directly, apply

$$
Lf(i)=i(d-i)[f(i)-f(i-1)]-(i+1)(d-1-i)[f(i+1)-f(i)]
$$

to $i^m$. The leading powers of degree $m+1$ cancel, leaving $m(m+1)i^m$ plus lower terms by binomial expansion. Polynomials through degree $d-1$ span the labels, hence the triangular matrix gives the spectrum. Self-adjointness makes the modes orthogonal. On centered functions $R$ is the inverse. The linear direction retains everything. After its removal, the largest remaining squared fraction is $2/(2\cdot3)=1/3$. Thus $\gamma=2/3$. For two labels no quadratic component exists and $\gamma=1$. One label has no slope to test.

The hardest error has $h(i)=(i-(d-1)/2)^2-\mathrm{Var}(X)$. Use sharp readings on both sides and forecast their conditional mean given the initial total. The variance loss exactly equals $2/3$ of the squared calibration distance. Add any shared slope and separate offsets to keep the local readings positive and increasing if desired. This proves sharpness for the actual prediction experiment too.

## What failed

Exchanging whole clocks at random preserves every common nonlinear reading, giving zero gap for $d\ge3$. Unequal ladders change the spectrum. The [numerical comparisons](scramble-tests.csv) give a gap about 0.0278 for six versus 64 labels. Direct conditional projection, counting each possible prefix and suffix, and a separate Laplacian computation agree within $1.1\,10^{-14}$ on 16 matched pairs through 64 levels. The independent offset test and quadratic equality are in the [table](scramble-data.csv). There are no time steps or Monte Carlo samples here.

## A simple experiment

Use three labels per side. Prepare independent uniform input labels, then hide a uniform random redistribution within the total from the forecaster. If inputs are verified diagonal the classical calculation suffices. To cover arbitrary coherent preparations use the phase average too. Verify the randomizer independently on all sectors and the absence of shared meter noise. If the realized gap is at least 0.60, apply [the 20,000-trial test](forecast.md#checks-and-limitations). For ideal controls the bound is $D_{\rm cal}\le1.5\,\mathbb E[(Y-x)^2]$. The score describes typical readings under a particular preparation. Large errors on rare levels remain possible. A controlled redistribution of every label assumes a considerable apparatus. It neither explains those labels nor picks a nonzero action scale.
