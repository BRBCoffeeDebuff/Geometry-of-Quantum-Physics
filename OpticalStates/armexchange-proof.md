# A two-site return law from separate arm calibrations

[Reader](armexchange.md) · [Checks](armexchange-check.md) · [Literature and protocol](armexchange-protocol.md)

### Conditions

Let $q=1-p$, $0<p<1$. The incident state is $\sqrt p|L\rangle+\sqrt q|R\rangle$ with one energy unit, in product with a pure finite shared reserve $\chi$ of sharp total $K$. The two readers are fixed independent local isometries preserving each local total. Include all other initial degrees of freedom as pure product ground states. The terminal energy at a site counts **everything** except the returned share and is an integer number of nonnegative units. Assume perfect joint reserve return on this one coherent input. External marks will be introduced later. They do not feed back.

**Reference output.** Purity forces the global output $\Phi=\chi\otimes\phi$. Conservation gives one terminal unit and mean left energy $p$. Across the two laboratories the Schmidt rank is multiplied by two on input, so cancelling the same finite reserve rank on output gives rank two for $\phi$. The two energy sectors are orthogonal locally on both sides and both occupied. Each has rank one. Choose local basis phases so $\phi=\sqrt p|10\rangle+\sqrt q|01\rangle$ in the corresponding output vectors. All other records are included in those vectors.

Let $Q$ be the output image of the left input occupation projector under the local isometry, extended by zero. Put $\alpha=Q\Phi$ and $\beta=(I-Q)\Phi$. They are the unnormalized outputs of the two separate incident arms. The same $\alpha$ can be selected by the image of right input vacuum. Consequently both vectors lie within the product of the two local supports of $\Phi$. In particular the only local terminal vectors needed are the two above, though joint sectors 00 and 11 may occur in separate tests. This also follows from the unchanged local marginal on replacing the coherent input by the arm mixture. On the populated support $Q$ commutes with local total energy.

### Calibrations and projection

Use $z=p\,P(d_L=0\mid L)=q\,P(d_L=1\mid R)$. The equality follows because discarding the remote input kills phase coherence and the baseline marginal is $p$. Let $h=p\,P(11\mid L)$. Both are probabilities per launch in the classically allocated arm mixture. This definition of $2z$ records a mismatch of the **left** meter. Only with exhaustive exclusive receipts is it a wrong-port probability.

Contracting $\alpha$ with the initial reserve gives
$$
\langle\chi|\alpha\rangle
=\frac{p-z}{\sqrt p}|10\rangle+\frac{z}{\sqrt q}|01\rangle .
$$
Indeed the 00 and 11 terms have reserve totals $K+1,K-1$ and disappear. In 10 the coefficient is $\langle\Phi|\Pi_{R=0}Q|\Phi\rangle/\sqrt p$, equal to the mixture weight of left incidence and right vacuum, since those projectors commute. This weight equals $p-z$ as follows. On the matched input $\Pi_{L=1}\Phi=\Pi_{R=0}\Phi$. The corresponding expectation is $\langle\Phi|\Pi_{L=1} Q|\Phi\rangle$, in which $Q$ can equally be replaced on the ket by the right input vacuum projector. That projector commutes with the left receipt. Thus the weight equals $\|\Pi_{L=1}\alpha\|^2=p-z$. The other coefficient follows by subtraction. The analogous vector for $\beta$ is the difference from $\phi$.

### Time and phase geometry

Introduce normalized external vectors $e_L,e_R$ controlled by the incoming arm. The new output is $\alpha e_L+\beta e_R$, with tensor products understood. Write $D^2=\|e_L-e_R\|^2$. Squaring the two projected components yields

$$
1-F=D^2 z\left(2-\frac z{pq}\right),\qquad
P(11)=P(00)=D^2h,\quad
P(10)=p-D^2h,\quad P(01)=q-D^2h .
$$

For 11 the two baseline components cancel, leaving their difference times the mark. The marginals are fixed because the remote launch modes remain orthogonal. This fixes the remaining probabilities. For a phase change alone $D^2=2-2\cos\theta$. With timing offsets on a separate register of normalized spectral weights $w_a$, $D^2=2-2\sum_a w_a\cos(\theta+\omega_a\tau)$. Frequencies are angular frequencies, $\tau$ is a delay, and the phases are dimensionless. Changing the receiver itself or delaying a pulse through a frequency-selective absorber need not implement this intervention.

### Failure of identification

On a balanced input use a store uniform on four complementary level pairs $j=0,\ldots,3$. At the left site exchange $(1,j)$ with $(0,j+1)$ for selected $j<3$, and perform the complementary operation at the right. Matched amplitudes are equal in each block. Choose either one pair or all three. The separate-arm mismatch $2z$ is $1/4$ or $3/4$, but $h=0$ and $z(2-z/(pq))$ is the same. Return and the four energy rates agree for **every** mark. The algebraic ambiguity is the reflection $z\mapsto 2pq-z$ when both values are feasible. Arm calibration resolves it. No hidden trajectory was assumed.
