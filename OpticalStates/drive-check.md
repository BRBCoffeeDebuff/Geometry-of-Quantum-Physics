# 40B · Rates, energy and a falsification test

[Reader](drive.md) · [Proof](drive-proof.md) · [Frozen comparison](drive-protocol.md) · [Replay](README.md#replay)

## Actual response of the two probes

Write $c_n$ for the lowering coefficient from level $n\ge1$, ignoring a common sign. With radial cross measure $\nu$, the displacement matrix element gives
$$
c_n=\frac1{\sqrt n}\int R e^{-R^2/2} L_{n-1}^{(1)}(R^2)\,d\nu(R).
$$
Take $R^2$ distributed with gamma shape $l$, rate $\lambda$ and total cross mass $m$. Integrating the terminating polynomial gives
$$
c_n=m\sqrt n\frac{\lambda^l\Gamma(l+1/2)}{\Gamma(l)(\lambda+1/2)^{l+1/2}}
\,{}_2F_1(1-n,l+1/2\,;2\,;1/(\lambda+1/2)).
$$
For the exact optimum use $(l,\lambda,m)=(3/2,1/2,1)$. The Gaussian design uses $(3/2,1/(2k^2),\sqrt\pi/2)$. The finite annulus uses $(l,lg,1)$, $l>1$, where $g=(1+q)/(1-q)$. Its relative standard deviation in squared radius is $1/\sqrt l$. The primary narrow ring has $l=16$. Every such finite annulus has finite position and momentum variances because the amplitudes vanish as $R^{l-1}$ at the origin. The sharp-radius limit has divergent conjugate spread.

For either input the accessible level distribution suffices for yes because the resulting effect is diagonal. Write $D_j=(1-q)q^j$, $U_j=(1-q)^2 j q^{j-1}$ with $U_0=0$, and $V_j=(1-q)^2(j+1)q^j$. The blank distribution is $D_j$ and the photon distribution is $P_j=uU_j+bV_j+(1-u-b)D_j$. The blank probability is $\sum_{n\ge1}D_n |c_n|^2$ and the photon signal probability is $p=\sum_{n\ge1}P_n |c_n|^2$. The reverse harmonic uses index $n-1$ in the distributions. The photon probability of signal **and** outgoing light equals $p-J$. The probability of a miss is $1-p$. Blank-only signals do not imply the input was excited. No misses are dropped.

## What energy changed?

Ignoring the pointer result gives a random displacement. Both input states have zero mean field, so the added mean number is $g\,\mathbb E R^2$. For uniform initial angle the cross term in the physical frequency matrix averages to zero. In the [40A frequency convention](budgetline-cost.md) the added mean line energy on either input is
$$
\Delta E_{\rm line}=\frac{\hbar}{\tau}\frac{\mathcal E}{1-q}\,\mathbb E R^2 .
$$
Here the expectation is over the **initial** pointer distribution, giving $2k^2$, 3 or $1/g$ for the Gaussian, exact optimum or finite annulus. The denominator comes from canonical normalization of the difference of the two spectral norms. This includes the field radiated during the interaction. It excludes pointer preparation, switching losses, reading and reset. The formula follows equally from averaging the squared classical added wave. There is no derived equality between the lost energy on an individual selected trial and an increase in any particular pointer's stored energy. The translation model suspends its free Hamiltonian. A permanent record is an extra physical requirement.

## Independent calculation

[drive.py](drive.py) uses [40A data](budgetline-data.csv). The analytic path uses the cross integral for $J$ and a 28-transition sum for the other records. For $q\le0.01$ the omitted population is bounded by $(30+1)(0.01)^{27}$ including the reverse test. The independent path diagonalizes the truncated oscillator generator, exponentiates it in every radial fiber, performs the angular sum and applies that matrix to an explicit two-oscillator purification with a spectator. It uses neither the lowering rule nor its coefficients for propagation. The vacuum component is projected separately. The first comparison caught a missing $(1-q)^2$ amplitude factor in the **ideal reference** when using the radial formula. That normalization now agrees with 40A. The first figure preview also caught selection of reverse controls by row index. The [plotter](drive_plot.py) now selects by label and checks the plotted order.

The [grid](drive-grid.csv) changes radial quadrature and angle count at fixed level cutoff, then the cutoff alone and then both. With 88 levels, 42 nodes per radial unit up to 16 and 64 angles, the largest discrepancy on the first 13 levels is below $1.4\,10^{-14}$. Absolute probability differences are below $4.5\,10^{-14}$, and relative discrepancies for references above $10^{-16}$ are below $1.7\,10^{-13}$. The reference probabilities of transitions from the first 12 excited levels are [listed separately](drive-levels.csv). At eight angles the wrong number differences can alias into the selected outcome. This coarse control misses probabilities by as much as 0.0205. See the [width scan](drive-curve.csv) and [all rates](drive-data.csv). No random samples, fits or propagation time step. Replay both scripts in the stated Python environment.

## Prospective discrimination

In the [40A setup](budgetline-check.md), keep the weight pair at $d=10^{-4},a=1/2$. Compare one blinded batch with either the exact optimal radial law or $l=16$. Record both bits on every trial with a separate delayed outgoing monitor. Use independent calibration of the photon preparation, the input wave shape, the control phase between probes, radial spread, pickup of other modes, recovery, gate timing and electronics. The photon yes rates are 0.033097 and 0.074167. At absolute bias no greater than 0.002 in each rate, classify 134 or fewer signals in 2,500 independent photon launches as exact and more as annular. The [binomial errors](drive-test.csv) are below $1.08\,10^{-6}$ and $1.11\,10^{-4}$. For a known design, instead reject only outside the union of the central 99% binomial intervals over its bias band. The cutoff is a proposed design derived from the calculations. No data collected.

This discrimination alone does not test global emptiness. For that, calibrate the downstream monitor across all outgoing modes as in 40A. A calibration on the isolated oscillator's second level is an even simpler direct challenge to the claim of exact synthesis. The exact map gives zero and the annulus about 17.84% signals. Include blocked-light launches to constrain all false alarms. The 0.002 budget is for distinguishing the photon rates only. It is far too large to validate blank probabilities of order $10^{-5}$. Other widths and the reverse phase are controls, with no additional primary rejection claims. A failure would test the specified apparatus and preparation within standard quantum optics.
