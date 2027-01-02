# Three costs with different meanings

[Reader](blankprice.md) · [Checks](blankprice-check.md) · [Literature and protocol](blankprice-protocol.md)

Let the decoded history register $S$ have $m=2^k$ orthogonal values. Leave the recovered wave and any reference untouched by tensoring with identity. Require the same reset channel on every input, including inputs entangled with a reference. Assume a blank degenerate register $E$ with a ready vector $|\perp\rangle$ and $m$ mutually orthogonal writing states $|h\rangle$, a detector oscillator $D$ initially in the vacuum, and a store $B$ initially at level $L$. The two ladders have the **assumed** common energy increment $\hbar\omega$ and no zero-point contribution to changes.

### One minimum angle, arbitrary statistics

Work in the interaction picture. For any probability vector $p$ on $0,\ldots,L$ define orthonormal families

$$
u_h=|h,\perp,0,L\rangle,\quad
v_h=|0,h\rangle\otimes\sum_{j=0}^L\sqrt{p_j}|j,L-j\rangle
$$

in order $S,E,D,B$. The two families are orthogonal even for the input already blank. The controller

$$
G=i\sum_h(|v_h\rangle\langle u_h|-|u_h\rangle\langle v_h|),\qquad
H_{\rm c}(t)=\hbar f(t)G
$$

commutes with the bare energy. Choose $f\ge0$ in inverse seconds with integral $\pi/2$ and vanishing endpoints. Exponentiation gives $u_h\cos\theta+v_h\sin\theta$ with $\theta=\int f\,dt$. Thus $S$ is blank, its complete input including entanglement has moved to $E$, and the joint detector and store state is independent of that input. The probability of detector number $j$ is $p_j$. Exactly $j\hbar\omega$ moves from the store, so the deposited oscillator action $\Delta E_D/\omega$ is $j\hbar$. Neither the reset nor the choice of frequency sets $p$. Reversing the whole unitary also undoes the deposit.

Define the **control length in action units** by

$$
\mathcal A=\int(\lambda_{\max}(H_{\rm c})-\lambda_{\min}(H_{\rm c}))/2\,dt.
$$

This length is $\pi\hbar/2$ because $G$ has eigenvalues $\pm1$ on the active pairs and zero elsewhere. It is minimal for this exact reset with fixed ready auxiliaries and an orthogonal nonblank input. In the interaction picture the free Hamiltonian must preserve the blank subspace. A nonblank input must reach an orthogonal subspace. For any pure path the ray speed is $\Delta H_{\rm c}/\hbar$ by projecting the Schrödinger derivative perpendicular to the ray. Its integral bounds the endpoint angle $\arccos|\langle\psi(0)|\psi(T)\rangle|$ from above, and the standard deviation is at most half the spectral width. Purifying an initially mixed auxiliary gives the same lower bound. The argument is a standard quantum speed limit. The length uses $\hbar$ in the evolution from the start.

This global length can clear an entire register for the same price as one bit because transitions are simultaneous on orthogonal sectors. The construction assumes unrestricted many-body control. Charging separate local swaps by summing their widths would instead give $k\pi\hbar/2$ for that implementation. Neither accounting describes a universal amount delivered to a detector. The interaction is externally scheduled. The construction conserves bare energy throughout and has zero interaction energy at both ends. It gives no cost model for building or timing that controller.

### What actually needs disposal?

For a uniform uncorrelated record the blank $E$ gains $k\ln 2$ nats of entropy. This is transfer to a prepared resource. Restoring that resource while keeping all other auxiliaries unchanged is impossible with a closed unitary on an unknown record. Orthogonal inputs must have orthogonal global outputs. With a usable copy $C$, a reversible subtraction $|h\rangle_C|h\rangle_S\mapsto|h\rangle_C|0\rangle_S$ instead clears $S$ without erasing $C$. The same transformation works coherently by linearity.

For thermal disposal, take an initially independent Gibbs bath at positive temperature $\Theta$, no side information used and a global unitary. In nats,

$$
\frac{Q_{\rm bath}}{k_B\Theta}
=S_{\rm in}-S_{\rm out}+I(S':R')+
D(\rho_R'\Vert\rho_R).
$$

This is [Reeb and Wolf's equality](blankprice-protocol.md), obtained by substituting the Gibbs logarithm and using conservation of joint entropy. A full-rank finite bath and full-rank input cannot give an exact pure reset by rank preservation. The entropy bound for a uniform bit is a limiting heat inequality. It specifies neither an oscillator frequency nor an individual heat value. A finite example swaps an independent uniform bit with a Gibbs bit at gap $a k_B\Theta$. Its error is $e=1/(1+e^a)$, bath heat in thermal units $a(1/2-e)$ and entropy removed $\ln2-H_2(e)$, with $H_2$ in nats. Work or a matching input gap is needed for that swap. The identical sink marginal in the controller family permits identical subsequent disposal when the same side information is available. Changing $p$ can still change the costs of recycling the detector and store.

### Decision

The claim that a perfect history reset and the shortest control length select an individual action deposit is false. The free choice in this counterexample is the coupling to the output and the separately available blank. The hypothesis that the detector is the sole outgoing information carrier requires a different comparison.
