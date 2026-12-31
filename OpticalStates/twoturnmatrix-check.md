# Cross-checking the two-turn formula

[Reader](twoturnmatrix.md) · [Proof](twoturnmatrix-proof.md) · [Literature and protocol](twoturnmatrix-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twoturnmatrix.py
OPENBLAS_NUM_THREADS=1 python3 -B twoturnmatrix_plot.py
~~~

[146 rows](twoturnmatrix-data.csv) · [Code](twoturnmatrix.py) · [Plot](twoturnmatrix_plot.py)

**Two routes.** Differentiate both prescribed matrix factors and integrate the local phase-speed matrix and the two squared speeds on the boundary. Independently propagate negative-frequency inputs in time using the finite occupied-level method of [57R](oneturnmatrix-check.md). For each Pauli analyzer compute the two channel number product from the conditional positive projector $Q$ after requiring no holes. The value is $\operatorname{tr}Q_{11}\operatorname{tr}Q_{22}-\|Q_{12}\|_F^2$ from the occupied two-by-two determinants. Multiply by the probability of no holes, keeping all trials. In the full two-charge sector this counts precisely a split with no extra pairs. On a finite window it is a converging diagnostic. For the independent photon check, interfere the two arrays of temporal coefficients at a balanced splitter and square the norm of the resulting split amplitude.

The table gives both zeros, squared channel overlap, modulation strength, mesh, ladder depth and temporal squared overlap. Then come determinant of the mean, clock energy, mean squared total speed, ratio, predicted three-basis mean and direct measurements. Clean is probability of no holes. Photon applies only to perpendicular channels without added modulation. Angle in the sweep is in half periods. The spectral depth and mesh studies are separate. Depth zero denotes the boundary calculation only. No random trials enter these rows.

The six undistorted examples agree within $10^{-8}$ at depth 48 and 512 angles. The noncommuting example $a=.32+.44i$, $b=-.41+.13i$, $t=.38$ predicts .63858747. Its measured-basis calculations are approximately .64788121, .64788121 and .62000000. The repeated-root tilted case gives .73333333. Parallel channel factors have a mean split of one third. This tests the two limits where assuming orthogonal sources could be misleading.

**Failure kept.** With opposite roots and an extra factor $\exp(.3i\sin(3\theta))$ in the first row, the winding stays two and the cost rises to 2.090746. The formula yields .748668 but the direct calculation gives .740836. No-hole probability falls to .955160. A clock average on its own does not justify assuming two clean particles.

**One proposed contrast.** Prepare the two ideal electron drives with coincident or opposite roots on identical independently reset ladders. Use the balanced analyzer in the known input frame. Read all levels on both sides and score one only for exactly one excess on each side with no holes and a valid record. Include all other outcomes as zero. Expect means 1 and .68. Independent calibration has to bound each mean bias by .02 including waveform, phase, temperature, interactions, electron efficiency, level range, timing, recovery and false triggers. The source must compensate the injected charge. The pulse overlap, splitter and detector behavior must be checked independently. An electronic noise trace would require its own conversion to individual counts.

Use 256 independent starts per arm. Reject equal ideal rates if the first minus second score mean exceeds .16, or challenge the specified contrast if it is at most .16. With the stated bias bound the worst margin is .12, giving either one-sided probability at most $\exp(-256\cdot .12^2)<.0252$ by Hoeffding. This conditional bound omits calibration risk. No other arm or comparison enters that decision. There are no new observations. The photon numbers in the illustration are ideal theoretical rates with independently specified one-photon inputs. They are not a proposed threshold-counter test.
