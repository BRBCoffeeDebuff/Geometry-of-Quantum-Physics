# 40Y · A matched pair of drives and a test

[Reader](chargecost.md) · [Derivation](chargecost-proof.md) · [Fixed comparison](chargecost-protocol.md)

## An equal-cost failure

In the notation of the proof choose a single active receiver direction $u=(\sqrt{.7},\sqrt{.3})$ by a constant output rotation. Compare

* A. $V_1(B,1)$ with $B(z)=(z-r)/(1-rz)$, $r=1/\sqrt3$.
* B. $V_1(z^2,1/2)$.

In A the positive coefficients of $B$ are $(1-r^2)r^{n-1}$ for $n\ge1$. There are no negative powers. The positive crossing block from the source has entries $(1-r^2)r^{i+j}$ for $i,j\ge0$ in the active receiver. This outer product has rank one and singular value one. Its conjugate crossing in the source produces exactly one hole. Summing the Fourier powers gives $\mu=S=1$ and $E=(1+r^2)/(1-r^2)=2$. Success here means one transfer, allowing higher levels. The probability of occupying the precise ground transfer in the proof is smaller.

In B two disjoint source levels can each move with probability $1/2$ to distinct receiver levels. Their Slater state factors over the two active pairs. Thus again $\mu=S=1$, $E=2$, this time with probabilities $.25,.5,.25$ for zero, one and two particles above the receiver edges. The two-particle trials give one in each receiver with conditional probability $2(.7)(.3)=.42$. The unconditional probability is .105. The [complete count table](chargecost-ports.csv) also includes both particles in one receiver. Both drives have the same left and right means .7 and .3. A mean current meter misses the distinction.

A drive with extra opposite phase wiggles on the receivers still gives mean one but adds neutral excitations. Counting particles above the edge can then differ from counting net transfer. A field with an empty sea gives no response in this particle-preserving model. A conventional prescribed coherent bosonic state with mean occupation one gives $1-2/e$ for two or more. A prepared single bosonic excitation gives zero. These sources are physically different. For the same fermion drives conventional free-fermion scattering gives exactly A and B. A classical continuous mixer gives the same mode rotation, but has no rule for integer charge records without a model of matter.

## Readout and rejection

Prepare independent filled rings or discrete copies at known angular spacing $\Omega$. Choose A or B before each launch in balanced random order. Use a source and two receivers with independent charge-sensitive spectrometers able to resolve two occupations in the same arm. Read particles above and holes below the reference on all three ladders. Archive all occupation patterns, blanks, saturation, invalid gates and missed starts. Reset and verify recovery on independently scheduled controls. The primary binary score is one for at least two registered particles above the two receiver edges together in a valid trial, zero otherwise. Keep the failures in the denominator. A two-arm coincidence alone does not implement this test. A continuously driven open conductor would also need an independent justification for its trial structure.

One primary contrast B minus A, predicted .25. With a combined absolute mean bias of at most .02, take **418 independent preparations per drive**. A difference of 53 or more positive scores rejects equality. A smaller difference challenges the calibrated pair prediction. Each one-sided Hoeffding error is bounded by $\exp[-418(.125-.02)^2]<.01$. See [cut](chargecost-test.csv). Other settings test the calculation and do not generate extra statistical decisions.

Calibrate level spacing, initial filling and temperature independently. Use prepared one- and two-particle inputs to characterize false positives, same-port losses, the energy range, dead time and inter-trial recovery. Even for an idealized independent efficiency $\eta$ without false positives, the predicted contrast becomes $.25\eta^2$. Efficiency alone must exceed about .9592 to fit the .02 budget with room left over. Bound omitted spectral tails and waveform errors separately, including the complex phase and input coherences. One can use estimates of state trace distance and effect norm errors plus invalid trial fractions on each arm of the comparison. No calibration risk is included in the Hoeffding figure. The finite-system discrimination test does not establish that nature minimizes the loop cost. There are no physical trials here.

## Replay and checks

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/chargecost.py
python3 -B OpticalStates/chargecost_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random inputs. Six tables and a figure reproduced byte for byte in a disposable directory.

* [Orbital propagation](chargecost-data.csv) transforms all matrix entries, applies the resulting convolution to occupied and empty incident orbitals separately, counts positive outgoing particles and negative holes, and weights each by its distance from the edge. Compare with squared speed from the boundary. All resolved filled cases agree to $10^{-9}$. The empty case intentionally violates the filled-state hypothesis. The repeat case applies the active rotation twice before the single output analyzer.
* [Convergence](chargecost-grid.csv) changes the number of retained levels and timing resolution separately. For the bent turn, retaining three levels recovers only .9273 transfers and 1.6406 energy units. At depth 24 the energy discrepancy is below $2\times10^{-10}$. A central time difference at 256 samples gives 1.996. Even 65,536 samples miss the $10^{-9}$ target. At 524,288 it passes. This check concerns the speed calculation. The spectral derivative converges much faster here.
* The [joint probabilities](chargecost-ports.csv) use a separate finite exterior product for polynomial loops with at most two shifts in either direction. Direct angular sums give the six positive rows reached from six occupied orbitals. Complete these columns to an isometry by factoring the missing Gram matrix into auxiliary rows. The auxiliary rows can change the unobserved wave but leave the reduced positive state unchanged. Sum squared minors over all six-row selections. The resulting blanks, singles and both-arm counts agree to $10^{-9}$ with a diagonalization of the measured correlation matrix. Negative probabilities at roundoff scale in inclusion-exclusion have no physical significance.
* [Near-optimum family](chargecost-defect.csv) uses the two separate active triples of the proof before rotating receiver axes. Here the event of one in the first and none in the second is exactly membership in $G$. [Charge enumeration](chargecost-lattice.csv) checks the supporting line over integer sectors. Neither grid replaces the analytic proof.
