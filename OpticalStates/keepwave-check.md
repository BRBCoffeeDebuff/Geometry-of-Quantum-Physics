# Two sign settings after one binary test

[Plain-language result](keepwave.md) · [Proof](keepwave-proof.md) · [Screen](keepwave-protocol.md) · [Calculation](keepwave.py) · [Plot](keepwave_plot.py)

Use the [optical environment](README.md#replay) from repository root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/keepwave.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/keepwave_plot.py
~~~

## Checks

* [Returns](keepwave-data.csv). Build the coherent input by a number recursion, zero its vacuum component and apply a displacement from a matrix exponential followed by the no-click weights $(1-\eta)^n$. Check a single occupied block, two parity blocks and independently resolved occupations. Compare to the analytic kernel below at strengths .01, .37, 1, 2.3 and 6 and the two signs plus a quarter turn. Input and displacement use the same calibration.
* [Cutoff](keepwave-cut.csv). At cutoff 12 and strength 6 the opposite-phase ideal verification differs by about .006. The input Poisson tail alone cannot bound truncating the displacement. At 112 the discrepancies for the single and parity blocks are below $10^{-9}$ in absolute probability. These are convergence checks for the displayed settings.
* [Mixed outputs](keepwave-matrix.csv). Factor independently drawn complex matrices into positive outputs with four ranks and dimensions, including a vacuum component in the leakage test. Seed 4601, 3,200 draws in all. Entries are maximum positive violations, zero when all samples pass. Check the two bounds at $10^{-9}$. [Constructive endpoints](keepwave-span.csv) independently realize both limits for 35 pairs of parameters. Neither test assumes a microscopic parity detector.
* [Strength curves](keepwave-scan.csv) cross-check the sign formula. Erasing the reference sign or keeping a complete odd-even label gives zero contrast. A quarter turn gives equal joint probabilities for the primary devices at all tested strengths. It is an ineffective control by itself.

## Apparatus and probabilities

Prepare a calibrated phase-stable single-mode coherent input $x$ of strength $t=|x|^2$ with an external launch gate. Apply a nondestructive empty-versus-occupied instrument. On a randomly chosen setting displace the transmitted field by $-g$ with $g=x$ or $-x$. Count the joint event **occupied and no click** in a threshold verifier of power efficiency $\eta$ and independent dark probability $\epsilon$. Use all launches. A missing or ambiguous flag must be retained and covered by the bias budget. Calibrate transmission and displacement separately, check vacuum, phase, recovery, gate alignment, leakage of the later setting and the full mode content of the returned pulse. The nondestructive projection is an engineered target. [Published photon survival experiments](keepwave-protocol.md) do not by themselves certify it.

Without dark events the no-click matrix element on coherent inputs is
$$
 L_g(a,b)=k(a,b)\exp[-\eta(a-g)^*(b-g)] .
$$
This follows by acting with the displacement on the coherent rays and summing the geometric detection weights in the number expansion. Applying it to $|x\rangle-e^{-t/2}|0\rangle$ gives $D_g=L_g(x,x)-2e^{-t/2}\Re L_g(x,0)+e^{-t}L_g(0,0)$. With a parity record replace $D_g$ by the average for $x,-x$ keeping $g$ fixed. The occupied quiet and click probabilities are $(1-\epsilon)D_g$ and $1-e^{-t}-(1-\epsilon)D_g$. For the empty branch they are $(1-\epsilon)e^{-t}e^{-\eta|g|^2}$ and the remainder of $e^{-t}$. These four cells sum to one. An inefficient quiet detector is **not** an exact projector on the test wave.

For the single block the difference in occupied quiet rates between the signs is
$$
 (1-\epsilon)(1-e^{-2\eta t})(1+e^{-2\eta t}-2e^{-t}).
$$
For both parity and complete number resolution it is zero. For the ideal verifier at $t=1$ the difference is about .34550. The leading risks are an unwanted phase tag and unequal path or verifier calibration.

## One prospective decision

Assume common $t\in[.98,1.02]$, $\eta\in[.8,.9]$, $\epsilon\le.001$. Bound the first positive factor involving $t$ at the smallest product and bound the second term by using the largest product for its positive exponential and the smallest $t$ for its negative exponential. The signal is at least .32328. Allow a further .01 absolute bias on each mean, including imperfect filters, mismatch between settings and all drift. This requires independent calibration. A common loss before the displacement is not generically equivalent to inefficient final counting on these states.

Randomly interleave 240 independent shots per sign with full recovery. Reject zero underlying contrast only when the difference of raw rates exceeds .16. The adverse null mean is at most .02, and the reference mean is at least .30328. Hoeffding gives one-sided bounds $\exp(-n g^2)$ for $n$ trials per sign at gap $g$. [With 480 launches](keepwave-test.csv) size is below .00906 and miss below .00725. The 220-per-sign design fails .01. Other strengths, angles and efficiencies are checks only. This single decision tests loss of sign information at one input. It cannot certify a unique instrument, calibrate the ideal saturation theorem or distinguish the model from standard quantum physics. No trials were run.
