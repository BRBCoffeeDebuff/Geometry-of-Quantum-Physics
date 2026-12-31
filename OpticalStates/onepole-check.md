# 41A · A finite turn with exactly one net charge

[Reader](onepole.md) · [Classification](onepole-proof.md) · [Frozen comparison](onepole-protocol.md)

## A compact drive and its excess cost

Use the two opposite diagonal entries $B_b,\bar B_b$ and leave every other channel unchanged. Let $t=\tau\tan(\theta/2)$ and choose $0<b\le1$,
$$
 B_b(\theta)=
 \begin{cases}
 -e^{-i\theta/b}&|\theta|\le\pi b,\\
 1&\text{elsewhere}.
 \end{cases}
$$
For $b<1$ the drive is confined to $|t|\le L=\tau\tan(\pi b/2)$. It is continuous, with derivative jumps at switch times. Each channel has one turn, of opposite sign. The relative charges in these fixed channels are $+1,-1$ on every ideal trial by the scalar filled-edge index in [32O](../Receivers/leviton-proof.md). Thus $p=1$ for the global departure for every $b$, including the compact cases.

Write $B_b=\sum c_n z^n$, $z=e^{-i\theta}$. For $j\ge1$, direct integration or integration by parts gives
$$
 c_{-j}=-\frac{\sin(\pi bj)}{\pi j(1+bj)},\qquad
 r_b=\sum_{j\ge1}j|c_{-j}|^2,\qquad S=1+2r_b .
$$
Here $r_b$ is the mean number of holes in the rising channel, and also of particles in the falling channel. The signed sum in the former channel is one by winding. Above harmonic $M$ the omitted part of $r_b$ is at most $1/[2(\pi b M)^2]$ by the integral test on $j^{-3}$. The physical energy is obtained by integrating the two squared phase speeds,
$$
 \frac{\tau\mathcal E}{\hbar}
 =\frac{\pi b+\sin(\pi b)}{\pi b^2}.
$$
At $b=1$ the cost is one and the energy is $\hbar/\tau$. At $b=1/2$ the energy factor is $2+4/\pi$. The negative harmonics then give
$$
 r_{1/2}=\frac1{\pi^2}\sum_{j\ {\rm odd}>0}\frac4{j(j+2)^2}
 =\frac{3}{\pi^2}-\frac14= .05396355\ldots .
$$
Decompose the summand into $1/j-1/(j+2)-2/(j+2)^2$ and use the odd reciprocal-square sum $\pi^2/8$.

For $\delta=1-b\downarrow0$ one has $r_b=\delta^2\log(1/\delta)+O(\delta^2)$. Indeed through $M=\lfloor1/\delta\rfloor$ replace $\sin^2(\pi\delta j)$ by $(\pi\delta j)^2$ with error bounded by a constant times $\delta^4 j^4$. The total error is $O(\delta^4 M^2)$ and the tail is $O(M^{-2})$. The remaining sum is $\delta^2\sum_{j\le M}j/(1+bj)^2=\delta^2[b^{-2}\log M+O(1)]$ uniformly for $b\ge1/2$. Thus strictly finite drives can approach cost one even at fixed $L$ by taking $\tau=L/\tan(\pi b/2)\downarrow0$. Their energy diverges. There is no universal positive excess for finite time alone. The [finite sequence](onepole-short.csv) shows slow convergence of the logarithmic ratio.

## An event bound instead of a mean

Let $K$ be the hole correlation operator on the negative modes of the rising channel. It is the product of the crossing block with its adjoint. Its eigenvalues $\lambda_i\in[0,1]$ sum to $r_b$. The other channel has the same spectrum for particles. The two arms are independent because the drive is diagonal and the input a product. Therefore for at least one hole in the rising arm **or** one particle in the falling arm,
$$
 1-e^{-2r_b}\ \le\ P_{\rm extra}=1-\prod_i(1-\lambda_i)^2\ \le\ \min(1,2r_b).
