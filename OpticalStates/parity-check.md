# 36K · A joint comparison can see what two wave readings almost miss

[Picture](parity.md) · [Proof](parity-proof.md) · [Predeclared study](parity-protocol.md) · [Replay](README.md#replay)

## A finite distinction with an exact calculation

For **this experimental comparison** use standard optical theory. Put $a>0$ real, $w=2a^2$, $u=e^{-w}$. Prepare
$$
|C_\sigma\rangle=\frac{|a\rangle+\sigma|-a\rangle}{\sqrt{2(1+\sigma u)}},\qquad \sigma=\pm1 .
$$
The coherent amplitudes have squared magnitude equal to action divided by the calibrated unit. The two superpositions have even and odd occupation respectively. A single complex reference reading $z=x+iy$ has density
$$
Q_\sigma(z)=\frac{e^{-|z|^2-a^2}}{\pi(1+\sigma u)}
  [\cosh(2ax)+\sigma\cos(2ay)] .
$$
Subtract and integrate the absolute difference divided by two. Since the Gaussian average of $\cosh(2ax)$ is $e^{a^2}$, the total variation is at most $(e^{-a^2}+u)/(1-u^2)$. This also bounds the change in any event on two independent readings if only the second input changes, including events on the squared difference. But the ideal parity averages against a fixed even reference are exactly 1 and 0. Thus there is no uniform continuity from these separate histograms in total variation to the ideal signed average at unbounded energy.

For the joint test interfere $C_+$ with $C_\sigma$. Only the two opposite-sign coherent terms can contribute nonzero difference counts. At $n>0$ their amplitudes give probability
$$
p_n=\frac{u w^n}{n!}\frac{(\sigma+(-1)^n)^2}{4(1+u)(1+\sigma u)} .
$$
A count of $n$ has odd detected parity with probability $[1-(1-2T)^n]/2$ under independent thinning at efficiency $T$. Zero contributes nothing to this event. Summing gives
$$
P_{\rm odd}^{(\sigma)}=\frac{u[f_\sigma(w)-f_\sigma((1-2T)w)]}{2(1+u)(1+\sigma u)},\qquad
f_+=\cosh,\quad f_-=\sinh .
$$
The ideal gap .5 survives all finite separations. Small $a$ approaches the vacuum versus one-photon test. Loss makes the large-separation gap decay. At $T=0$ both readings vanish.

## Proposed measurement

For $a=2$ and $T=.95$ the [primary odds](parity-test.csv) are .13757541 and .36233219. Use an even reference, randomly selected known calibration inputs, then blind test launches from one fixed alternative. Lock the phases, combine equal spatiotemporal modes on a balanced splitter, and retain the total detected photon parity in the difference arm. Zero and every missed or overloaded gate must be accounted for. Above .2499538 odd fraction choose opposite signs and below it equal signs. For 189 independent evaluation launches, Hoeffding gives at most .01 directional error under either named point including at most .002 adverse absolute probability bias per point. No other setting is confirmatory.

Calibrate source amplitude and sign coherence independently, spectral and temporal overlap, relative phase noise, splitter balance, background, number resolution, saturation, window and recovery. Characterize number response with independent inputs. To first order near .95 the two predicted fractions change by about 1.80 per unit efficiency, so even .001 efficiency error consumes nearly all the allowance. Use the exact expression over an efficiency interval in an experiment. A launch register and an upper bound on misclassified parity are essential. Calibration uncertainty needs a separate budget. The risk bound assumes the stated total error can be secured. These observations would test particular preparations and readout. They cannot establish agreement of every possible histogram or decide between the converse and ordinary quantum theory.

## Independent checks

Run [parity.py](parity.py) and [parity_plot.py](parity_plot.py) as in [Replay](README.md#replay). No sampling or fitted quantities.

* [Count and phase-space calculations](parity-data.csv) and [integration grids](parity-mesh.csv). Multiply the two creation polynomials after the mixer and normalize each coefficient by its number-state factors. Separately integrate the product of two reference densities using four real Gauss–Hermite quadratures. To evaluate (1) write $x=(v+\sqrt r\,z)/\sqrt2$, $y=(v-\sqrt r\,z)/\sqrt2$ with $v,z$ now unit circular Gaussians. The Gaussian weights and Jacobian account for the external factor. Only the two squared signal polynomials remain. At nine nodes per real coordinate the radial and count expressions agree within $10^{-9}$, including the held-out .73 phase and complex coefficients. A missing factor of $\sqrt2$ in the difference term breaks the check. At $r=.6$ opposite signs of the vacuum–two superposition give 1.22815 instead of .6784. A generating function cannot exceed one there.
* [Number cutoff and loss](parity-counts.csv). Independently truncate each coherent superposition, mix in the number basis, and sum explicit binomial probabilities of detected odd counts. At cutoff 40 the odd rates agree to $10^{-8}$ absolute with the closed sums. These calculations assume uniform independent loss.
* [Separate readings](parity-cats.csv) and [integral refinement](parity-refine.csv). For each $y$ the sign of the density difference changes at $|x|=\mathrm{arcosh}(\cos(2ay)/u)/(2a)$ if $\cos(2ay)>u$. Else the sign is constant. Integrate in $x$ using Gaussian tails, then refine the remaining quadrature and domain separately from counting. The last two results agree to $10^{-8}$ absolute. The omitted tail above 10 is bounded by the Gaussian tail times the analytic envelope. At $a=2$ the total variation is .0117802. At 4 it is about $7.16\times10^{-8}$. The analytic bound proves the loss of uniform precision independently of numerical integration.
* The [signed control](parity-signed.csv) deliberately violates nonnegativity of one proposed overlap while preserving both histograms in [the specified family](parity-proof.md#two-failure-cases). No physical state or detector is claimed for that control.
