# 60J · Predict the sum before choosing the exchange

[Index](README.md) · [Prior work and test design](forecast-protocol.md) · [Program](forecast.py) · [Data](forecast-data.csv) · [Broken assumptions](forecast-tests.csv) · [Replay](README.md#replay)

Ask someone to predict the **sum** of two final meter readings. Seal the prediction. Only then choose at random how two clocks will exchange their motion. Start afresh each trial and sample the whole state space evenly. A precise prediction can survive this scrambling if the meters follow the same clock scale and add very little noise.

This can be made quantitative. A forecast can be a first pair of readings, a classical calculation, or a guess written by a black box. We need to trust the ensemble, late controls and final meters' independence from the guess. We need no model of the forecaster's internal operation.

![Three nonnegative parts of forecast error and the effect of randomizing more trials](forecast.png)

## The bound in measurable terms

Take finite local systems with known angular generators $K_i$. In the simplest case these are two equally spaced clocks. On each trial the machine issues a real number $x$ and a system state $\rho_x$ with average $I/D$, $D$ the total dimension. An independent random setting selects a unitary $U$ commuting with $K=\sum_i K_i$. The final record $Y$ sums separate local readings. Use **fixed product** measurements with real outputs and finite second moments. They may be noisy or nondiagonal, including within degenerate clock levels.

To check the calibration independently one could prepare each local clock eigenvector uniformly and compare its measured $y_i$ to $c_i+\kappa k_i$ at that eigenvalue $k_i$. Define $D_{\rm cal}$ as the minimum sum of those mean squared errors over separate offsets and **one common slope**. For the chosen contacts compute a dimensionless gap $\gamma$ below. Then

$$
\boxed{\gamma D_{\rm cal}\ \le\ \mathbb E[(Y-x)^2].}
$$

The gap uses no meter data. It quantifies the extent to which the random choice changes each possible additive reading except a common clock scale. A positive gap and zero forecast loss force each clock eigenstate to give its assigned affine value with certainty. This includes every hidden direction in a degenerate eigenspace, since a positive effect of zero trace there vanishes there. Constant meters also pass. A nonzero gain and the origin of the scale must be independently checked.

## Derivation

Write $\tau$ for normalized trace and $\|X\|_2^2=\tau(X^\dagger X)$. The first two moment operators of local effects $M_{iy}$ are $A_i=\sum_y yM_{iy}$ and $B_i=\sum_y y^2 M_{iy}$. Use integrals for continuous meters. Their intrinsic noise operators are positive since

$$
B_i-A_i^2=\sum_y(yI-A_i)M_{iy}(yI-A_i)\ge0.
$$

For the sum, $A=\sum_i A_i$ with identities implicit and $B-A^2=\sum_i(B_i-A_i^2)$ by the product assumption. Put $\nu=\tau(B-A^2)$. Define $T(X)=\mathbb E_U U^\dagger XU$. Let $\mathcal V$ be the real space of additive Hermitian operators, and $\mathcal L=\mathrm{span}_{\mathbb R}\{I,K\}$. Decompose $A=L+R$ by orthogonal projection onto $\mathcal L$. Then

$$
\gamma=1-\max_{\substack{Z\in\mathcal V\ominus\mathcal L\\\|Z\|_2=1}}\|T(Z)\|_2^2,\qquad
D_{\rm cal}=\nu+\|R\|_2^2.
$$

The second equality follows by expanding each local squared prediction error, matching its constant term with an offset and using orthogonality of centered local operators on distinct factors. If the complement is empty set $\gamma=1$.

Average the squared loss by first conditioning on $x$. Trace preservation and the ensemble average give the exact decomposition

$$
\mathbb E[(Y-x)^2]=
\nu+\underbrace{\|A\|_2^2-\|T(A)\|_2^2}_{\text{variation under the late choice}}
+\mathbb E_x\,\mathrm{Tr}\big[\rho_x(T(A)-xI)^2\big].
$$

The middle term is the mean squared distance of $U^\dagger A U$ to its mean. All contact choices fix $L$, so that variation equals $\|R\|_2^2-\|T(R)\|_2^2\ge\gamma\|R\|_2^2$. Since $0\le\gamma\le1$, this proves the bound. Uniform preparation of an eigenbasis of $T(A)$ with the corresponding eigenvalue as the forecast makes the last term zero. This is an attainable lower limit over preparations, not a requirement that the forecaster know the meter.

Equivalently the gap is positive exactly when no extra additive direction is transformed identically by all positive-probability choices. If the identity is a choice, check the common commutant. With a single fixed operation the gap is zero. The proof replaces a postulated sharp meter with a test, at the price of a trusted random intervention and adequate coverage of states.

## Checks and limitations

The [calculation](forecast.py) sums conditional probabilities of individual outcomes and independently evaluates the three terms, using a singular value on the full local Hermitian space. For the complete random choice, permute uniformly by cyclic shifts in each total clock sector and dephase in the product basis with discrete phases. Two three-level clocks give $\gamma=2/3$. Change just one top reading from 2 to 2.6 and the optimum loss is $0.0466667$. Add independent fair noise $\pm0.15$ to one ideal meter and the loss is $0.0225$. A biased forecast adds $0.0729$. The hidden-level test mixes incompatible measurements inside a repeated level. The largest identity error over 30 cases is below $2.2\,10^{-15}$. Diagonal cases reduce to an ordinary random table of labels. No quantum advantage is claimed.

[Three broken tests](forecast-tests.csv) give zero apparent loss. Reveal the chosen permutation to a forecaster who knows the initial label, prepare only the empty state, or share a noise bit with the final meter. Respectively the independence, full coverage and fixed measurement assumptions fail. Independent noisy measurements with identical marginal laws could pass [26M's distribution check](../Fields/energy.md), yet still add positive forecast error here.

For an experiment scale both the total and forecast to $[0,1]$ without clipping. Charge missing or out-of-range trials loss one and invalidate the bounded physical model on range violations. On 20,000 independent launches the one-sided 99% upper bound on the loss is the observed average plus $\sqrt{\log(100)/40000}$, about 0.01073. If an independent calibration gives $\gamma\ge0.60$ and bounds residual upward error in loss by 0.001, an observed loss below 0.003 rejects $D_{\rm cal}\ge0.025$ since $0.003+0.01073+0.001<0.60(0.025)$. The physical bounds on setting leakage, preparation, gain and detector memory are critical. A high loss can come from a bad forecaster alone. A low bound controls a uniform average in the tested space, with no guarantee for a rare untested state.
