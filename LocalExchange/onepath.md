# 63V · Why one delay can single out action

[Index](README.md) · [Prior work and test design](onepath-protocol.md) · [Program](onepath.py) · [Data](onepath-data.csv) · [Direct propagation](onepath-direct.csv) · [Mesh](onepath-steps.csv) · [Replay](README.md#replay)

Send a pulse through two paths, delay one copy and recombine them. Red and blue can favor different exits. Give each exit its own copy of the same device. With enough stages, even a small difference in preference separates the colors into different groups of exits.

Suppose there is a stable quantity that adds up across those exits, with the same value for every observer moving along the beam. **It must be proportional to the pulse's action.** The square of the amplitude and the inverse frequency both follow. We never had to combine two independently chosen signals or assume a probability of clicking.

![Repeated delays separate bands unless they have identical phase responses. A competing conserved quantity fails after just one stage](onepath.png)

The flat gray line matters. One delay can make two colors look exactly alike. In the theorem it is the symmetry under rescaling that lets us shorten the effective delay. This is an ideal statement about freely propagating pulses and a family of conservation tests, with no claim about detector motion in [63U](scaled.md).

## Conditional theorem

Let $f(\omega)$ denote the positive-frequency spectrum of the **field** in [33Y](../ActionScale/boost-proof.md), with normalization $\|f\|^2=\int |f|^2d\omega$ equal to energy. The negative frequencies are fixed by reality. Take the union of complex $L^2(K)$ over compact intervals $K\subset(0,\infty)$, extending by zero. Fix one polarization. The scalar cost $C\ge0$ is subject to three conditions.

1. Time shifts $f\mapsto e^{-i\omega t}f$ and collinear boosts $D_a f(\omega)=f(\omega/a)$, $a>0$, preserve it.
2. On each such $K$, with some finite $L_K$,
$$
 |C(f)-C(g)|\le L_K(\|f\|+\|g\|)\|f-g\|.
$$
3. At one fixed delay $\tau_*>0$ for every input,
$$
 C(f)=C(m_+f)+C(m_-f),\qquad m_\pm(\omega)=(1\pm e^{-i\omega\tau_*})/2.
$$

Then $C(f)=c\int |f(\omega)|^2d\omega/\omega$, $c\ge0$. Conversely this works, since $|m_+|^2+|m_-|^2=1$, the energy stability bound holds with $L_K=c/\min K$ and the spectral integral is invariant by substitution. For a dimensionless cost, $c$ has units of inverse action. The domain excludes static components and the theorem gives no universal value of $c$.

The second condition is substantial. It controls small signals uniformly, including the very many weak outputs of a cascade. It implies a quadratic **upper bound** since the splitter gives $C(0)=0$. It does not assume a quadratic form, a parallelogram identity or even exact homogeneity. The third condition assumes the ideal linear optical transfer functions and additivity of costs over distinct output paths.

## Proof in three steps

**1. Separate frequencies.** Apply the third condition to $D_a f$, then undo $D_a$ on each output. This gives the same identity at $\tau=a\tau_*$, hence at all positive delays. Pick one with $\tau\max K<\pi$. The function $p(\omega)=|m_+|^2=\cos^2(\omega\tau/2)$ is strictly decreasing on $K$.

Take $u,v$ supported on two ordered intervals in $K$ with a positive gap. Denote by $u_j,v_j$ the two contributions to the same leaf $j$ after $n$ stages. For the smaller norm $b$ and larger norm $a$ at that leaf, condition 2 gives
$$
 |C(u_j+v_j)-C(u_j)-C(v_j)|\le L_K(2ab+2b^2)\le4L_K ab .
$$
Summing this inequality is legitimate because the same tree acts linearly on each of the three input waves. By condition 3 its left sides bound the original defect in additivity.

For nonzero $u$, the fractions $U_j=\|u_j\|^2/\|u\|^2$ sum to one by the splitter algebra. The total fraction at paths with $k$ plus exits is the average of the binomial weights $\binom nk p^k(1-p)^{n-k}$ against $|u|^2d\omega/\|u\|^2$. Similarly for $V_j$. This is a calculation of **field energy**, independent of any rule for individual events. Put a threshold for $k/n$ halfway between the two disjoint ranges of $p$. On the wrong side each total fraction tends to zero, for instance by variance at most $1/(4n)$ at each frequency. By Cauchy–Schwarz on each side separately,
$$
 \sum_j\sqrt{U_j V_j}\ \longrightarrow\ 0 .
$$
Therefore the original defect is zero. Touching intervals follow by trimming and condition 2. Repeating the ordered split at cuts gives additivity over every finite interval partition.

**2. Look at rectangles.** Write $x=\log(\omega/\omega_*)$ with an arbitrary fixed frequency unit. On an interval in $x$ of length $h$ let $f$ have value $z$, zero elsewhere. Its cost depends only on $h,z$ by boost invariance. By step 1 it is additive in $h$, hence $h\phi(z)$ by nonnegativity. The function $\phi$ is continuous by condition 2 on one fixed interval.

A time shift on a tiny interval centered at $\omega_0$ approximates multiplication by $e^{-i\omega_0t}$. The approximation error in norm is $O(h^{3/2})$ at fixed $t,z,\omega_0$, and either norm is $O(\sqrt h)$. After division by $h$ the cost error tends to zero by condition 2 on a common compact band. Thus $\phi$ ignores the phase of $z$. Repeat the same estimate for the smooth multipliers $m_\pm$. Varying the effective delay gives
$$
 \phi(z)=\phi(\sqrt p\,z)+\phi(\sqrt{1-p}\,z),\qquad 0\le p\le1 .
$$

**3. Calibrate the amplitude.** In fixed units put $G(r)=\phi(\sqrt r)$ for $r\ge0$. Choosing $|z|^2=r+s$ and $p=r/(r+s)$ shows $G(r+s)=G(r)+G(s)$ for $r+s>0$. Hence $G(r)=cr$. The desired integral follows on step spectra by step 1, and on all the stated inputs by density and condition 2. In [33G's convention](../ActionScale/boundary-proof.md) this same action is the minimum integrated squared slope of a harmonic surface with the time primitive of the field as boundary. No physical passage through a second time coordinate is required.

## Trying to break it

* **No boost symmetry.** Any bounded nonnegative frequency weight on a fixed band gives an additive quadratic alternative. Even a nonlinear coupling can hide. With $b=2\pi/\tau_*$ add $\lambda\int_0^\infty |f(\omega) f(\omega+b)|d\omega$ to the energy for $\lambda>0$. The two frequencies have identical splitter coefficients, so the cross term also conserves. Time shifts preserve it and Cauchy–Schwarz gives condition 2. Two narrow translated copies activate a cross term absent from either one alone.
* **No path conservation.** Try $B=(\int |f|d\log\omega)^2$. It is invariant and stable on each fixed band by Cauchy–Schwarz, and even scales quadratically with amplitude. With two equal log-width rectangles it drops to 0.93264 of its initial value when the output costs are added after one delay. Eight delays give 0.65726. Discard it as a conserved cost.
* **Zero delay.** The second output is identically silent and every cost vanishing at zero passes. Results for one nonzero delay rely on exact boost symmetry over all inputs. A finite device covering a fixed frequency interval needs separate calibration.

## Instrument and independent checks

Run **python3 -B onepath.py**. [Explicit complex paths](onepath-direct.csv) agree with the binomial grouping through depth eight to $10^{-9}$. At depth 48, [changing the spectral mesh](onepath-steps.csv) from 2,048 to 8,192 cells per rectangle changes either diagnostic by less than $2\times10^{-9}$. At depth 64 the [energy-pattern overlaps](onepath-data.csv) are 0.0002125 on separated bands, 0.848 on closer bands and 1 for an exact alias. A fourfold shorter delay resolves the alias to below $3\times10^{-10}$. A depth-64 tree is a calculation, not a proposed laboratory scale.

For the one-stage test use two unit-height rectangles of half-width 0.04 in log frequency centered at $\pi/3,2\pi/3$ in units reciprocal to the delay. Measure the incident and both complete output spectra. Standard classical optics conserves both energy and action at this stationary device. Quantum optics with a single excitation conserves the corresponding integrated norm. Test an **independently specified** meter for the cost, if available, against the three field calibrations. With each normalized total, incident and summed outgoing, known to absolute 0.01 including losses, spectral resolution, phase drift and repeatability, reject a mismatch above 0.04. The competing $B$ discrepancy of 0.06736 exceeds this cut even with the allowed errors. Computing action from the same spectra alone checks optics. It cannot establish that an unknown count process is measuring action.

**Assessment.** One occupied input suffices, replacing a second preparation with exact rescaling symmetry and uniform control of faint outputs. This explains why a boundary geometry is natural under these assumptions. Classical optics needs fewer premises to predict the observed splitting. Neither calibration of one click nor a probability law follows from this argument.
