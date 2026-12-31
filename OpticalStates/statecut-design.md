# 50M · Frozen test of the candidate state witness

[Prior comparison](statecut-protocol.md) · [50L alternative](zeropair-proof.md)

After deriving and evaluating the candidate analytically, before computing its independent spectrum and sampling precision, choose the following single test. The confirmatory alternative for planning is the simple $d=1/3$ example, not a choice between two data sets. Use trusted real axes $Z,X$ after basis rotation.

* With probability $127/223$ ask $ZZZ$. For $j$ minus signs set $D=(1,2,44,128)_j$ and mark the trial with probability $(D-1)/127$.
* Otherwise choose the position $i$ of $Z$ uniformly, with $X$ at the other two sites. Set $M=(6\ \text{if}\ s_i=+1,\ -48\ \text{otherwise})s_j s_k$. Mark with probability $(M+48)/96$.
* Mark every invalid or missing triple. The state must be fixed before the fresh private choice. Do not route the input through a setting-dependent source. Reserve 0.01 for an independent calibration with systematic downward error in mark probability at most 0.0005. The proposed Pauli null floor before errors is $47/223$.
* Take 250,000 launches with no interim test. Reject in the lower tail at 0.04 with the corrected floor. Target at least 90% power for the ideal right-angle alternative. Test independent misses, axis errors and a quantum state saturating the floor. Calibration is a premise of the design. No experimental observations have entered it.
