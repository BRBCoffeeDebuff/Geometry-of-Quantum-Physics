# Relative projection and optimal contrast for an exact linear reading

[Reader](spinread.md) · [Checks](spinread-check.md) · [Literature and protocol](spinread-protocol.md)

On the universal cover $\mathbb R\times SU(2)$, restrict to relative rotations $V\in SU(2)$. Each spin $j$ occurs with a possibly infinite multiplicity space. The desired $\Pi$ selects spin one and magnetic weight one, acting as the identity on its multiplicity space. In a diagonal convention
$$D(a)=\mathrm{diag}(e^{ia},e^{-ia}),\quad V=D(a)R(\beta)D(c),\qquad z=V_{11}=\sqrt t\,e^{i(a+c)}.$$
Take $a,c$ independent uniform angles on the circle. With $t$ uniform in $[0,1]$ this is normalized Haar measure $dg$. Indeed the first column is uniform on the unit sphere of two complex components, with two uniform phases from the sum and difference map, which preserves the uniform law. It determines the second column.

In the target representation the selected matrix element is $z^2$. [Standard group projection](spinread-protocol.md) gives
$$3\int\overline{z^2} U(V)\,dg=\Pi.$$
For example, averaging the intertwining action on a matrix unit gives zero between inequivalent spins and trace divided by dimension on equivalent spins by Schur's lemma. This gives precisely the displayed integral, first on each finite block then on the direct sum by boundedness.

Draw instead with density $2t$ relative to $dg$ and set the bypass reference so the controlled branch gains $e^{-2i(a+c)}$. This yields $2\Pi/3$ in the averaged amplitude. With [one bright bit](returnarm-proof.md) per trial,
$$P_+=1/2+\mathrm{tr}(\rho\Pi)/3.$$
Conventional pair optics predicts the same value $5/6$ by averaging the aligned amplitude $t$ with density $2t$. A single classical wave in the fundamental representation has zero mean score by angular integration, or 50% mean normalized bright intensity. The classical intensity formula supplies no binary detector model.

## Why the factor cannot be larger for this reading

Consider any randomized rotation with a setting-dependent reference phase, possibly reduced visibility, and one unweighted bright mean. Its amplitude measure $\mu$ has total variation norm at most one. Taking the Hermitian part amounts to replacing it by $\nu=(\mu+\mu^*)/2$, with $\mu^*(E)=\overline{\mu(E^{-1})}$. This also has norm at most one. If the real score equals $c\,\mathrm{tr}(\rho\Pi)$ for every state in every spin with $c\ge0$, all matrix integrals of $\nu$ equal those of $3c\overline{z^2}\,dg$. Matrix coefficients span a conjugation-closed algebra containing constants and separating points, by tensor products and the fundamental representation. Uniform density on the compact group and uniqueness of finite measures give equality of the measures. Thus
$$1\ge3c\int |z|^2\,dg=3c/2.$$
Equality is attained above. This optimum is for exact zero score in the whole complement, a single controlled group element and no fitted offset or weighting of the bit. One-sided bounds and other instruments are different questions.

The common phase generator $S=Q_1+Q_b$ acts on multiplicities and commutes with $\Pi$. Within the target line $Q_1-Q_b=2$, so $Q_1=S/2+1,\ Q_b=S/2-1$. Every spectral law of $S$ gives the same relative test for a state on that line. For example, twisting by an arbitrary real power of the lifted determinant changes $S$ by twice that power.
