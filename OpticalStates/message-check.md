# 39O · Operate the five-bit controller

[Reader](message.md) · [Protocol](message-protocol.md) · [Bounds](message-proof.md) · [Full data index](README.md)

## Reproduction

Use the [pinned environment and clean-copy convention](README.md#replay). From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/message.py
python3 -B OpticalStates/message_plot.py
~~~

[Construction](message.py) regenerates the six tables, including checks and examples. The [integer checker](message_cert.py) can also run directly on the three construction tables, without the numerical decomposition. No random draws or fit to test data. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 reproduced all seven outputs byte for byte. Different floating libraries could change the suggested rounded vectors. The proof uses the saved arrays. Run the checker with assertions enabled.

To send one specified past in a Python session inside OpticalStates use

~~~python
from message_run import encode, decode
levels = [1.0]*512 + [-1.0]*512  # newest first
word = encode(levels)
future = decode(word)            # earliest first
print(word, format(word, "05b"))  # 22 10110
~~~

The [numerical encoder](message_run.py) accepts 1,024 piecewise-constant input heights. The decoder needs only the index, a shared [library](message-book.csv), the first two response columns of the [arrays](message-rational.csv), two scales and a clock. The script precomputes the encoder filters on import for convenience. Each step height is 32 times its coefficient in the normalized bin basis.

For a general continuous signal, measure the first two functionals of $-L\Gamma^{-1}W^T C f$ from [§4](message-proof.md) with signed integrators. Their weights can be calibrated in advance from $C^*W$. Within each cell integrate $\log(a+x)$ in $x$ using $(a+x)(\log(a+x)-1)$ and subtract the age average. **Simply measuring past bin averages** implements these functionals only on the bin subspace. Either use the complete weights or bound the additional error. Use the closest Euclidean spot in the measured pair, with the first listed index on an exact tie. The bound allows ties and arbitrary changes of index due to errors up to the specified norm.

## Checks and failures

* The [worked cases](message-demo.csv) use a separate constrained Cholesky solve for the optimal 1,024-step output. The table reports excess over this finite optimum, a lower bound on excess relative to the unrestricted optimum in exact arithmetic. Both layouts are tested at zero error and at an added second reading of 0.0001. The full-domain proof handles all orientations of that error. The quiet and rapid-alternation controls would be better served by silence. There is no requirement that zero input select zero output.
* For the broken one-reading test take the second template in input space, remove its component along the centered first filter and normalize. The two signs give identical zero first reading. The script checks the residual below $10^{-12}$ and feeds the exact common reading to the decoder with the other direction disabled. One sign incurs about 0.000517 excess. Both signs would lose about 0.000227 against the grid optimum with silence. The [general one-reading obstruction](encode-bounds.md) does not depend on this example.
* [Equal widths](message-grid.csv) leave three of eight upper bounds above the target. The largest is about 0.00010633. This failure of certification leaves open whether those words work. A scale of 0.00343 on axis three failed the Gram bound and a residual allowance of 0.0004 was too small. An early formula using a plus sign for the third-axis square gave a peak bound near 0.000114. Equating the two endpoint losses gives the minus sign in §5. Rounding uniform strip midpoints down by half a millionth also broke the midpoint identity. The table retains exact half units. These were design checks. The proof of the final construction is uniform, independent of which layouts were tried.
* Neither a finite sample nor a high-resolution grid gives the lower or upper theorem. The [packing](message-pack.csv), [checker](message_cert.py) and [continuum remainder](message-data.csv) do. The number of templates, analogue computations, precision during integration and playback power are excluded from the message length.

## A possible instrument check

Use the calibrated signed transmission line and spectral controls of [39N](encode-check.md). Independently measure the blank, both signs of the unit step reversal, the 18 packing pulses and the fast alternating control. Gate all trials on a common trigger, retain saturation and timing failures, and log the five-bit index. Compare each response to the best feasible waveform found independently for that same measured input, with the energy price fixed at one eighth of the duration. Measure input and return energy, area, clock drift and the full spectral cost. Verify the grid waveforms actually launched, including finite rise times and low-frequency tails. A nonzero total area can invalidate the ideal cost.

The ideal bound leaves $\sqrt{0.0001}-\sqrt{0.000095}>0.000253$ in error norm. Allow 0.0001 in two-dimensional reading error and at most 0.00005 in $A$ norm for playback, including the independent calibration uncertainty. The nearest-point rule doubles the reading allowance. Any independently feasible competitor beating the controller by **more than 0.0001 after subtracting uncertainty** on a valid input rejects that implementation. The broken direction example has excess above the threshold by over 0.00041 on the grid. A paired cost uncertainty below 0.0001 would resolve it with ample margin. These are deterministic precision targets, not estimates of random noise. If only statistical bounds are available, predeclare simultaneous coverage over all 22 inputs and both layouts, for example by dividing the family error rate of 0.05 among 44 paired comparisons. A successful subset can never establish a worst-case guarantee. No laboratory data have been taken.
