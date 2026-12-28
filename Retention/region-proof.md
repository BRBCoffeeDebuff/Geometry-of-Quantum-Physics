# 31Z · Sharp two-rate region for the random slot experiment

[Physical interpretation](region.md) · [Earlier convex hull theorem and comparison protocol](region-protocol.md)

## Assumptions

Use $d\ge1$ disjoint slots. Entire slots are passed independently with probability $q=1-z\in(0,1)$, or power transmission is $q$ uniformly. For a classical field realization, $\lambda_i\ge0$ is the dimensionless mean number of detections in slot $i$ at full transmission. Efficiencies can be included here if the same local attenuation factors apply in both settings. Assume additive exposure without interference between slots, fresh source-independent choices and a Poisson quiet probability. In quantum optics these apply to a coherent state under passive vacuum loss with ideal threshold readout. A nonnegative Glauber–Sudarshan measure (including point masses) allows arbitrary probability mixtures of such states. We allow all nonnegative detected intensities with no finite upper bound. Dark events are absent or independently calibrated.

## Step 1. One pulse

For one intensity vector the uniform and shutter quiet probabilities are respectively

$$
x=\exp(-q\textstyle\sum_i\lambda_i),\qquad
y=\prod_i(z+q e^{-\lambda_i}).
$$

For fixed $x$ the sum of exposures is fixed. The function $g(t)=\log(z+q e^{-t})$ has $g''(t)=zq e^{-t}/(z+q e^{-t})^2>0$. Jensen minimizes the sum of $g$ at equal exposures. Expressing an exposure vector as a convex combination of vectors concentrated in one slot maximizes it at such a vertex. Thus

$$
L(x)=(z+q x^{1/(dq)})^d\ \le y\le\
U(x)=z+q x^{1/q}.
$$

Both extrema occur. For one slot both coincide. Rescaling its second ordinate to $(y-z)/q$ gives the standard full-versus-partial efficiency test for that pulse.

## Step 2. All mixtures

Let $D=E x$ and $M=E y$. Apply the earlier convex hull method. The sharp closed region is

$$
H(D)\le M\le z+qD,\qquad 0\le D\le1.
$$

The upper line follows from $x^{1/q}\le x$ and is approached by mixing vacuum with a very bright one-slot pulse. Finite exposures have $D>0$ and strict upper inequality for $D<1$.

For the lower boundary write $r=dq$. If $r\le1$ then $H=L$. Otherwise let $v$ be the unique root in $((r-1)/r,1)$ of

$$
(1-v)(z+qv)^{d-1}=z^{d-1},\qquad c=v^r.
$$

On $[0,c]$ use the chord from $(0,z^d)$ to $(c,L(c))$. On $[c,1]$ use $L$ itself. This piecewise function is $H$.

**Proof.** For $v=x^{1/r}$ we have $L'(x)=(z+qv)^{d-1}v^{1-r}$. The sign of $L''$ for $x>0$ is that of $(1-r)+rv$. For $r>1$ the curve starts concave and ends convex. The derivative of the secant slope $(L(x)-z^d)/x$ has numerator $xL'-L+z^d=z[z^{d-1}-(1-v)(z+qv)^{d-1}]$. The subtracted function rises from $z^{d-1}$ until $v=(r-1)/r$, then falls strictly to zero. Hence the chosen chord has minimum slope, lies below the curve and joins it tangentially after the inflection. The result is convex and maximal since a convex minorant cannot exceed the chord before contact or the curve after it.

The lower boundary is achieved by equal intensities where $H=L$. Below contact it requires in the limit a mixture of that contact pulse with a pulse arbitrarily bright in **every** slot. With finite brightness and $0<D<c$, equality would require a point at zero as well as the contact, so it is impossible. Mixtures of the lower and upper constructions at common $D$ realize every strict intermediate point with finite exposures. At $D=1$ only vacuum as seen by the apparatus occurs. This proves sharpness including the status of the endpoints. At $q=0$ both rates are 1, at $q=1$ they agree. For $0<D<1$ and finite $d$ the lower bound exceeds $D$ because $z+qv>v^q$ for $0\le v<1$ and the chord endpoints also lie above the diagonal when used. At fixed $D>0$ taking $d\to\infty$ makes $L(D)\to D$. No positive gap uniform in the slot count follows.

