# An exact three-layer phase circuit from a pair of complementary angles

[Reader](pairplates.md) · [Checks](pairplates-check.md) · [Literature and protocol](pairplates-protocol.md)

Use normalized two-boson occupation states on three modes. Let $T_{jk}=\exp(-2\pi\mathrm{i}jk/3)/\sqrt3$ be the one-particle change from wave indices $k=0,1,2$ to path indices $j$. Start in the wave basis on modes 0 and 1, with mode 2 vacant. The desired isometry for the ordered inputs $00,01,11$ has matrix $T$ on the three bunched output rows and zero on split rows. Thus its columns are
$$
b_r=\sum_{j=0}^2 \exp(-2\pi\mathrm{i}jr/3)|jj\rangle_{\rm path}/\sqrt3,\qquad r=0,1,2.
$$
The opposite switch changes the sign of the middle input by a passive delay.

### Reduction to three planes

Express each $b_r$ in the wave occupation basis. Summing three roots of unity leaves only wave pairs with indices adding to $r$ modulo three. In the plane with $r=2k\bmod 3$ use the repeated wave pair $|kk\rangle$ and the mixed pair on the two other modes. In that order every target is the same real vector
$$
b=(1,\sqrt2)^T/\sqrt3 .
$$
The initial column in the plane is $a_k=(1,0)^T$ for $k=0,1$ and $a_2=(0,1)^T$. A common nonlinear phase $v$ on all path coincidences acts on each plane by $B(v)=I+(e^{\mathrm{i}v}-1)bb^\dagger$. It gives this phase when **both** photons are in the same path.

### Exact settings

Take
$$
\beta=2\arcsin\sqrt{2/3},\qquad u=\arccos(3/4),\qquad
\tau=(u,u,-2u)/3.
$$
Apply $B(\beta)$, then a diagonal wave-pair phase to be specified, then $B(\pi)$, then ordinary wave-mode delays $\tau$. These last delays act in plane $k$ by $D_k=\operatorname{diag}(e^{2\mathrm{i}\tau_k},e^{-\mathrm{i}\tau_k})$ because their sum vanishes. The physical output is in the path basis.

To find the middle phases, propagate forward one step and backward two steps.
$$
y_k=B(\beta)a_k,\qquad z_k=B(\pi)^\dagger D_k^\dagger b .
$$
For the forward step the transition probability is $(8/9)\sin^2(\beta/2)=16/27$. The first coordinate of $y_k$ therefore has squared magnitude $11/27,11/27,16/27$ in order. The corresponding squared magnitude in $z_k$ is
$$
(17-8\cos(3\tau_k))/27.
$$
Since $\cos u=3/4$ and $\cos(2u)=1/8$, these numbers agree. Normalization forces agreement of the second magnitudes too. Neither coordinate vanishes. Multiplying each entry of $y_k$ by the corresponding ratio $z_k/y_k$ solves all three planes exactly, with the actual output phases required for superpositions.

### What the controls require

There are six ratios. For each mixed wave pair $(i,j)$ choose ordinary delays $d_i+d_j$ equal to the phase of its ratio modulo $2\pi$. The three equations are invertible. On doubled wave mode $k$ supply an additional nonlinear phase equal to its ratio angle minus $2d_k$. It can be represented by $\exp[\mathrm{i}\chi_k n_k(n_k-1)/2]$. Only self-Kerr shifts and passive controls are needed in this ideal fixed-number description. The two common path plates use the same formula with $\chi_k=\beta,\pi$ respectively. No ancillary particle is used.

By [52G](phasewall-proof.md) at least two diagonal operations are necessary. This proof gives an upper bound of three. Counting operations is distinct from [52F's spectral length](pairturn-proof.md). For example, executing the three principal positive phase shifts at constant rates on separate time intervals, charging the Kerr terms alone, gives length $(\beta+\max_k\chi_k+\pi)/2\simeq3.2342$ radians. The optimal arbitrary generator required only 0.9553. We do not minimize the charge over decompositions of this circuit.

The mechanism uses the full two-photon sector, symmetric composition, ideal phase response and the squared-amplitude rule. A real medium may scatter into unwanted temporal or polarization modes, distort the pulse, saturate, decohere or absorb it. This construction supplies no bound on such material effects.
