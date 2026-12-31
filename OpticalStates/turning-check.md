# 37T · Which measurements can see the missing term?

[Explanation](turning.md) · [Proof](turning-proof.md) · [Screen](turning-protocol.md) · [Solver](turning.py) · [Plot](turning_plot.py)

## A phase-sensitive comparison

Use the unit tent primitive $f(x)=(1-|x|)_+$ and its translate $g_d(x)=f(x-d)$. Time units are one half-width and the squared height sets the action unit. Let $a=4\log(2)/\pi$ in these units, calibrated independently, and use $d=3$. The second law adds $\ell=1$ half-width of energy cost. The two real cross terms agree. The current gives zero imaginary part, the alternative .03066073.

Assume an additional ability to apply controlled displacements to a common memory of the temporal modes. This is a comparison of programmed signals, not a request to change the order of two past events. Use the conventional projective law

$$
D(f)D(g)=\exp[-i\operatorname{Im}H(f,g)/a]D(f+g).
$$

Compare the product $D(f)D(g)D(-f)D(-g)$ with a bypass. The rightmost operator acts first. Calibrate the reference sign and visibility with known in-phase and quarter-turn controls. Under ideal closure the relative phase is $\phi=-2\operatorname{Im}H(f,g)/a$. Read the positive outcome of a quadrature interferometer set for probability $(1+\sin\phi)/2$. Include failed closures and missed gates. Conventional quantum coherent modes give the current prediction in the stated units. A classical apparatus with an independently transported phase of the same area can copy the fringe. A purely real distance model alone makes no such prediction. See [29A](../LoopPhase/loop-protocol.md) for precedents.

At separation three the [specified alternatives](turning-test.csv) give .500000 and .46528658. Use 9,764 independent launches, comparing the fraction to .48264329. Higher favors the current and lower the extra energy cost. A tie is inconclusive. Give invalid gates the full interval of scores. A decision requires the interval to lie entirely on one side. With .002 absolute adverse bias for each model and directional risk .01 this is $\lceil\log(100)/(2(\Delta/2-.002)^2)\rceil$ for probability gap $\Delta$. No other setting has an assigned primary error budget. The result only compares two calibrated laws.

Check waveform transfer, relative phases, order-dependent apparatus offsets, dispersion, residual displacement, support of the time tails, visibility and recovery independently. Phase error contributes at most half its magnitude in radians to bias. Visibility error costs at most half its absolute change. Add waveform errors using the measured integrals and bound the effects of missed gates and reset correlations. Sharp bandwidth cutoffs can create an apparent phase between disjoint design pulses. If the allowance is unsupported, the numerical risk is invalid.

**An easier test exists.** With the common scale held fixed the isolated blank probability changes from .367879 to .038152. That measurement already distinguishes the two prescribed costs. Fitting the scale independently to each law on one pulse defeats that shortcut and changes the loop predictions. A second pulse width can instead expose the extra term since the sheet cost is dilation invariant and the energy contribution varies inversely with width. Only the real **cross** comparison on disjoint pulses is blind. There is no new experimental result.

## Independent numerical comparisons

* [Main table](turning-data.csv). With $w_j=(1,-4,6,-4,1)$ at $j=-2,\ldots,2$ and $z_j=\epsilon+i(d+j)$, the continued forms for the action and additional energy are $-\sum w_j z_j^2\log z_j/(2\pi)$ and $\sum w_j z_j\log z_j/\pi$. Use the branch from the right half-plane and continuous limits at zero. These formulas follow by integrating the identity $\int_0^\infty(e^{-zk}-e^{-k})dk/k=-\log z$ twice or once. Terms polynomial of degree at most two cancel. Independently integrate the positive-frequency transform of the tent pair directly below one and by sine and cosine tails above one. An ordinary piecewise integration of $f g'$ and $f'g'$ checks signs and dimensions. The tests pass $10^{-9}$. At delay .5 the current imaginary part is $-.625$ and the fringe .994049. Reversing the delay changes the sign. At zero both fringes are .5. A zero first displacement gives the same control.
* [Boundary limit](turning-limit.csv). At regulator $10^{-8}$, errors in $H$ are about $1.43\times10^{-8}$ at delay .5 and $3.07\times10^{-10}$ at delay 3. This regularization error differs from agreement of the limiting formulas. [Bandwidth](turning-band.csv) truncates frequencies separately. An initial oscillatory quadrature gave a roundoff warning. Composite Gauss rules of 24 and 40 points per panel, lengths at most 2, now agree to $10^{-9}$ on the truncated integrals. At cutoff 2 the current fringe at the primary setting would be .37999. At 1,024 it is .500000 to six digits.
* [Wrong continuation](turning-shift.csv). Continuing the displacement of already prepared Euclidean labels leaves a zero-delay norm of .06197 at center 1.25 and still smaller at later centers. The signal norm is .88254 at every center. Rotating the same argument after integration is not the operation in (2).
* [Stability](turning-stability.csv). Add $\ell^2 k^3$ to the weight $k$. The extra response at all separations of magnitude at least one is bounded by $6\ell^2/\pi$. At $\ell=.001$ this is below .000002 yet a Gaussian of width .001 has twice the original action. Dimensionless positive-frequency Gaussian integrals confirm the width law. The pulse family uses increasing bandwidth. There is no inference from a small numerical perturbation at a finite range of gaps to exact equality of the analytic kernels.

Run turning.py and turning_plot.py following [Replay](README.md#replay). All calculations are deterministic.
