# Field means compared with actual joint states

[Reader](darkcarry.md) · [Proof](darkcarry-proof.md) · [Literature and protocol](darkcarry-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B darkcarry.py
OPENBLAS_NUM_THREADS=1 python3 -B darkcarry_plot.py
~~~

[Code](darkcarry.py) · [Figure](darkcarry_plot.py) · [330 rows](darkcarry-data.csv)

Seed 55605. Each case constructs two orthogonal outgoing columns first. It applies the annihilator to each of the four superpositions, recombines their means and independently evaluates a Bell projection on the joint output, a one-photon projection and a reduced environment trace norm. All inequalities and resolved identities use absolute tolerance $10^{-8}$.

* 186 points on six blank levels scan the saturating isometries. An initial attempt to label the full angular arc sharp failed. Before the score reaches its maximum, the same score also admits a **smaller** one-photon amplitude on the other side. Only the descending branch saturates the guarantee. At the common endpoint the inverse square root calculation also lost about $1.3\times10^{-8}$ from roundoff. The numerical scan starts 0.001 of the remaining angle beyond that endpoint. The endpoint identity follows directly from the dot product in the proof.
* 120 random isometries use a three-dimensional unobserved register and six target levels, padded to twelve to check numerical invariance. Twelve attenuation and dephasing cases distinguish delivery and secrecy. The final twelve rows raise the physical occupation from 3 through 100,000, extending the basis along with it. Blank and signal means are photon numbers per launch. The rows are stress tests, not samples of experimental frequencies.

## One prospective decision

Use vacuum and a single photon in the same spatiotemporal mode, with phase-coherent control of the four superpositions. Test the output in the preselected target mode. Measure the real part of $a$ at the first two settings and the imaginary part at the other two by phase-locked homodyne in the convention $a=(Q+iP)/\sqrt2$. Calibrate relative phase, voltage scale, mode matching, preparation errors, photon backgrounds and loss separately. The target plane and channel must be common to the field measurement, number meter and independent test of one-photon delivery. Include all releases. Require verified tail bounds on blank energy and on the field estimators. A saturated detector with unknown out-of-range behavior cannot certify the needed mean. No finite distribution-free upper confidence bound for an unbounded nonnegative mean follows from a finite all-zero sample.

For a worked precision budget, require simultaneous 99% coverage over all estimates and systematics. Give each of four real field means at most 0.00025 absolute error, so the lower score is the observed score minus 0.0005. Require a separately certified upper blank mean of 0.001. For a score lower limit of 0.999 the one-photon floor is 0.9901369 and the entanglement floor is 0.9945635. Preselect the former. On independent one-photon inputs reject the common calibrated model only if the upper limit on exactly one photon lies below the computed floor. For an ideal binary monitor, 120,000 trials give a one-sided Hoeffding upper allowance below 0.0049 at error probability 0.004. Allocate the remaining 0.006 across calibrations and the other estimates. A field precision requirement is not a demonstrated experimental capability. Dark counts, time gates, loss, recovery, missed and multiple events all enter the number calibration.

Conventional quantum mechanics predicts these bounds. A classical field with an arbitrary counting rule has no specified counterpart of the four preparations. This check cannot favor a geometric extension over the quantum description.
