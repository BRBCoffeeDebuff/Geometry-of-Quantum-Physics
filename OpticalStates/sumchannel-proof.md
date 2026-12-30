# The leading cost for the entire measurement

[Reader](sumchannel.md) · [Comparison before calculation](sumchannel-protocol.md) · [Checks](sumchannel-check.md)

## What counts as success

In the [48B delay device](quietsum-proof.md), the history states $|q\rangle$ now range over every allocation of $k$ identical shifts of size $h>0$ in $M$ slots, $0\le k\le K$, with $K\ge1$ fixed. Put $A=Kh$. A coherent source controls the shifts and retains its labels. The meter and any protected partner start independent of it. The unused input is independent vacuum. No intervention is allowed until one outgoing stream has been lost. Then allow **arbitrary** processing of the remaining meter, partner and source. The poor man's solution of reading the sum directly from the source at that point must also undo the earlier disturbance.

Write $P_z$ for the projection onto histories with total $z$. Compare the actual channel with

$$
\mathcal L(\rho)=\sum_z P_z\rho P_z\otimes|z\rangle\langle z|.
$$

Demand half diamond distance at most $\epsilon$. Equivalently, for every input with any untouched reference system the two joint outputs must have trace distance at most $\epsilon$. Count mean incident meter excitation $n$ before the shifts, including padding. With the infimum taken over all such designs,

$$
\boxed{\lim_{M\to\infty,\ \epsilon\downarrow0}\frac{\epsilon}{M}\inf n=A^2/4.}
$$

The limit is joint, with no relation between the rates. This is a cost of **unavoidable earlier coupling**. With permission to skip the shifts and measure the source directly it would disappear.

## Necessity despite recovery

Take any consecutive block of $b\ge2$ times, denote the extreme histories $A{\bf e}_i$ by $|i\rangle$, and prepare $b^{-1/2}\sum_i|i\rangle|i\rangle_R$. Ignore the report. The ideal state passes a projection back onto itself with certainty. For the actual source channel $E$ this implies

$$
1-\epsilon\le b^{-2}\sum_{ij}\langle i|E(|i\rangle\langle j|)|j\rangle.
$$

For each pair, imagine measuring the lost stream by the [48B quadrature](quietsum-proof.md) for that pair. This commutes with recovery. At each outcome the absolute cross matrix element is bounded by the geometric mean of the corresponding diagonal elements by positivity of the joint output with a reference. Each diagonal element is bounded by the entire probability density for its branch. Integration gives an upper bound by the affinity $a_{ij}$ of the two lost distributions. The choice of witness can vary by pair since each experiment here bounds a single matrix element of the same unconditional channel. Diagonal terms are at most one. The average affinity over distinct pairs is thus at least $u=[1-\epsilon b/(b-1)]_+$.

For $s=|i-j|$, [48B §1](quietsum-proof.md) gives a position variance along $({\bf e}_i-{\bf e}_j)/\sqrt2$ at least $f(a_{ij})-s+1/2$, with $f(a)=A^2a^2/(1-a^2)$. This function is increasing and convex on $[0,1)$. Averaging, applying Jensen and summing the independent block projections as in 48B gives

$$
n\ge \lfloor M/b\rfloor (b-1)\,[f(u)-(b+1)/3-1/2]_+/2 .
$$

Take $b\to\infty$ with $b=o(\min(M,1/\epsilon))$. The average over reference tags prevents a replacement state from passing the test. Protecting every isolated two-state input via a trace bound alone would lose a factor in this argument.

## Construction and record errors

Use the [47Z plateau](onepacket-proof.md), $r=\lceil4h^{-2}\log(2/\epsilon^3)\rceil$ ramp steps on each side, $S=M+2r/3+1/(3r)$ and effective transmission $t=1-1/(2rS)$. In the corresponding single incident mode prepare a position wave proportional to $\cos(\pi Q/w)$ on $|Q|\le w/2$ and zero elsewhere, for $w=d/2$ and $d=h\sqrt{2/S}$. Its mean excitation is

