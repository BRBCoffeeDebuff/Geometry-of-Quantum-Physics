# Testing the memory that conceals a fluctuation

[Reader](selfreference.md) · [Precedents](selfreference-protocol.md) · [Proof](selfreference-proof.md)

## Proposed comparison

Use the two optical paths and the two-level optical reference of the [Choi trial](arcaddress-proof.md). Hold the energy stationary during the quarter-cycle rotation of receiver 1 at nominal energy $E$. After retrieval test the ideal entangled target, counting missing outputs and other failures on every launch. Compare a perfect receiver with the [specified fluctuating device](selfreference-proof.md) at $h=.2$. This test concerns one fault. The structural theorem needs both receiver controls and baseline.

The alternative gives mean local energies .9510565 and .0489435 in units of $E$ on the intended and other bodies. The intended body takes .7510565 or 1.1510565 with equal probabilities. Alignment of the two hidden records lowers the optical failure from .0527487 to **.00133588**. The separate local clock comparison at the same delay on the intended path would give .0258764. No conventional physical principle fixes the decoder alignment here. The example is allowed by the common-isometry model.

The [registered test](selfreference-test.csv) assumes at most .0002 absolute probability bias per model, including imperfect reference, preparation, alignment, energy zero, phase control, timing and optical readout. In **14,082 independent launches** reject ideal performance on at least eight failures. Otherwise reject the specified fluctuation. Directional binomial errors are at most .008395 and .009997. An independent bypass would require 256 trials at threshold two as a design sensitivity comparison. These are separate configurations, with only the first proposed for rejection. Calibrate on known energies and known joint optical states. Verify the energy account including capture work separately and exclude setting information reaching retrieval by another route. Without these controls the error guarantees need not hold. Predicted probabilities use standard quantum mechanics. There are no experimental observations here.

## Numerical audit

Run the [solver](selfreference.py) and [plot](selfreference_plot.py) in the [replay environment](README.md#replay) with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/selfreference.py
python3 -B OpticalStates/selfreference_plot.py
~~~

* [Coherent simulation](selfreference-data.csv) forms both storage columns and a common eight-dimensional unitary decoder. Compare the resulting projections with the closed formula within $10^{-9}$. The held-out deviation .0003 gives failure $7.60\times10^{-15}$, computed by the squared residual rather than cancellation against one. Removing the decoder phase alignment leaves energy distributions unchanged.
* [Moment programs](selfreference-lp.csv) minimize the summed local means over two arbitrary spectral laws subject to the complex overlap condition, on regular and held-out irregular spectra with zero and one included, seed 4619. The minimum is one to $10^{-6}$ at cutoffs 2, 5 and 20. The optimization is a relaxation of physical recovery. Perfect whole storage realizes the minimum. The proof handles arbitrary spectra.
* [Controls](selfreference-controls.csv) include a deterministic split, an incomplete comparison, an extra energy offset and signed contributions that preserve the total. Only the last two can pass both shifted probes with misassigned energy in this table. They violate the stated mean or positivity premises.
