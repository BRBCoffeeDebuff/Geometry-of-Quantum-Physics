# 35Q · A composition law for quiet filters

[Physical picture](quiet.md) · [Prior work and protocol](quiet-protocol.md) · [Reproduction](README.md#replay)

## The filter

Let $Y,Z\ge0$ denote the retained and rejected energies. The total $X=Y+Z$ has the same distribution for all depths $u\ge0$ and a finite mean. No separate invasive measurement on the incoming light is required. Let $B=\{Z=0\}$, with conditional probability $b_u(x)$ given $X=x$. Zero means **zero energy**. This is stronger than a counter failing to fire.

Suppose the same function works across a specified family of incoming pulses including distinguishable pairs. Use an additive set $S$ of calibrated possible totals containing zero. Require versions of these response functions on $S$ satisfying

$$
0<b_u(x)\le1,\quad b_0(x)=b_u(0)=1,\qquad
b_{u+v}(x)=b_u(x)b_v(x),\quad
b_u(x+y)=b_u(x)b_u(y).
$$

* Series means a blank first tap leaves the full energy available for a second tap whose chance of silence still depends only on that energy and its own depth. The combined rejection is blank exactly when both are blank.
* Parallel means distinguishable pulses with given energies can be sent through independent filters, then the two records added. The same response applies to the pooled energy. It does **not** apply to replacing distinguishable pulses by coherently superposed fields with different energy.
* In a sparse $S$ require also that $b_u$ never increases with energy. This is automatic if $S$ is the whole nonnegative line. Allow a nontrivial filter, meaning some probability is strictly below one.

Then for a common positive action $a$,

$$
 b_u(x)=e^{-2ux/a}.
$$

Indeed the negative logarithm is nonnegative and additive in depth, hence linear by rational approximation. Its slope $r(x)$ is additive in energy. Compare $nx$ with $\lfloor nx/y\rfloor y$ and the next multiple of $y$ for $y>0$. Monotonicity and division by $n$ give $r(x)=xr(y)/y$ on the entire set. Write the slope as $2/a$. A single nontrivial calibrated response gives $a=-2ux/\log b_u(x)$. With $u$ in seconds and $x$ in joules this has the units of action. A data set need not contain any one exactly repeatable nonzero total. Energy bins or independent calibration are then needed. Versions on outputs of zero probability are additional assumptions.

## Source comparison

For a particular preparation specify the mean retained energy $m(u)=\int e^{-2\omega u}\mu(d\omega)$ from the calibrated wave as in [35P](meter-proof.md). Assume on an interval from zero that

$$
 \mathbb E[Y1_B]=m(u)\Pr(B),\qquad \mathbb E Y=m(u).
$$

The first identity says **the mean is unchanged when the rejected arm is quiet**. It is weaker than independence. Let $L(u)=\Pr(B)=\mathbb E e^{-2uX/a}$. Since $Y=X$ on $B$, differentiating using the finite mean gives

$$
 -\frac a2 L'(u)=\mathbb E[X b_u(X)]=\mathbb E[Y1_B]=m(u)L(u).
$$

Thus $L(u)=\exp[-(2/a)\int_0^u m(v)dv]$. The transform argument of [35P](meter-proof.md#what-the-boundary-fixes) proves that **the total** has the compound Poisson law with jumps $a\omega$ and intensity $\mu(d\omega)/(a\omega)$ under the same finite wave action assumption. The retained law **given a quiet rejection** is the exponentially tilted version. Conversely these totals, the blank rule and the stated unconditional means imply the identity. With only an open interval away from zero one can use analyticity and normalization to recover the constant under this mean model.

This proves the equality path of 35P for the **conditional** measurements, without a statistical speed premise. Unconditional retained laws require further information. The coherent quantum implementation has independent outputs. A classical marked Poisson source with independent allocation has the same property and gives the same energy record. A deterministic divisible wave in an ordinary passive splitter has no exactly quiet rejection at interior transmissions, so the premise fails. The monochromatic conditional formula for an input already known to consist of photons is the [published zero-photon subtraction measurement](quiet-protocol.md#prior-result-and-remaining-question). The composition assumptions here apply to energy before assuming that representation.

## What can still go wrong?

Use one frequency, one action and unit mean unless stated. Let $t=e^{-2u}$ denote transmitted power fraction.

1. **One setting or a variance.** At half transmission a mixture with zero, one and two units of probabilities $.4,.2,.4$ gives the right conditional mean. Its ratio to the ordinary mean is $(.2+.8t)/(.4+.2t+.4t^2)$, which misses at both [.23 and .81](quiet-data.csv). Equal parts vacuum and a pair match mean and variance of the coherent reference. The ratio is $2t/(1+t^2)$, giving .8 at half transmission. A fixed single has ratio $1/t$. A thermal mode of mean one has $1/(2-t)$. Vacuum has no defined ratio.
2. **Every quiet measurement can agree.** Start with Poisson total $n$ of mean one. For each $n>0$ retain all with probability $t^n$ and reject all with probability $(1-t)^n$. When both outputs are positive give the retained output
   $$
   y_n=n\frac{t-t^n}{1-t^n-(1-t)^n}
   $$
   and the other $n-y_n$. Use this case only for $n\ge2$ and $0<t<1$. This is the conditional mean of a binomial split on the interior, preserving $\mathbb E[Y\mid n]=nt$. Vacuum stays vacuum. Both blank curves and **all** the conditional energy histograms on either quiet side are exact. Yet at $t=1/2$ the interior transfer is $n/2$. For odd $n\ge3$ this is fractional. Its unconditional weight is $e^{-1}(\sinh 1-2\sinh(1/2))=.04893186$. No such payments occur in the ideal quantum control. This programmed splitter is a counterexample to inferring full splitting from the proposed observables.
3. **Drop parallel composition.** Give total $n^2$ probability proportional to $1/(n!)^2$ for $n=0,1,\dots$. Divide $n$ equal pieces of size $n$ independently. The blank rule $t^n$ for energy $n^2$ is serial and monotone. But $b_u(4)\ne b_u(1)^4$. The recurrence $n^2p_n=p_{n-1}$ gives mean one and conditional mean $t$ at every setting. Even a common monotone serial rule can thus give a non-Poisson total.
4. **Drop serial composition.** For a continuous exponential total of mean one set $b_u(x)=\exp[-(1/t-1)x]$. Parallel and ordering hold. The blank probability is $t$ and its conditional mean is $t$ by elementary integration. On a nonblank rejection retain $tX/(1+t)$, giving overall mean $t^2+t(1-t^2)/(1+t)=t$. This example models just the nominated monitor. The opposite blank probability does not obey the proposed rule. The depth slope is nonlinear.
5. **Sparse sums.** If $S=\{m+n\sqrt2:m,n\in\mathbb N_0\}$, the response $\exp[-2u(m+3n)]$ respects both additions by uniqueness of the two coefficients. It violates order since $2>\sqrt2$ but $2<3$. Independent Poisson payments of size 1 and $\sqrt2$ transmitted at fractions $t,t^3$ realize the two mean tests. For commensurate steps the ambiguity is more directly exposed. The [high6 control](quiet-data.csv) at frequency 3 pays six, passing the mean check, but one payment has blank chance $t^3$ while six low-frequency payments of energy one have $t^6$. A single common energy response cannot hold for both. A scalar change of action for **all** frequencies is undetectable by composition alone.
6. **Imperfect veto.** With a fixed single and a rejection monitor of efficiency $\eta$, the observed quiet probability is $1-\eta(1-t)$. The measured ratio becomes its reciprocal. A blind monitor passes the mean test even for a single. The total energy in [these control rows](quiet-data.csv) is retained as a separate ideal record. Real lost energy may defeat even that calibration.

## Finite bound and measurement

For an exact blank rule let $r(u)=\mathbb E[Y1_B]-m(u)L(u)$. Integration of the inhomogeneous scalar equation gives

$$
 |L(u)-\exp[-(2/a)\textstyle\int_0^u m]|\le(2/a)\int_0^u |r(v)|\,dv.
$$

Use energies and blank flags jointly. For a possibly different flag $\tilde B$, let $\Pr(\tilde B\triangle B)\le\epsilon$ and suppose $\mathbb E Y^2\le M_2$. The discrepancy in $r$ is at most $\sqrt{M_2\epsilon}+m\epsilon$ by Cauchy–Schwarz, or $(Y_{\max}+m)\epsilon$ with a proven energy bound. Without tail control rare missed events can carry most of the energy. If actual blank probabilities differ from the exponential prediction at fixed $X$ by at most $\delta$ uniformly, apply the differential equation to the ideal transform. Add $\delta(\mathbb E X+m)$ to the integrand bound and $\delta$ to compare the resulting probability with actual silence. Mean calibration uncertainty contributes its absolute error. A finite collection of settings cannot bound an entire integral without additional interpolation control.

**One fixed experimental comparison.** Use a calibrated single or coherent source of mean energy one, vacuum on the second input, a lossless half splitter, an energy-resolving retained detector and an independently calibrated blank flag in the other arm. A separate rejected energy reading is needed to test the composition hypotheses themselves. On each independent launch calculate $1_B(e^{-Y}-c)$ with $c=\exp[(e^{-1}-1)/2]$. It ranges from $-c$ to $1-c$. The coherent prediction is zero by independence. The single prediction is $(e^{-1}-c)/2=-.180568$. Choose the single below $-.090284$, coherent otherwise. The exact [midpoint and design](quiet-test.csv) give 303 launches by Hoeffding with .003 total adverse bias and .01 risk each way. Include all triggers, dark and missing events and assign a fixed in-range score to unreadable triggers. The absolute error is bounded by their frequency plus probabilities of flag errors and source faults plus mean absolute retained energy error in these units, with additional allowance for splitter, loss and timing uncertainty. Use separate source, blank, recovery and gain runs. Withdraw the guarantee if the budget fails. Other settings are numerical checks. This is a source test, with no claim that the two models exhaust physical possibilities.

[Simulation](quiet.py) uses [creation amplitudes](weak.py), adds two independent colors by convolution and checks the quiet sums against generating functions and the [closed curves](quiet-curve.csv). In the CSV, the same exponential score is extended to ordinary settings using $c(t)=\exp[t(e^{-1}-1)]$, referenced only to the low coherent pulse. [Support refinement](quiet-steps.csv) uses 8–56 input levels, reaching $10^{-9}$ for the final comparisons. The quadratic control tests its conditional mean. All results apart from cited prior experiments are analytic or simulated.
