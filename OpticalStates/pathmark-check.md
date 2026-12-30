# Independent checks of the path requirement

[Reader](pathmark.md) · [Proof](pathmark-proof.md) · [Literature and protocol](pathmark-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pathmark.py
OPENBLAS_NUM_THREADS=1 python3 -B pathmark_plot.py
~~~

[Integer branching](pathmark-roots.csv) checks the zero-weight bound by recursion over interlacing rows without using the raising-operator argument. All 129 nontrivial cases with integral centered highest weights in the selected grid pass, including dimensions over ten billion. Dimensions are counted, not allocated. The adjoint realizes the zero-weight fraction $1/(m+1)$.

[Independent wave matrices](pathmark-mixers.csv) use a seeded complex QR mixer, balanced Fourier splitter and identity at 3, 4, 7 and held-out 12 paths. A direct sum retains coherent forward and reverse components. Direct POVM probabilities agree with the first column intensities within $1.2\times10^{-16}$ against $10^{-9}$. [Small common shifts](pathmark-shifts.csv) retain perfect path identification while changing every absolute order. Seed 5226.

### Two attacks on the hypotheses

* Remove uncontrolled phases. The established [common-vacuum construction](pathmark-protocol.md) gives orthogonal vectors $v_i=m^{-1/2}|0\rangle\oplus(e_i-\mathbf1/m)$ under literal permutations. Their cost is $1-1/m$. A common half turn in the fundamental part changes the calibrated success probability to $(1-2/m)^2$. No different fixed measurement can be perfect for both families because some cross-label overlaps are nonzero.
* Replace the worst setting by a Haar mean. The mark $e_i\otimes\bar e_i$ ignores input phases and is perfectly distinguishable. For first-column intensities $p_i$, the off-diagonal tensor entries have absolute order cost two. The others cost zero. The cost $2(1-\sum_i p_i^2)$ peaks at $2(1-1/m)$ with mean $2(m-1)/(m+1)$ by the ordinary uniform complex-sphere moment. At three paths its **mean** ties the single mark. The [direct tensor sum](pathmark-data.csv) on 25,000 orientations per dimension agreed with the identity to $10^{-9}$ and the predicted means within 1.96 standard errors. It includes the three-path result 1.00108 with standard error .00162.

### Which direction?

Turn all paths by $\pi/2$ against bypass and compensate the control by $-\pi/2$. The forward amplitude then has sign plus and its conjugate sign minus. Bright probability equals the forward weight. To challenge a pure reversed mark, preselect at least **10 bright in 20** with independently verified total probability error at most .01 at both endpoints. Count missed launches as dark. Conditional size is below $1.7\times10^{-15}$ and pure forward power exceeds $1-1.6\times10^{-17}$. Reserve .025 for simultaneous calibration failure. Use independent phase, switch and control-bit calibrations, including a known orientation for the external clock. These two pure alternatives are sharply specified. The test cannot establish minimization, ideal performance at all phases, or a dimensional action scale.
