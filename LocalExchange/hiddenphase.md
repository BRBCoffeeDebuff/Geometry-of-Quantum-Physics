# 65Q · One invisible phase changes which records can be undone

[Index](README.md) · [Prior work and test design](hiddenphase-protocol.md) · [Program](hiddenphase.py) · [Data](hiddenphase-data.csv) · [Trials](hiddenphase-trials.csv) · [Replay](README.md#replay)

Suppose we keep every answer from [the two readers](separatereaders.md), including all disagreements. We also send the returning light through any analyzer we like. Is that enough to predict how much interference we could restore if we kept one of the readers' memories under coherent control?

**No.** A half-turn applied to one of the four joint record strings is invisible in every such direct reading. It changes the best contrast available with one memory from .80 to .60. With the same fixed correction in both devices the contrast changes from .80 to .45. With control of both memories in this closed example the contrast can always be restored to one.

![Control of one register and control of both have different consequences despite identical direct readout maps.](hiddenphase.png)

The tests use separate runs. Once an observer has copied the bits into an inaccessible notebook, a controller no longer holds all the records.

## The smallest closed model

Assume an exit-preserving isometry $|s\rangle\mapsto|s\rangle|m_s\rangle$ for $s=+,-$. The two bit registers are initially pure and blank. There is no other output yet. The bit strings are measured in their displayed basis. Use the same probabilities as 65P and write $u=\sqrt{.625}$, $v=\sqrt{.175}$ and $w=\sqrt{.025}$. Arrange amplitudes with the lost bit as row and the accessible bit as column,
$$
 A=\begin{pmatrix}u&v\\ v&w e^{i\phi}\end{pmatrix},\qquad
 B=\begin{pmatrix}w&v\\ v&u e^{i\phi}\end{pmatrix}.
$$
For any input path density matrix $\rho$ the unnormalized returned state for string $j$ has entries $\rho_{st}m_s(j)\overline{m_t(j)}$. No entry depends on $\phi$. This proves equality of the **whole instrument** on the path, with both records retained as classical outputs. It includes path measurements with either or both records ignored. A test that superposes distinct record strings is outside that instrument.

Conversely the calibrated matrices for each string are rank one. In this closed model the two amplitudes on each string are therefore fixed up to a common phase. A global phase and one diagonal phase per bit remove three of the four phases. The invariant left is $\phi_{++}+\phi_{--}-\phi_{+-}-\phi_{-+}$. Local changes of basis on the accessible bit can be included in the recovery, and those on the lost bit cancel from its trace. Thus the displayed family covers the full range for this calibration.

## Derivation

Use equal path superpositions with four equiprobable relative phases and measure along the prepared direction after a fixed correction. No correction gives the real overlap $2uw+2v^2=.60$. [The known partial erasure result](hiddenphase-protocol.md) gives optimal deterministic contrast $\|A^\dagger B\|_1$ when the path and one bit are controlled. For this case a unitary applied to the accessible bit on the minus path acts by right multiplication of $B$ by its transpose $V$. The overlap becomes $\operatorname{Re}\operatorname{tr}(A^\dagger BV)$, maximized by polar decomposition. Arbitrary path processing cannot improve the four-phase mean by [29R, Sec. 1](../LoopPhase/patch-proof.md).

Here
$$
 A^\dagger B=\begin{pmatrix}
 .30&uv(1+e^{i\phi})\\
 wv(1+e^{-i\phi})&.30
 \end{pmatrix}.
$$
Its determinant is $.09-4uwv^2\cos^2(\phi/2)\ge .0025$. For a two by two matrix the squared trace norm is the sum of squared entries plus twice the absolute determinant. Hence
$$
 \boxed{C_1^2=.36+.28\cos^2(\phi/2).}
$$
The same applies to the other bit by symmetry. For the primary comparison fix
$$
 V=\begin{pmatrix}3/4&-\sqrt7/4\\ \sqrt7/4&3/4\end{pmatrix},
 \qquad C_{\rm fixed}=.45+.35\cos^2(\phi/2).
$$
At a quarter turn the optimum is $\sqrt{.50}$ and the fixed result is .625. The fixed operation can reduce contrast. Access is valuable only if we choose how to use it.

Control of both bits allows the inverse writing map, with contrast one. At $\phi=\pi$ **neither bit alone** can improve the contrast, despite the perfectly reversible global dynamics. Failure of one local recovery is insufficient evidence for irreversibility.

### Removing the closed-output assumption

Append an unobserved register that copies each string into orthogonal tags. All direct path and string statistics remain identical. Even with both visible bits the best contrast is now .60. In the inaccessible tag basis the two reduced densities are diagonal with the original probabilities. Their root fidelity is the unchanged sum of square-root products. The same optimum holds for one visible bit by monotonicity of available control and the option to do nothing. A physical loss of coherence and a coherent tag escaping forever are operationally indistinguishable to this laboratory. An alternative control changing the phase on just one input path changes the measured off-diagonal coefficients and is visible immediately.

All levels in the closed model may be degenerate. A common diagonal phase then requires a controlled interaction between the memories but no change in their free energies. It does not follow that the drives, cooling and reset cost nothing. A charged bit needs a compensating energy change somewhere else, and that extra system may act as a tag. A path-dependent rotation mixing unequal energy levels needs an energy reference or explicit energy exchange.

## Check and test

Run **python3 -B hiddenphase.py**, seed 65017. The program compares all four unnormalized path maps at 33 phases, evaluates both one-bit cuts and the two endpoint access cases by singular values, propagates the corrected amplitudes and searches over a rotation and its phase. The direct maps agree within $10^{-12}$, the optimum and circuit to $10^{-10}$ and the independent angle optimization to $10^{-7}$. The asymmetric half turn changes a direct map entry by .25. Classical amplitudes on these joint modes yield the same intensity weights. Producing a single mark uses the usual measurement postulate.

For each of zero and a half turn take 20,000 independent launches. Interleave phases, keep the same fixed correction, count all triggers and score invalid, late or multiple records zero. Include losses, purity of the blank, disturbance by accidental copies, coherent correction error, exposure of the secret phase, resetting and reference stability in .015 combined bias. On independent runs calibrate the direct maps by path tomography including the two quadratures of the coherence. Finite tomography needs separate confidence bounds before claiming those maps are experimentally equivalent. The primary test only checks equality of the corrected scores.

Reject equal scores for an absolute difference above .10. With individual scores in $[-1,1]$ the two-sided sampling bound is $2\exp[-20000(.085)^2/4]=2e^{-36.125}$ plus calibration risk. For the planned difference .35 the missed rejection bound is below $e^{-276}$. The [simulated scores](hiddenphase-trials.csv) were .8013 and .4487. The comparison tests coherent access to a phase, without identifying a unique physical history or a new law of quantum mechanics.
