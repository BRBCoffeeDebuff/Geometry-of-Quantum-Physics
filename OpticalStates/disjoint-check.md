# Counting checks and a four-path design

[Reader](disjoint.md) · [Proof](disjoint-proof.md) · [Literature and protocol](disjoint-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B disjoint.py
OPENBLAS_NUM_THREADS=1 python3 -B disjoint_plot.py
~~~

[Enumeration](disjoint-data.csv) covers all 1,533 diagrams through fourteen boxes with final row zero for 4–8 paths. The first method branches down to four coordinates by interlacing, then to three and two. Successive row-sum differences give the last two occupations. At each first spin degree, subtract adjacent second frequency counts two steps apart to recover second spin multiplicities. The independent method evaluates a Jacobi–Trudi determinant with zero, one and two active pairs. The two calculations agree in integers because for an irreducible dimension $D$ and character $\chi$,
$$4DP=D-2\chi(A)+\chi(AB).$$
All four choices of inversion of the two nontrivial pairs are conjugate. A separate weight count constrains all but the first entry to be equal, without calling the proposed fraction. The script asserts both dimension bounds, the disjoint-pair count and the resulting score for every type.

[Minima](disjoint-minima.csv) include the seven-path holdout. The smallest nonzero probability is exactly $2/[m(m+1)]$ in every size, including .0357143 for seven paths. On the nontrivial center-trivial types the minimum is $2/(m^2-1)$. The stronger count was checked after examining the initial minima. Its proof is independent of the survey. No multiplicity or random-sampling significance is assigned to these deterministic comparisons.

[Four paths](disjoint-four.csv). The two size-two lowering targets can coincide. Counting them twice would leave a proof gap. The repaired assignment and the symmetric cube check appear in the proof. The half-turn variant actually fails. In four dimensions $AB=-I$ for half turns and a representation of odd polynomial degree sees $U(AB)=-I$. The two commuting involutions then never both act by minus one. The symmetric cube gives zero there and .2 for quarter turns.

[Proposed comparison](disjoint-power.csv). Prepare independently and randomly orient a four-path signal on every launch, with no postselection. Use a separate control of the four alternatives and two balanced recombiners. Count all double-dark or unresolved records. Calibrate balance, switch action, coherence, random orientations and losses to at most .0005 total absolute rate error, with joint failure probability at most .025. This must cover the admitted types. Accuracy on the defining wave alone cannot certify it for unlimited frequencies.

For the null $\eta\ge.1$ the rate is at least .0095 including bias. Reject with **34 or fewer in 5,000** at conditional size below .02458, total below .05. At the ideal mark the adverse rate is .0005, giving miss probability below $7\times10^{-28}$. The same calculation can address $\delta$ only with the exact orthogonality premise. A small response alone permits an entirely unchanging source. The control measurement uses standard coherent optics and an assumed reader on the control. This is neither evidence for a new microscopic process nor a direct test of an absolute action unit.
