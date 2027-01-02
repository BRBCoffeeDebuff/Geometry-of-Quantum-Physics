# Joint and independent readings

[Reader](commonclock.md) · [Proof](commonclock-proof.md) · [Literature and protocol](commonclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B commonclock.py
OPENBLAS_NUM_THREADS=1 python3 -B commonclock_plot.py
~~~

Requires the [53P finite amplitude table](gateclock-target.csv). [Grid checks](commonclock-grid.csv) use direct two-coordinate Fourier transforms on 32, 64 and 128 phases, then add probabilities along constant differences. The independent check measures three summed diagonals of the joint density and traces out the clock. The code verifies the full reflection commutes with total energy and realizes the desired table. A shift of the common time origin disappears by the fixed total. Dephasing the clock erases the nonuniform relative reading, keeping both marginal spectra fixed.

[Controls](commonclock-data.csv) separately vary dephasing, contamination by an off-sector basis state, and the separable common-phase mixture that saturates the penalty. For the ideal target direct diagonalization gives negativity .627526. The first two harmonics already certify at least .186172. [Additional tests](commonclock-random.csv) use seed 5318, random pure and mixed inputs with variable leakage, including 16 known product mixtures among 64 trials. Each bound is checked against a direct partial-transpose eigenspectrum at $10^{-10}$ tolerance. These are algebra tests with synthetic states. The graph clips negative lower bounds to zero.

### Proposed single primary score

A finite emulator must measure the predeclared energy sector and the relative phase on the same trial. A measurement resolving **which of the nine energies** each component had first would generally spoil this. Inside the selected sector, score $-\cos\theta-\cos2\theta$ in the redirected path at relative angle $\theta$ and zero in the first path. Score $-1/2$ outside the sector. Misses of unresolved origin must be retained with detector errors budgeted. The range is $[-2,9/8]$. A 32-outcome phase grid integrates the two required moments exactly for this finite model. The separable upper bound is zero by the proof. The ideal quantum prediction is .186172. Under combined absolute systematic bias at most .02, reject the separable bound above .093. With 4,220 independent launches the Hoeffding error on each side is below .01 for the two separated hypotheses. Monitor drive drift, dark counts, losses, preparation leakage, multiphoton contamination, accidental sector assignment and detector recovery separately. The .02 requirement needs independent validation, including off-diagonal matrix elements of the joint reader. No optional choice of signs or harmonic subsets on test data.

A joint reader that writes the intended distribution itself could pass without the desired input. This is a trusted quantum-state test. Classical relative phase, the resource of a phase standard, and microscopic evidence for a new dynamical law are separate issues.
