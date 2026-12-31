# 34P · A sharp passive bound with an energy constraint

[Physical picture and test](shape.md) · [Frozen comparison, prior work and search ledger](shape-protocol.md) · [Code](shape.py)

## 1. What the apparatus may do

Use [34J's pulse](budget.md) with positive-frequency coherent amplitude $x(\omega)=2\sqrt\omega e^{-\omega}$ and density $w=|x|^2$. Both $\int w$ and $\int\omega w$ are one, in the chosen action and energy units. All frequency integrals are over the positive half-line. Write $y=e^{-i\omega t}x$ for an advance by $t$ with field convention $e^{-i\omega s}$. The designated alternative has $t=1$. Reversing the advance gives identical rates with perfect synchronization.

At each frequency allow a unitary acting on ports. The other inputs are independent coherent references of known relative phase, with amplitude vector $b(\omega)$ and $\int\omega\|b\|^2\le R$, plus any vacuum ports. Assume finite reference action. Count any photon in a fixed collection of output ports as rejection. No active elements, external displacement, frequency conversion, adaptive changes or separate phase-sensitive measurement. This statement uses standard optical propagation and the coherent vacuum law. The model charges the supplied reference energy only. Preparing the reference, operating any gates and waiting for all outputs are separate resources.

**Claim.** Write $r=\|b\|^2/w$ and $g_t=4\sin^2(\omega t/2)$. Among such receivers with zero rejection on the original, the maximum mean number in the rejecting ports is bounded by

$$
I_t(r)=\int w g_t\,\frac{r}{1+r}.
$$

This is sharp for arbitrary frequency-dependent unitaries. The minimal false acceptance is $\exp(-I_t)$ for prescribed $r$. Mean energy in the same output has an extra factor $\omega$ inside the integral. In particular it is incorrect to exponentiate the power meter reading divided by one fixed energy quantum for this broadband pulse.

**Projection.** Perfect acceptance means zero integrated intensity in the tested outputs. Their rows therefore annihilate $(x,b)$ almost everywhere. The only testable part of the change $(y-x,0)$ is its orthogonal projection off that vector. Its squared length is $|y-x|^2(1-w/(w+\|b\|^2))$. Collecting the whole orthogonal projection is possible. For one reference $b=P x$ a single row $(P,-1)/\sqrt{1+|P|^2}$ suffices. A reference in additional ports cannot improve this value at fixed spectral energy.

## 2. Optimize for one specified shift

For $R>0$, maximize the integrand minus $\mu\omega w r$ at each frequency over $r\ge0$. Concavity gives

$$
r_*(\omega)=\left[\sqrt{\frac{g_1(\omega)}{\mu\omega}}-1\right]_+,\qquad
\int \omega w r_*=R .
$$

The cost on the left decreases continuously and strictly from infinity to zero as $\mu$ increases from zero to $\max(g_1/\omega)$. Indeed $g_1/\omega\le\min(\omega,4/\omega)$, the positive set has positive measure for each interior multiplier, and on any fixed band away from a zero the integrand diverges as $\mu$ goes to zero. The profile has bounded support separated from zero. Integrating the pointwise maximizing inequality proves global optimality and uniqueness up to null sets. The multiplier has units of inverse energy in normalized count units. At $R=0$ no shift can be rejected. At $t=0$ the two inputs coincide. As $R$ tends to infinity the action reaches $\int wg_1$ by dominated convergence.

A scaled copy has $r=R$. With $c_t=\int we^{-i\omega t}=(1+it/2)^{-2}$ the copy action is $2(1-\operatorname{Re}c_t)R/(1+R)$. At $t=1,R=1$ this gives .52. The optimum has $\mu\simeq .25181135$, mean reference number .735151, test action .5377113 and output energy .942208. The copy spends the same mean energy with mean number 1. The probability improvement is about .01044, with no change to the original pulse. The [test at shift two](shape-data.csv) uses the profile frozen at one.

## 3. Causal approximation

The pointwise optimum permits exactly zero transmission in open frequency bands and nonzero transmission elsewhere. A finite stable rational filter of delays with such a zero band would vanish identically in that entry by analyticity. Hence the ideal bound is generally an infimum for that hardware class.

Use $z=e^{i\omega\Delta}$ for a positive delay $\Delta$. Choose a polynomial $P(z)$ of degree $d$ and prepare the auxiliary pulse $P x$ from the known template in advance of the trial. This does not require a copy of the unknown input. The scalar Fejér–Riesz theorem gives a polynomial $Q$ with no zeros in the closed disk and $|Q|^2=1+|P|^2$ on the circle, since the latter is strictly positive. Put $P^\#(z)=z^d\overline{P(z)}$ there, a polynomial with reversed conjugate coefficients. Then

$$
S(z)=\frac{1}{Q(z)}
\begin{pmatrix} P(z)&-1\\ z^d&P^\#(z)\end{pmatrix}.
$$

The rows have unit norm and zero inner product. Power series in $z$ converge absolutely on the circle and use only nonnegative delays. This proves a stable causal lossless transfer law with the exact original null. It does not bound fabrication errors or give a photonic layout.

To approach the optimum, extend $\sqrt{r_*}$ evenly to negative frequencies. Take $\pi/\Delta$ beyond its support and repeat periodically. Fejér sums approximate this continuous periodic function uniformly for each fixed period. Multiplication by $z^m$ clears negative powers in the sum of order $m$ without changing its modulus. Send the period to infinity and choose the uniform errors to tend to zero. The bounded squared moduli converge pointwise to $r_*$, so both the cost and the tested action converge by dominated convergence. Rescale each polynomial to spend precisely $R$ before factoring. This last factor approaches one. The proof allows increasing delays and unlimited observation time.

## 4. Numerical tests and errors

* [Grid](shape-grid.csv) and [adaptive integration](shape-check.csv) split the latter integral at detected band contacts. The multiplier comes from the midpoint grid. Differences at 131,072 midpoints are below $2.8\times10^{-9}$ across the four budgets. At unit budget the six contacts lie between .25316 and 15.82788. The reported contact count stops at 24. Beyond 24 the input energy tail is $e^{-48}(1+48+48^2/2)$ and the number tail is $49e^{-48}$. Use $r_*\le\sqrt{2/\mu}$ and $g_t\le4$ for the omitted terms. The quadrature check uses the same multiplier. [Independent constrained optimization](shape-sqp.csv) of energy fractions in 8 to 64 bins on $[0,7]$ agreed in objective within $7\times10^{-14}$ on the identical discrete problems.
* [Seven filters](shape-filter.csv) fix $\Delta=.25$ and 16,384 spectral samples. A fixed period introduces replicas, addressed in the proof by increasing the period. Numerical normalization uses 65,536 midpoints on $[0,24]$. Exponentiating the causal half of the log power spectrum gives the minimum-phase denominator. [Coefficients](shape-taps.csv) are rounded to 13 significant digits. The [plotted spectrum](shape-bands.csv) is subsampled. Complex propagation through both outputs checks original cancellation, the analytic intensity and conservation of combined energy to $10^{-6}$. Sampled row errors are below $2.5\times10^{-14}$. At degree 256 the largest estimated reciprocal zero modulus of $Q$ is .95471. The sampled inverse impulse response reaches $1-10^{-8}$ of its squared norm at time 34 on a 32,768 point transform. This is a memory diagnostic, not a cutoff guarantee.
* With reference advance $h$, efficiency $\eta$ and independent dark-event probability $d_0$ per gate, acceptance is $(1-d_0)\exp[-\eta I_{t-h}(r)]$. The [loss data](shape-loss.csv) use the complex network directly. The [proposed test](shape-test.csv) uses $n=\lceil\log(100)/(2m^2)\rceil$ where $m$ is half the difference between the copy and degree-256 rates minus .0005. This is a one-sided Hoeffding bound per prediction. Numerical selection of a filter precedes any trials. There was no fit to laboratory data.

[Reproduction](README.md#replay) · [Plot script](shape_plot.py) · [Measurement proposal](shape.md#what-an-instrument-would-measure)
