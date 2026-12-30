# Joint records from a three-group quantum cover

[Reader version](doublezero.md) · [Prior result](doublezero-protocol.md) · [Numerical checks](doublezero-check.md)

## What marginals miss

Write $E_i$ for each original receiver's event, $K=\sum_i1_{E_i}$ and $p_i=\Pr(E_i)$. The [45F](fourports-proof.md) argument gives the marginal rate and exclusivity **within** an output split. It cannot fix the coupling of outcomes across different outputs. For $\sum p_i\le1$, draw one uniform variable. Disjoint intervals of lengths $p_i$ realize the exclusive law, nested intervals starting at zero realize overlaps $\min(p_i,p_j)$, and independent uniforms give overlaps $p_i p_j$. Inside each occupied original output, assign one descendant according to the calibrated splitting fractions. All group tests within each port still pass. Each marginal may be made independent of every choice of splitter in the other port. No Bell-local account of settings determining $p_i$ is implied.

Indeed
$$
 \sum_i p_i-\Pr(K\ge1)=E[(K-1)_+]\ge\Pr(K\ge2).
$$
Thus equality of the union with the summed marginals is necessary and sufficient for exclusivity. If the latter sum is calibrated by a lossless device to $c$ and invariance of the all-blank rate against the all-bright single-port control is independently known, the distribution is fixed. Outcomes are port $i$ with probability $p_i$ and blank with probability $1-c$. Exactly one requires $c=1$. In this comparison blank invariance is already equivalent to what is wanted.

## One apparatus without a prescribed union

Use three independently shuttered groups with complex contributions to two monitored output modes
$$
 X=(x,y),\qquad A=B=(-x,0).
$$
Additional outputs are allowed. Write $C(S)=\Pr(E_L\cap E_R\mid\text{setting }S)$, where the condition is controlled before a launch. The following is the three-element case of [Surya and Wallden's Lemma 2](https://arxiv.org/pdf/0809.1951#page=8), with a finite-error version. For the standard third difference $I_C$, rearrangement gives
$$
 C(X)+C(A)+C(B)+C(XAB)
 = I_C+C(XA)+C(XB)+C(AB)+C(\varnothing).
$$
Each pair has one zero field. With perfect darkness there and on the blank, and $I_C=0$, all terms on the left vanish. With error, each of $C(X)$ and $C(XAB)$ is at most
$$
 |I_C|+p_L(XA)+p_L(XB)+p_R(AB)+C(\varnothing).
$$
Use measured marginal upper limits. No signed subtraction of background probabilities is required.

There is no vector-valued weak-probe limit to take here. Darkness of either detector bounds a coincidence directly. The joint path condition is independent of both separate path rules. For instance the independent-uniform countermodel on ideal powers has $C(X)=C(XAB)=|xy|^2$, $I_C=2|xy|^2$ and perfectly quadratic marginals. For a single excitation the joint condition is automatic under standard local number readout. For two photons the same equation fails in this layout. An assumption about the joint response has real content. Because $I_C$ contains $C(X)$, reporting a small measured third difference in the same apparatus is not an independent prediction of that rate.

## Exact optical cost for this layout

Absorb two constant output phases so $x,y\ge0$. Rephase A and B by $\pi$. A passive linear device would then have output $(3x,y)$ for a unit input. Necessarily $9x^2+y^2\le1$. A linear optical transfer has this constraint even if the physical shutters themselves implement no sign flips, since the transfer contracts every input mode vector.

For sufficiency on the boundary use path input powers $p_X=3x^2+y^2$, $p_A=p_B=3x^2$. These sum to one. Use output columns $X/\sqrt{p_X},A/\sqrt{p_A},B/\sqrt{p_B}$ in a two-row matrix $T$. The vector $(3x,y)$ is an eigenvector of $TT^\dagger$ with eigenvalue one. Its other eigenvalue is $2y^2/[3(3x^2+y^2)]\le2/3$ by the determinant. Thus spare inputs can complete the two rows using the positive square root of $I-TT^\dagger$. Complete to a unitary and redirect blocked paths. Scale down for interior points. Zero contributions can be omitted.

The largest equal target amplitudes are $1/\sqrt{10}$ each. The two-photon target coincidence probability is $2x^2 y^2$ for one occupied input mode and perfect counting. Maximizing this product gives $x^2=1/18$, $y^2=1/2$ and $C(X)=1/18$. Input path powers are $2/3,1/6,1/6$. This optimum is for the specified geometry. It does not bound arbitrary shutter designs.

An arbitrary weak two-component vector can play X as a single effective path in a purpose-built device. A prepared strong beam with both monitored powers summing to one cannot satisfy this same cancellation budget. Replacing the original beam by another realization of the same output vector and assuming identical **joint** probabilities would be a new context-independence premise. The counterexample above warns against identifying it with the separate marginal premise.
