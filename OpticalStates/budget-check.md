# 38E · Two clocks, three bounds and a vacuum check

[Explanation](budget.md) · [Proof](budget-proof.md) · [Protocol](budget-protocol.md) · [Reproduction](README.md#replay)

## One calibration pulse

On the unit interval write $f=t(1-t)$, $b=t-1/2$ and $u=\sqrt{30} f$, zero elsewhere. For $0<t<1$ the principal value integral gives
$$
Ju(t)=\frac{\sqrt{30}}{\pi}\left[f(t)\log\frac{t}{1-t}+b\right].
$$
Squaring and integrating gives $r_*^2=1/3+5/(2\pi^2)$. For the log-square term differentiate $\int_0^1 t^{2+a}(1-t)^{2-a}\,dt$ twice at zero. For the mixed term use $2bf=-(f^2)'/2$. For energy use $\mathcal E(u)=(u,Ju')$. Inside the interval $Ju'=\sqrt{30}[f'\log(t/(1-t))+2]/\pi$. For $bu$ replace $f'$ by $(bf)'$ and 2 by $3b$. Integration gives
$$
\mathcal E(u)=\frac{15}{2\pi},\qquad
\mathcal E(bu)=\frac{5}{8\pi},\qquad
\mathcal E(u)/4-\mathcal E(bu)=\frac{5}{4\pi}.
$$
[Results at three lengths](budget-data.csv) apply the transformation $u_L(t)=L^{-1/2}u(t/L)$. At unit sensitivity the bound with duration and energy alone is .0197573. The centered energy strengthens it to .0563753. With the actual first shape, [38D](filters-proof.md) gives .1170391 at the optimum. Using the whole complex mode instead gives zero, violating the companion support requirement. The first two estimates are necessary conditions. The last uses more information.

## Independent calculations

* [Calibration grid](budget-grid.csv). With $z=\omega/2$ the centered Fourier integral before unitary normalization is $\sqrt{30}\,j_1(z)/(2z)$ where $j_n$ are spherical Bessel functions. Multiplication by $b$ differentiates this with respect to $\omega$ up to phase, giving magnitude $\sqrt{30}|j_2(z)/(4z)|$. Integrate $j_n^2/z$ by panels. For $n=1,2$ the omitted tails at $Z$ are respectively $T_1=(j_0^2+j_1^2)/4$ and $T_2=(j_1^2+j_2^2+2T_1)/6$ evaluated at $Z$, by the derivative recurrences. At 32 nodes per panel the raw energy at 512 panels is still short by about $9.2\times10^{-7}$. The corrected value agrees within $10^{-8}$. Independently $U(x)=\sqrt{30}/[2\cosh(x/2)]^3$ has unitary spectral density $(15\pi/4)(\xi^2+1/4)^2\mathrm{sech}^2(\pi\xi)$ by beta integration. Direct log-frequency integration checks both $r_*^2$ and the generator in Eq. 4.
* [Oscillating pairs](budget-pairs.csv). Let $\zeta(x)=u(t(x))=2\cosh(x/2)U(x)$ at unit length. The physical energy equals $\int \xi\coth(\pi\xi)|\widehat\zeta|^2d\xi$. Indeed in $(u,Ju')$ the transformed kernel $t'(x)/(t(x)-t(y))$ is $[\coth((x-y)/2)-\tanh(x/2)]/2$. The second part integrates to zero against $\zeta'$, and the first gives the stated multiplier, equivalently the sum of the opposite [26G weights](../Fields/quiet-proof.md). Multiplication by $2\cosh(x/2)$ shifts each Gaussian transform by $\pm i/2$. At fixed width the two normalized lobes move apart, and division of the energy by $k$ leaves $\|\zeta\|^2\to\int(2+2\cosh x)G_\sigma^2 dx$ by Gaussian domination and oscillatory averaging.
* The overlap loss is integrated as the positive quantity $M=\int 2p_k(\xi)/(1+e^{2\pi\xi})d\xi$. For $z=e^{-2k^2\sigma^2}$ compute $1-r=[M-z/(1+\sqrt{1-z})]/\sqrt{1-z}$ in logarithms. Shift the Gaussian integration toward the saddle and compare 500 and 900 nodes. With $k=4096$ the rates for fixed and narrowing widths are 1.37494 and 1.52925 respectively, below $\pi/2$. The reported log probabilities, sometimes less than $-25000$, are deterministic extrapolations of the model. No sample at these scales is feasible.
* [Direct clock check](budget-clock.csv). Independently sample both real templates in physical time, Fourier transform, measure $|\omega|$ and apply the sign multiplier. At fixed padding 16 increasing resolution from 128 to 1024 points fails to improve the first cosine energy appreciably. The low-frequency spacing dominates. Padding 1024 still leaves about $4.63\times10^{-7}$ at $k=1$. The cusp in $|\omega|$ produces a leading spacing-squared trapezoidal error. Use the two finest paddings in a [separate extrapolation](budget-extrapolated.csv), $(16A_{1024}-A_{256})/15$. Discrepancies for both energies and the vacuum probability at carriers 1, 2 and 4 then fall below $10^{-8}$. This additional check was prompted by the raw grid failure. No trial probabilities or thresholds were fitted.

## What would a detector report?

Use the two-shape effect of [38D](filters-check.md) on a fixed traveling channel. Independently certify a unit first template with dimensionless budget at most 2.5 and a companion inside the same window. The arch above meets the cap. A second smooth orthogonal template proportional to $bu$ is one feasible choice, with no energy cap on this companion. Verify sensitivity at least .97 on both shapes and equal response on the orthogonal complement as prescribed by the model. Finite calibration probes alone cannot certify a law on all inputs. The apparatus model is a substantive premise. A separate power measurement must include the high-frequency tail and the physical field after the gate. The energy here is the energy of a reference pulse, even though the test launches are vacuum.

The [primary test](budget-test.csv) uses only the cap and the finite bound. The minimum predicted nonblank probability is .0163793. Allow .001 total adverse undercount per trial for imperfections. Count independent reset gates including every missed record. Require **zero nonblanks and zero missing bits in 298 vacuum launches** for rejection. The upper probability under the bounded model is $(1-.0153793)^{298}\simeq.00987$. A residual false alarm makes zero less likely. A disabled counter can trivially pass the zero-response criterion and would fail sensitivity calibration. Uncertain clock alignment, setting dependence, correlated resets, losses, incorrect mode extraction or a calibration tail beyond budget invalidate this inference. The .01 bound is conditional on the stated systematic envelope. No secondary test or claim of practical certification.

The strongest check for a known arch is actually the shape-specific prediction. Its minimum at .97 is .11353, far above the energy-only bound. The conservative test cannot distinguish two mechanisms that both obey these conditions. A failure challenges the specified calibration, binary rule and quantum model jointly. No observations have been made.

## Replay

Use [budget.py](budget.py) and [budget_plot.py](budget_plot.py) in a disposable copy or run the [common verifier](verify.py). [Floor curve](budget-curve.csv) · [Figure](budget.png). Seven CSVs. Deterministic calculations with no random seed. Error checks are on identities and refinements, not confidence intervals for an experiment.
