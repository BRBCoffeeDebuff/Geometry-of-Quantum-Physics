# 40X · Falsification and scope

[Reader](chargeplane.md) · [Proof](chargeplane-proof.md) · [Fixed protocol](chargeplane-protocol.md)

## Three ways a broader claim fails

**Powers alone.** Let $S=R_{\theta/2}\operatorname{diag}(1,-1)R_{-\theta/2}$. It preserves the square lattice oriented along its eigenvectors. Its first column equals that of $R_\theta$ and the second column has the opposite sign. Every separate port power for either basis input agrees. The reference score is zero. Free output sign adjustments are a changed calibration. Even more simply, if the output axes can be chosen after the fact, the identity can look like any rotation.

**Extra axes.** For $n\ge3$ take the even lattice $2\mathbb Z^n$. Index the orthogonal directions by $j=0,\ldots,n-1$. The two vectors with entries $\sqrt{2/n}\cos(2\pi j/n)$ and $\sqrt{2/n}\sin(2\pi j/n)$ are orthonormal by summing roots of unity. A cyclic permutation by $k$ acts on their plane as $R_{2\pi k/n}$, with no leakage. Use $n=12,k=1$ for the primary target. Increasing $n$ gives arbitrarily good approximations to every angle, though a fixed finite grid still has a finite isometry group. The two observed combinations need not span a rank-two charge lattice.

**Passing only a sublattice.** For the square lattice consider a proper rotation $(a+ib)/d$ with $a^2+b^2=d^2$ primitive. The charges it takes to charges satisfy $ax-by=bx+ay=0\bmod d$. For $d>1$ the first equation fixes $y$ given $x$ since $b$ is invertible modulo $d$. It implies the second. Exactly $d$ of $d^2$ residue pairs work. The intersection lattice has index $d$. Conversely two linearly independent transmitted lattice vectors force rational matrix entries by inverting their coordinate matrix. Such rotations are dense by the rational half-angle parametrization. Exact 70/30 would require a rational square root of $.7$, which is impossible. The [exact search](chargeplane-index.csv) over increasing denominators shows how close a finite index can get.

| Power tolerance | $(a,b,d)$ of first admissible rotation | First power |
|---|---|---|
| .01 | (91,60,109) | .69699520 |
| .001 or .0001 | (1480,969,1769) | .69995120 |

This is arithmetic. The fraction of compatible residues is a probability only with uniform residue sampling. Neither a physical interface nor a survival probability for neutral probes follows from that count.

## One proposed decision

Use a single weight-one current excitation in a compactified chiral model, for example on a ring with angular frequency spacing $\Omega$ known from its speed and length. Entangle the two directions equally with a separate two-state reference in fixed orthogonal labels. Prepare a calibrated projection onto the state corresponding to a positive 30° rotation using an independent analyzer. Record target, complement, no response and invalid as exclusive outcomes, scoring one only for the target. Include leakage among failures. Do not divide by the probability of remaining in the current plane. No physical source or analyzer meeting these premises is demonstrated.

* An unrestricted neutral current rotation gives one, the compact rank-two symmetry class at most .75. Standard quantum predictions for the same respective algebras are identical to these. A classical linear field model gives the same two coherent columns and their squared normalized overlap if measured with phase-locked probes. A classical field has no entangled reference projection probability without an additional readout rule.
* [One cut](chargeplane-test.csv) at 183 or more successes out of 209 independent trials rejects the restricted class. Fewer reject the calibrated ideal rotation. With a separately established absolute bias at most .02 under each, the minimum gap to .875 is .105. Either one-sided Hoeffding bound is at most .00997. No decisions on the two other angles. Calibration risk is additional. A device in between can fail to match either model.
* Characterize relative signs, gain and temporal mode overlap with coherent probes of both inputs and their sums. Check the reference state and target effect with independent preparation and tomography, with dark, saturation and empty trials. Bound the sum of preparation trace distance, effect operator norm error, stray excitations and missing trial probability. A test of two labels alone cannot guarantee the model has only two charge directions. A successful exclusion challenges the conjunction of state choice, lattice rank, internal symmetry and readout assumptions.

## Reproduction

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/chargeplane.py
python3 -B OpticalStates/chargeplane_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, NumPy default generator seed 402026. Six tables and the figure reproduced byte for byte in a fresh directory.

* [Integer enumeration](chargeplane-data.csv) solves $A^t G A=G$ in bounded boxes, then changes to orthonormal coordinates. The skew basis of the same square lattice found only two elements for entries up to four, six at eight and all eight at twelve. Thus a fixed small box fails as a classification. [The angle plot](chargeplane-curve.csv) uses the ordinary square and hexagonal bases.
* [Enhanced cases](chargeplane-enhanced.csv) use QR sampling of complex matrices, direct conjugation of traceless diagonal generators and separately squared moduli on their coordinates. Discrepancies stay below $10^{-10}$. Counts 64, 1024 and 8192 test the code, never the sharp extremum. The two-factor example reuses the sample in cyclically permuted order. No independence inference uses these draws.
* [Controls](chargeplane-controls.csv) compute the reference projection in four dimensions. The small negative outside weights for exact symmetries are floating roundoff below $10^{-14}$. The attenuated rotation would pass perfectly if normalized on the surviving plane, but its actual score is .49.