$$
Use $1-x\le e^{-x}$ and the union bound. At $b=1/2$ this is .1023069 to .1079272 with outward rounding. The infinite product converges by summability. At $b=1$ the rate is exactly zero. Both drives transport the same net charge.

Testing just the first $d$ outgoing modes on either side of the reference, in the chart fixed at $\tau$, loses at most $1/(\pi b d)^2$ in combined mean by the harmonic tail bound. All incident modes remain present. At $d=64,b=1/2$ this still gives a lower rate above .10221 by the exponential bound with the reduced mean. The [code](onepole.py) uses $3.14<\pi<355/113$ and a lower Taylor polynomial for $1-e^{-x}$ to check the conservative .102 cut. In fact a finite comparator $1-b=1/1024$ would cost at most $2(1+\log 1024)/1024^2+1/(\pi b\,1024)^2<.000016$ in extra probability by splitting the sum and using $|\sin x|\le|x|$. Such an approximation must be included in calibration if used.

## A conditional measurement

Prepare independent low-temperature copies of two noninteracting chiral channels with a common filled edge and known pulse width $\tau$. Apply either the full turn or the $b=.5$ control in balanced random order. Measure particles and vacancies relative to the Fermi edge in the chart modes, or use complete energy-resolved collection. The primary score is the extra event above. Count any invalid record as zero and keep all launches including blank, single and many. Also archive net arm charges to diagnose leakage. Neither a net-current measurement nor a threshold click in the receiving arm alone resolves the predicted effect.

**One decision.** Use a conservative contrast .102 and allow combined absolute error .01. With 2,740 independent launches per drive, 140 or more excess scores for the compact drive reject equal rates. A smaller difference challenges this calibrated pair prediction. At midpoint .051 both one-sided Hoeffding risks are at most $\exp[-2740(.051-.01)^2]<.01$. See the [cut](onepole-test.csv). No decisions from secondary widths. Calibrate the filled edge, opposite phase shapes, thermal excitations, mode response, dark events, same-arm saturation, loss, dead time and switching tails separately. Check the complex determinant as well as total winding. Include all preparation and measurement biases in the .01 allowance. Calibration failure risk is additional.

A finite drive still has an asymptotic particle measurement in this analysis. Even the first 64 chart modes have tails in laboratory time. There is no proof of exact collection by a finite switch or a claim of a built device. Conventional fermion scattering gives exactly these records. A classical field with the same unitary mixer has the same time-dependent amplitudes, with no filled-edge charge record fixed by that equation alone.

## Reproducibility

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/onepole.py
python3 -B OpticalStates/onepole_plot.py
python3 -B OpticalStates/verify_counts.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic. The last command reproduced all 39 tables and six figures for 40V–41A byte for byte in a fresh directory. It includes the seeded studies described in the earlier notes.

* [Matrix evolution](onepole-data.csv) samples each mixer, transforms each matrix element, forms both crossing blocks and diagonalizes independently of the classification. For 48 rows per channel and 1024 samples, costs, mean crossings and reference departure pass $10^{-8}$ in all smooth examples. Distinct disk factors in opposite directions give cost one with a varying determinant. Compensating their determinant on a third channel increases cost to about 1.475. Two full transfers cost two.
* [Sampling and time checks](onepole-grid.csv) compare angular transforms with the series and independent direct integration of the physical drive speed. At 65,536 samples the narrow $b=.125$ pulse still misses $10^{-8}$ on stretching. At 262,144 the discrepancy is below $7\times10^{-9}$. Locations of the switches fall on the time grid for these dyadic examples. [Curve](onepole-curve.csv) uses the series and its tail error.
* [Occupation calculation](onepole-count.csv) truncates both rows and columns to estimate the full probability. For $b=.5$ the 256- and 512-mode values are about .1046560 and .1046572. The proof above uses the full incident basis and a trace bound, independent of these estimates. The displayed event interval in the plot uses a partial series, with the table's tail tolerance added at the upper edge.
