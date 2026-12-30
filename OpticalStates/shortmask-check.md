# A half-strength repeat on the same memory

[Reader](shortmask.md) · [Protocol](shortmask-protocol.md) · [Proof](shortmask-proof.md)

## Proposed comparison

Use 49 paths, the [46U](anchorpaths-check.md) preparations and independent mean account, and two equally spaced circular patterns. The false device specified in [the construction](shortmask-proof.md) matches the ideal channels at $q=\pi/2$. Hold the input, capture and recovery fixed. Halve the coupling strength on the **first** row for a fresh maximally entangled reference trial, with the projection target recalculated for $q=\pi/4$. Check that the control adjustment cannot signal the setting to the decoder and that no other delay or coupling changed. Verify the new phase independently on known levels.

The predicted misses are zero and .0053705333. Allow .0002 absolute probability bias per hypothesis, including all preparation, phase, stability, losses and readout effects. In **1,623 independent starts**, three or more failures reject the ideal channel. Fewer reject this particular alternative. [The two exact binomial tails](shortmask-test.csv) are below .004472 and .009981. Include dark, lost, and incomplete returns in readout calibration and count missing trials after start as failures. This single preselected repeat does not rule out every other nonideal device. For the device matched at .01 radians a half-strength repeat gives only .00003386, already below the assumed bias. No physical trial was performed.

## Reproduction

Use the [solver](shortmask.py) and [plot](shortmask_plot.py) with the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No sampling seeds.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/shortmask.py
python3 -B OpticalStates/shortmask_plot.py
~~~

* [Distinct devices](shortmask-data.csv) include .25, .01, quarter turn, held-out .001 and .37 radians. A half turn also succeeds as a numerical extension outside the stated proof range. The program propagates each joint energy level, rotates the two components through a fixed unitary decoder and computes the Choi failure by the squared residual. Compare the Gram construction and the analytical mean against direct matrix calculations to $10^{-9}$. Numerical probabilities at the matched setting below $10^{-26}$ are residuals of a mathematical zero.
* [Levels](shortmask-levels.csv) record the weight and energy of each component at selected labels, indexed from zero. At .001 radians the endpoint high component has probability .00002618 with energy 7976.718. Replacing the matched decoder by a fixed real basis change or removing the high component while restoring a perfect baseline loses the match. These are separate controls.
* [Exposure scans](shortmask-scan.csv) hold each memory and its decoder fixed while the applied phase changes. Both rows agree in the example. Repeating on an independently tuned decoder would invalidate the comparison. Points on these curves are experimental settings, not sampled trials.
