# 40U · How much survives a finite calculation?

[Reader](octaves.md) · [Analytic argument](octaves-proof.md) · [Fixed comparison](octaves-protocol.md)

## Conservative brackets

The [integer calculation](octaves.py) encloses the amplitude $A(E)$ in both narrow bands, independently of the more precise floating quadrature. These are absolute amplitude errors, before squaring. Write $\theta=\pi/12$, $a=e^{i\theta}$, $H$ as in the proof.

1. **Variation.** For $u>0$ the sum of absolute logarithmic phase derivatives of the positive factors at $u$ is
$$
D_+(u)=\sum_{j\in\mathbb Z}\frac{\sin\theta}{\cosh(\log u-j\log2)-\cos\theta}.
$$
For the negative argument $D_-$ has a plus in the denominator. Each sum of translates of a unimodal positive function is at most twice its peak plus its integral divided by the spacing. Keep the two points bracketing the peak and bound the rest by rectangles under the monotone sides. The two integrals are $2(\pi-\theta)$ and $2\theta$ by substituting the exponential. Their peaks are $\cot(\theta/2)$ and $\tan(\theta/2)$. Thus $D_+(u)+D_-(v)\le 16+2\pi/\log 2<26$ even at different arguments. The bound applies also to truncations. Changing either central frequency by a relative $\pm0.001$, including rounding $\sqrt2$ to 1.414213562, costs less than 0.027 in amplitude by the logarithmic derivative. The code verifies the latter rounding by integer squaring.
2. **Integration.** Omit $r<2^{-10}$ and $1-r<2^{-10}$, costing below 0.001954. On each dyadic panel of width $d=2^{-j}$ from $d$ to $2d$, $j=2,\dots,10$, and its mirror, both arguments divided by $E$ are at least $d$. The first phase derivative in $r$ is bounded by $26/d$. For each zero $z=2^j a$ the single-factor phase derivative with respect to its argument $x$ is proportional to $|x-z|^{-2}$. Its derivative in magnitude is at most the first derivative magnitude times $2/|x-z|\le 2/(|x|\sin\theta)<8/|x|$. The second phase derivative is therefore bounded by $208/d^2$, and $|H''|\le(26^2+208)/d^2<900/d^2$. The composite midpoint rule with 128 nodes per panel thus costs at most $900/(24\cdot128^2)<0.002300$ after summing lengths. This argument also works for the finite product.
3. **Infinite sequence.** At central frequencies from 1 to 1.415 the retained momenta lie between $2^{-10}$ and 1.415. For a small zero of radius $s$ the departure from one is at most $4s/|x|$. For a large zero use the phase-normalized factor, with departure at most $4|x|/s$. The discarded radii below $2^{-26}$ sum to $2^{-26}$ and reciprocal radii above $2^{26}$ sum to $2^{-26}$. Summing both signs and both tails by telescoping unit factors costs below 0.000130.
4. **Arithmetic.** Approximate $a$ by $(965925826+258819045i)/10^9$. Each component is below the exact value by less than $10^{-9}$ by the double-angle radicals, verified by integer squaring. In either ratio the error is at most $2|\Delta a|/\sin\theta$ by subtraction. The 106 factors together cost less than $2\times10^{-6}$. Multiply complex integers at the nodes, divide only to floor each component at $10^{-10}$, and use an integer square root to bound the modulus of the weighted sum to one millionth. The 0.000003 arithmetic allowance covers factor and component errors. The extra millionth for the square root is included explicitly.

Summing these allowances gives 0.031387. The [outward bounds](octaves-bound.csv) on multiple excitation probability are 0.904310620431 to 0.939207180156 in the first band and 0.955519080975 to 0.978057503100 in the intermediate band. They hold for any spectral probability within the specified bands. Doubling the first gives identical bounds. These are deliberately wider than the numerical integration errors.

## Reproduction and failed controls

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/octaves.py
python3 -B OpticalStates/octaves_plot.py
python3 -B OpticalStates/verify_share.py
~~~

From the root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No seed. The last command reproduced **47 tables and seven figures** from 40O–40U byte for byte in a fresh directory.

* [Predictions](octaves-data.csv) use uniform total-frequency probabilities. The primary solver integrates complex products on dyadic panels. A separate check sums arguments at equally spaced log odds, with the logistic Jacobian and different quadrature for the total. My first independent implementation gave survival 0.004655 instead of 0.076985. I traced it to the sign of the hole phase, corrected it against the conjugate action, and retained the incorrect sign as “wrong_hole”. The two corrected methods agree to $10^{-6}$ or better including the held-out angle $\pi/2$. The identity and translation columns use the exact constant-phase result.
* [Refinement](octaves-grid.csv) separates resonance count, fractional resolution, omitted endpoints and total quadrature. A truncation at five factors breaks octave symmetry and can give misleadingly small error at one frequency. [Band changes](octaves-bands.csv), [phase samples](octaves-phase.csv) and [monochromatic curve](octaves-curve.csv) are controls. An octave in the data uses two complete scaled bands. The scan points are not trials.

## A deliberately idealized test

Choose one incoming free-current excitation in the reference band, all other modes in vacuum. Use a calibrated asymptotic number measurement in the same current representation. On each independent launch score one for verified occupation at least two, zero for no excitation, one excitation, failed or unresolved readings. Preserve those categories separately. Summing over output ports is essential if the realization contains a known passive rotation. An empty or single-excitation record is the only ideal possibility after a 40T operation on vacuum or a single input, respectively. An ordinary quantum calculation for the chosen 40U operation gives the same high multi-excitation probability as the geometry.

The [primary cut](octaves-test.csv) is **six or more successes out of twelve** to reject ideal one-excitation preservation. The conservative target is 0.904310, midpoint 0.452155. With a 0.01 absolute mean bias budget, $\exp[-2(12)(0.452155-0.01)^2]<0.01$ for either one-sided error. Fewer would reject the specified high conversion probability under the power assumptions. This small count reflects the deliberately huge ideal contrast. It says nothing about how many trials calibration requires or how to realize such a junction.

Independently establish the source number distribution, vacuum background, genuine splitting versus detector cross-talk, low-frequency acceptance, line losses, finite acquisition window and number resolution. There is no positive lower bound here on each secondary frequency. A finite detector can miss an arbitrarily soft quantum. Without a bound on that missing weight the stated power cannot be claimed. The model is an infinite sequence of phase scales. No apparatus, local particle counter, experimental data or independently predicted departure from conventional field theory is provided.
