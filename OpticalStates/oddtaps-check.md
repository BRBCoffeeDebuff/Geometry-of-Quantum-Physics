# Testing the sparse sign conditions

[Guide](oddtaps.md) · [Proof](oddtaps-proof.md) · [Search](oddtaps-protocol.md) · [Numeric tests](oddtaps.py) · [Plot](oddtaps_plot.py)

In the [optical environment](README.md#replay), including mpmath, run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/oddtaps.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/oddtaps_plot.py
~~~

## Three ways of computing the events

Use $Q(z)=e^{-u}u^\gamma/\Gamma(\gamma+1)$ with $u=|z|^2$. At nonnegative integer power this is the conventional scan for exactly $\gamma$ excitations. For fractional tests it is a candidate function only. Integrating the angular cross term gives the modified Bessel series. Each radial moment is a gamma integral. Summation and Euler's hypergeometric transformation give
$$
 A(r)=\left(\frac{1+r}{2}\right)^{2\gamma}
 {}_2F_1\!\left(-\gamma,-\gamma;1;\left(\frac{1-r}{1+r}\right)^2\right),\quad
 A(0)=\frac{\Gamma(2\gamma+1)}{4^\gamma\Gamma(\gamma+1)^2}.
$$
A first exploratory implementation missed the factor two from integrating over the sum setting at zero. It gave the wrong value even for the blank and an impossible .25 for three occupied taps on two single excitations. Both controls are included in the corrected computation. In [the spectral formula](oddtaps-proof.md), direct transformation of the radial Gaussian gives $\phi(k)={}_1F_1(\gamma+1;1;-x/2)$ with $x=|k|^2/2$ and $d\nu=|\phi|^2 dx$.

* [Integration](oddtaps-integral.csv). Compare the scalar spectral integral to the spatial calculation at $r=0,1/64,1/16,.43$ with adaptive tolerances $10^{-7},10^{-12}$. The resolved differences are below $10^{-9}$.
* [Array results](oddtaps-data.csv). Evaluate alternating differences at 50 and 100 decimal digits. For the four integer powers from 0 to 3 independently allocate difference population $2j$ of weight $\binom{2j}{j}\binom{2n-2j}{n-j}/4^n$ for input number $n$. This is the binomial expansion of the balanced pair. Propagate the number of occupied bins one excitation at a time, killing paths entering the main output. Results agree within $10^{-12}$. Report an exact zero only when the event is impossible by the known total count, retaining the numerical discrepancy.
* For $\gamma=1.5$ the sign is positive at three, negative at five and seven. For the held-out $\gamma=3.5$ it is positive at seven, negative at fifteen. Agreement of both precisions on these signs is numerical evidence. The proof rules out all noninteger dark powers that fail smoothness, independently of the first failed order.
* [Kernel](oddtaps-kernel.csv). Compare numerical derivatives at $u=.05$ with the Laguerre formula and test differences at six spectral locations for each order including even values. The even high-frequency sign reverses. [Tail estimates](oddtaps-bound.csv) include the gain on sign errors and the conventional ideal event ceiling, recorded at extended precision for small rates. All checks deterministic.

## An estimate of actual cost

One decision only. Compare two independent one-excitation inputs with two independent two-excitation inputs using three taps at $R\in[.060,.065]$ and a main detector, all reporting in the same clock gate. Count main silent and all three taps firing, all input pairs in the denominator. Keep all other patterns and failed preparations. Common detection efficiency $\eta\in[.9,1]$, independent dark probability per gate per detector at most $10^{-8}$. Require independent calibration of splitter ratios, two-input indistinguishability, input populations, loss and recovery. Include extra light, crosstalk and spurious events beyond dark counts in a separate required upper bound of $10^{-8}$ per pair on false successes under the one-excitation hypothesis. This is a stringent prospective requirement.

Two excitations cannot fill three bins. Under the null the chance is at most $4\times10^{-8}$ by the three tap backgrounds and the extra allowance. For the reference, two indistinguishable pairs of excitations give difference outputs $0,2,4$ with weights $3/8,1/4,3/8$. Require at least .35 absolute weight in the four-excitation component after source and mixer errors. Counting only trials where all four reach taps and are detected, the chance is at least
$$
 .35(4/9)(.06\cdot .9)^4(1-10^{-8})>1.3226\times10^{-6}.
$$
This assumes the bins receive equal calibrated fractions or the corresponding lower bound on the allocation. The factor $4/9$ counts surjections of four objects onto three bins. Loss can increase apparent successes by hiding a report on the main path. [Exact no-dark comparisons](oddtaps-rates.csv) include that effect. Under ideal settings the two-pair probability is $R^4/6$.

Reject the one-excitation model for at least three successes in **6.5 million independent input pairs**. [Binomial tails](oddtaps-test.csv) bound the size by .00242 and miss by .00860. At six million the miss guarantee exceeds .01. Tests at larger orders and alternative powers are calculations only. The experiment is a cost comparison of two calibrated sources. It neither demonstrates the infinite sign family nor makes the fractional false model into a sampleable alternative. Conventional counting is simpler for distinguishing these inputs.