## Step 3. Try to break the inference

For $d=4,z=.5$, mix equal-slot pulses giving dimmer silence .25 and nearly zero in equal proportions. The resulting $D\approx.125$, $M\approx.18945$ is below $L(D)\approx.20979$. The [failed bound](region-failure.csv) would incorrectly imply nonclassicality. The correct $H(D)\approx.17834$ allows the mixture.

A second control changes the experiment's response function. Write $F(e)=\min(e,1)$ for the probability of a report at continuous exposure $e\ge0$, realized by a uniform random threshold. A one-slot pulse of strength $e$ with probability $w$, otherwise zero, has $D=1-wF(qe)$ and $M=1-wq F(e)$. For every pair with $z\le M<1$ and $D\le M\le z+qD$, choose

$$
w=(1-M)/q,\qquad e=(1-D)/(qw).
$$

Then $0<w\le1$, $e\ge1$ and $qe\le1$. This reproduces all the rates in the [table](region.md) with one response function, allowing a different intensity law for each preparation. The construction covers the single-photon diagonal with just one fixed pulse of strength $(1-D)/q\le1$ as well. Calibrated slot occupancy or independent intensity measurements would additionally restrict these examples. An isolated saturated threshold cannot stand in for a calibrated Poisson response.

## Fixed decision and checks

Set $d=4,z=.8,\eta=.8$. Here $r=.8<1$. With slope $s=L'(.84)=.849210845447$ and intercept $h=L(.84)-.84s=.138966407003$, classical mixtures have $W=h+sD-M\le0$. This supporting line avoids fitting a nonlinear boundary to two noisy estimates. The reference single photon has $W=.0123035171784$ and the separated and shared 10% pair mixtures have $W=.01433012$ and $.00409012$. Only the single photon is a primary test. The line itself is independent of the common efficiency. The chosen alternatives depend on it.

For independent trials at $n=2^{20}$ per setting, Hoeffding gives a one-sided error probability at most $\exp[-2nt^2/(1+s^2)]$ for a sampling shift of $t$ in either specified direction. With vertical systematic error at most .001, reject for $\widehat W>.004$. The size is at most .00001728 and the miss bound at the reference is $5.94\,10^{-29}$. A one-sided 99% lower limit subtracts .001 and .001945. For the shared 10% case the cutoff plus allowed bias exceeds the effect. No guaranteed rejection there. All eight fresh quiet counts fell in their 99% simultaneous binomial prediction ranges. The two previous samples in 31Y were excluded from this decision.

Count all launches with the [31Y controls](mask.md). Randomize the setting after isolating the source. Test response linearity in log silence across intensity, pattern, slot, spectral and polarization labels. Put setting-dependent errors, dark correction, leakage and recovery into the .001 budget. An independent common dark survival factor $k$ scales both ordinates and the intercept by $k$. Leaving the intercept unchanged can cause a false rejection. A common gain drift independent of setting can be absorbed into the intensity distribution. No finite calibration grid by itself bounds an arbitrary response between or outside its probes. Either justify the response model over the source support or report the test as conditional.

[Code](region.py) uses explicit sums over shutter patterns for arbitrary mixtures, uniform bright inputs, concentrated flashes and held-out $d=5,z=.42$. It computes a separate monotone-chain hull from binomial sums on 2,001 and 20,001 grid points, without the contact formula. The [errors](region-data.csv) meet the frozen $10^{-9}$ pattern and $10^{-5}$ fine mesh tolerances. Grid points are deterministic. The [fresh trial counts](region-test.csv) instead use photon-by-photon settings and losses or direct Poisson draws conditional on the open-slot count. [Plot code](region_plot.py) · [Design](region-design.csv) · [Margins](region-line.csv).

**Balance sheet.** Two means, two known apparatus choices $d,z$ and an assumed exposure response suffice for the region, irrespective of the $d$ continuous intensities per pulse. A photon prediction adds number preparation and efficiency. The threshold control adds an independent random threshold and a fitted pulse law. The construction is state and probability geometry. It needs no spacetime shortcut and gives no rule for how an individual unit is emitted.
