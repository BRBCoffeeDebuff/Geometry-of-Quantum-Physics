# The minimax experiment at a fixed optical boundary

[Explanation](darkmode.md) · [Literature](darkmode-protocol.md) · [Checks](darkmode-check.md)

## Statement

Use a known contraction $C$ on finitely many temporal modes, tensored with the identity on internal states. Other inputs are independent vacuum. The same passive channel is used on every launch. Include unavoidable uniform loss $\nu$ **before** any observer, so the accessible amplitude is $\sqrt\nu C$. No access to the environment, source purification or a setting change. Write $\ell=\lambda_{\min}(C^\dagger C)$ and $\eta=\nu\ell$.

Take iid inputs with arbitrary multimode density matrices whose total number law $p$ is in a specified class. Allow **all** such states for every $p$. For any fixed number of launches and any bounded decision loss depending only on $p$ and the decision, the optimized worst risk with unrestricted output measurements, including collective ones, equals the classical minimax risk for the same number of iid observations of

$$K\mid n\sim{\rm Bin}(n,\eta),\qquad n\sim p.$$

This concerns risks over the whole nuisance class. It does not assert sufficiency for identifying specified states. If only the final counters have efficiency $\nu$, the passive construction still works. The collective lower bound at that $\nu$ requires the loss be unavoidable upstream.

## Two simulations prove equality

1. Write $C=U\Sigma V^\dagger$ on its singular directions. For $\ell>0$ sort the output by $U^\dagger$ and mix each retained mode with vacuum with amplitude factor $\sqrt\ell/\sigma_j$. These are contractions. The full retained amplitude is $\sqrt\eta V^\dagger$. By [48K](collectone-proof.md) the generating operator in sector $n$ is $(1-\eta+\eta z)^n I$. Hence plain number measurement supplies the proposed experiment on **every** allowed state. Sorting followed by independent random thinning of the measured counts in each resolved mode also works. If $\ell=0$ discard all.
2. Restrict the source to mixtures of number states all in a single weakest right singular direction with a fixed internal state. With $n$ incident, a vacuum loss splitter gives a state diagonal in the transmitted mode's number basis with binomial weights. Given $K$, simply prepare $K$ quanta there and the vacuum elsewhere. This simulates the entire accessible quantum output. Thus any decision on the restricted subfamily, including a joint measurement across launches, can be reproduced by classically randomizing conditional on the list of observed $K$. Its worst risk cannot be smaller than the classical optimum. The same construction works with zero transmission, when the output carries no information.

Likewise no passive postprocessor can give a larger uniform survival, by testing its contraction on the weakest direction. This last norm argument alone would not prove the risk statement.

## Identification and conditioning

For $\eta>0$ the full count probabilities determine the input law even without a cap. The analytic generating functions obey $G_K(z)=G_n(1-\eta+\eta z)$ in the open unit disk, so equality on the image disk implies equality throughout. This is uniqueness only. Direct substitution at the point for $p_1$ may lie outside the power series' convergence disk. See [inverse loss literature](darkmode-protocol.md).

With support $0,\ldots,D$ and observed frequencies in the ideal probability limit $q_k$,

$$p_1=\sum_{k=0}^D c_k q_k,\qquad c_0=0,\quad c_k=(k/\eta)[-(1-\eta)/\eta]^{k-1}.$$

This is polynomial inversion and differentiation. A perturbation of total variation distance $\epsilon$ changes the estimate by at most $\epsilon(\max c-\min c)$. For small enough errors this constant is exact, even for physical pairs. Start strictly inside the input simplex. The triangular binomial matrix is nonsingular and preserves sums, so a sufficiently small transfer of output probability between the two extreme coordinates still has a positive inverse. The weakest-mode family realizes the same changes in quantum trace distance. Large local amplification is not an estimate of sample variance for a specific source.

If the actual counted one-body effect differs from $\eta I$ in operator norm by $\delta\le1$, the count law with cap $D$ differs in total variation by at most $1-(1-\delta)^D$. Diagonalize the actual effect, couple its Bernoulli trials to the ideal ones with shared independent uniforms, and average the probability of any mismatch over the spectral list. This allows coherent calibration errors. Dark events and non-independent registration failures require a separate allowance.

## Time and the boundary

At fixed zero phase with $M$ input times, $C e_t=(e_t+e_{t+1})/2$. Adjacent phases can be absorbed by diagonal input and output rotations on this line. Changing signs on alternating time slots conjugates $C^\dagger C$ into $I-C^\dagger C$. Hence the weakest transmission is exactly [the minimum lost fraction](collectone-proof.md), $\sin^2(\pi/[2(M+1)])$. The darkest direction is the alternating half sine. This links the minimax experiment to the time minimum with no new scale. As $M$ grows, $\ell$ is asymptotic to $\pi^2/[4(M+1)^2]$. At fixed $D$ the sensitivity grows as $M^{2D}$.

The proof requires a coherent temporal mode sorter, phase stability over the whole pulse and uniform action on the labels. It does not convert the boundary field to a unique bulk history. Phases refreshed independently of the source invalidate the fixed weakest-direction subfamily. A classical coherent field obeys the same matrix calculation, with a Poisson count law conditional on intensity under conventional semiclassical detection.
