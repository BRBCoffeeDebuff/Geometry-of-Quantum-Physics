# A six-point compatibility witness with a sharp chord bound

[Reader](sixclock.md) · [Checks](sixclock-check.md) · [Literature and protocol](sixclock-protocol.md)

Use the [51W preparation](triplet-proof.md), or a trusted orbit supported on orders $0,1,2$ with normalized component norms $x,y,z$ and mean at most $1/2$. Choose $\theta=l\pi/3$ uniformly for $l=0,\ldots,5$. The setting $b=0,1$ is independently fair. The three reported centers are $\phi_j+b\pi$ where $\phi_j=2\pi j/3$. After the report the candidate pair $\{\theta,\theta+\pi\}$ is disclosed. The prescribed score is correct exactly when $(-1)^b s_j(\theta)=1$, where $s_j=\operatorname{sign}\cos(\theta-\phi_j)$. No ties occur. Relabeling the three outputs adaptively after disclosure is outside the game.

### One line of phase geometry

For any effect, the probability on this orbit is a trigonometric polynomial of order at most two. Denote its first Fourier coefficient by $h$. On the six points the discrete mean of $s_j$ vanishes, the second harmonic drops out and the correlation with the probability is
$$
\mathbb E_\theta s_j(\theta)p(\theta)=\frac43\Re(e^{i\phi_j}h).
$$
This follows by summing the three positive signs and their opposites. For any POVM the sum of magnitudes of these coefficients is at most $xy+yz\le\sqrt6/4$ by the positivity and weighted arithmetic–geometric mean argument in [51X](polyclock-proof.md).

When the setting can select the measurement, the gain over chance is therefore at most $(2/3)(\sqrt6/4)=\sqrt6/6$. The three-mode Fourier bases with the indicated centers attain this on the 51W input.

For one common measurement with any classical record, precompute both reports $i,j$ (adjoin any independent coins). This is a nine-effect joint POVM. Conversely any such POVM is an admissible common record. If its coefficients are $h_{ij}$, the gain over chance is
$$
\frac13\Re\sum_{i,j}(e^{i\phi_i}-e^{i\phi_j})h_{ij}
\le\frac{\sqrt3}{3}\sum_{i,j}|h_{ij}|\le\frac{\sqrt2}{4}.
$$
No symmetry of this POVM has been assumed. The maximum chord joining two corners of one unit triangle is $\sqrt3$. This proof replaces the full [51Y optimization](halfturn-proof.md) by fixed, experimentally specified output meanings.

**Sharpness.** Take six equally spaced centers $\gamma_{ij}=\arg(e^{i\phi_i}-e^{i\phi_j})$ for $i\ne j$. Use rows $(1,e^{-i\gamma},e^{-2i\gamma})/\sqrt6$, whose columns are orthonormal. Each outcome stores an ordered pair and reports its first or second member depending on $b$. The first coefficient is $(xy+yz)e^{-i\gamma}/6$ for aligned input amplitudes, saturating both inequalities at the stated input. Thus the sharp common error is $(2-\sqrt2)/4$. The same apparatus can be realized as an isometry followed by a position readout. It requires no advance knowledge of the switch.

**Independent matrix check.** For fixed real amplitudes let $\rho_\theta$ be the rank-one input state. The reward matrices $R_{ij}=\mathbb E_\theta[(s_i-s_j)\rho_\theta]/4$ have zero diagonal, zero 0-to-2 entries and adjacent entries of magnitudes at most $\sqrt3 xy/6,\sqrt3 yz/6$. Therefore
$$
D=\frac{\sqrt3}{6}\operatorname{diag}(xy,xy+yz,yz)
$$
dominates every $R_{ij}$ by diagonal dominance. Its trace is the sharp common gain. This certifies the joint optimization without imposing a dimension bound on the stored classical information.

**Scope.** A common pre-existing classical label of the exact phase is a counterexample to any claim about all classical descriptions. The operational comparison is joint measurability on a trusted source. In particular the common detector is not allowed to retain a coherent copy and interfere it later. A normalized classical beam sent through the separate mixers and sampled once reproduces the ideal separate probabilities. A single photon in those same three paths under the Born rule gives exactly the same numbers. The prepared action and the one-event readout remain inputs.