$$
n_+=\tfrac12\{\pi^2/w^2+w^2(1/3-2/\pi^2)/4-1\}.
$$

Rounding the collected position to the nearest allowed sum gives a margin at least $d/4$ before independent vacuum noise of standard deviation $1/(2\sqrt{rS})$. Thus the worst probability of a wrong label is

$$
\delta\le2\Phi(-h\sqrt{r/2})\le e^{-rh^2/4}\le\epsilon^3/2.
$$

Here $\Phi$ is the unit normal cumulative distribution. The following step matters even for a highly degenerate label. Compare two isometries on a purified input. One coherently writes the rounded position bin into a fresh register. The other copies the true label, leaving the same full meters and source untouched. Their inner product is at least $1-\delta$ because different source histories are orthogonal and the correct bin projector contributes its probability. Dephase the register and discard both meter streams. Contractivity bounds half diamond error between these constructions by $\sqrt{2\delta}$ with no dimension factor.

For the second construction the only remaining error is a multiplication of density matrix entries **within** each total. As in [48B §3](quietsum-proof.md), squeeze each of the $M-1$ difference modes independently to position variance $V=A^2/[-2\log(1-\gamma)]$, momentum variance $1/(4V)$, where $\gamma=\epsilon(1-\sqrt\epsilon)$. With all real shifts, the multiplier is

$$
G_{ij}=e^{-\|q_i-q_j\|^2/(4V)}\ge1-\gamma,
$$

where $q_i$ indexes entire histories of the same total. The sum-mode displacement is identical within a total. Reading its output uses no difference-mode input.

## Exact norm for this dephasing step

For any real positive semidefinite correlation matrix $G$, the half diamond distance from the identity of entrywise multiplication by $G$ is

$$
1-\min_{p_i\ge0,\ \sum p_i=1}p^TGp.
$$

Indeed write any purified input as $\sum_i\sqrt{p_i}|i\rangle|r_i\rangle$ with normalized tags. The difference is isometric to $\mathrm{diag}(\sqrt p)(J-G)\mathrm{diag}(\sqrt p)$, where $J$ is all ones. It is traceless with at most one positive eigenvalue, being rank one minus a positive matrix. Its half trace norm is therefore its largest eigenvalue. In its Rayleigh expression replace the unit vector by its absolute values since $J-G$ has nonnegative entries. The products $x_i=\sqrt{p_i}|v_i|$ sum to at most one by Cauchy–Schwarz. Normalizing them can only increase $x^T(J-G)x$. Conversely every probability vector is attained by choosing $v=\sqrt p$. This proves the formula. The classical direct sum over totals takes the maximum of the individual errors by conditioning on each ideal block.

Consequently this step costs at most $\gamma$. Both errors together are at most $\epsilon$. The excitation cost is $n_++(M-1)(V+1/(4V)-1)/2$. Since $n_+=O_h(M+\log(1/\epsilon))$, this achieves the stated coefficient even if the ramps are longer than the signal. Such duration, squeezing, controlled interactions and ideal position readout are physical resources.

**Which input is worst?** For $V\ge A^2$ and total $z>0$, the uniform distribution on the $M$ extreme histories $z{\bf e}_i$ minimizes the quadratic form. For fixed $y$ on the simplex, the Gaussian in $x$ is concave there by its Hessian and $\|x-y\|^2\le2V$. Its average over extreme $y$ therefore takes its minimum at a vertex, with equal values at every vertex by symmetry. For the candidate distribution $p$, this says $(q-p)^TGp\ge0$ for every competing distribution $q$. Positivity of $G$ finishes the comparison. The exact error of this step is $(1-1/M)(1-e^{-z^2/(2V)})$. Zero total gives zero error. For strong noise the extremal claim [fails](sumchannel-data.csv).

This argument assumes a quantum source, a specified lattice of labels, quadratic probabilities and a particular scattering network. It derives neither a quantum of deposited action nor the selection of an individual record.
