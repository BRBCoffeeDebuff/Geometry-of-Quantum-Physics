# 87S · How much do the meters remember?

[Index](README.md) · [Prior work and test design](resolveall-protocol.md) · [Program](resolveall.py) · [Data](resolveall-data.csv) · [Trials](resolveall-trials.csv) · [Inversion](resolveall-inverse.csv) · [Box checks](resolveall-box.csv) · [Replay](README.md#replay)

**An ideal array can reveal the continuous shares locally.** With three detectors there are two independent input shares. Almost everywhere, reading any two of the three deposits tells you how both shares have changed near a known preparation. It can take extraordinary precision. And if you have no idea where you started, a second answer may fit just as well.

![Large-frequency face checks outside the physical domain and sensitivity of different physical pairs](resolveall.png)

For 60/30/10 at $T=8$, move (.200,.350,.450) to (.201,.349,.450). The first two readings shift by .00003592 and .00011650. Starting nearby the numerical inverse recovers the new shares within $1.3\times10^{-11}$. Starting farther away it finds (.31560,.32423,.36017) with the same two readings to numerical precision. Port 3 differs by .00732. A third initialization fails to converge. The second solution is numerical evidence, separate from the theorem below.

## Claim and immediate consequences

For [the given pulse](../PhaseRouting/README.md), any fixed normalized positive gains and **every** finite $T>0$, let $G$ list any $m-1$ of the $m$ labeled first leaf intensities $|U_{i0}|^2$ from a central launch. Its Jacobian in simplex coordinates has full rank almost everywhere. All choices of omitted leaf work simultaneously outside a null set. For any input with a density the selected readings have a joint density, potentially unbounded.

Even more, almost every realized vector of these readings has only **finitely many** candidate inputs. Sard's theorem excludes critical values up to a null set. The boundary image is null by dimension and smoothness. A remaining fiber is compact by continuity on the closed simplex and discrete by local invertibility, hence finite. Joint absolute continuity lets us pass this statement to the measured law. There is no claim of uniqueness. The entire list of $m$ leaf readings is confined to an image of dimension $m-1$ and has no density in $m$ dimensions.

## Proof

Relabel the omitted leaf as $m$. Write $x=(X_1,\ldots,X_{m-1})$ and $X_m=1-\sum x_i$. The Jacobian determinant is real analytic on the physical domain. Intensities extend by products of propagator entries with their reflected conjugates as in [87R](plateaufree.md). This gives holomorphic functions on complex share space outside the finite pole hyperplanes. That domain is connected (join points along a complex line avoiding finitely many points). Vanishing on a real open box forces holomorphic vanishing by successive one-variable identities. It therefore suffices to find **one** open image patch anywhere in this continued *real* domain. If every point there were critical, [Sard's theorem](resolveall-protocol.md) would forbid an open image.

### A box where branches can vary together

Use large positive real $L_i=T d_i$ for $i<m$, all in $[L,2L]$, $L>T$. Set $X_i=p_i L_i/(T-L_i)$, an invertible change on the box. These are mathematical negative shares only. The last share approaches $2-p_m$ uniformly with error $O(1/L)$ and the last detuning stays bounded. The continued matrix is real symmetric and wave evolution remains unitary.

Write $y$ for the center amplitude, $z_i$ for branch amplitudes, and $v=-iT(.40/\sqrt m)\sin^2(\pi s)$. Then $z_i'=-iL_i z_i+v y$. We need a uniform endpoint expansion even when the large frequencies coincide. Here are the bounds.

1. The state and $y'$ are bounded independently of the box. The center equation contains no large diagonal. The same is true of the last leaf.
2. For $k=1,2,3$, once $y$ through derivative $k$ is bounded, the equation for $z_i^{(k)}$ has forcing $(vy)^{(k)}$ and a unit-modulus homogeneous propagator. The initial derivatives of orders 1 and 2 vanish and the third is $v''(0)$ since $v(0)=v'(0)=0$. Hence all are bounded. Differentiating the center and last equations gives the next bound through order 4 for $y$.
3. One integration by parts in the forced solution gives $z_i=O(1/L)$ uniformly in time. The center and last leaf thus differ by $O(1/L)$ from the reduced two-mode solution with those large leaves deleted and limiting last frequency. This follows by variation of constants on the finite interval. Write $C$ for its final central amplitude, $|C|\le1$.
4. Integrate $z_i(1)=\int_0^1 e^{-iL_i(1-s)}v(s)y(s)\,ds$ by parts four times. The first two boundary terms vanish. With $K=v''(0)=v''(1)\ne0$, the uniform estimate is

$$
 z_i(1)=K\,\frac{C-e^{-iL_i}}{(iL_i)^3}+O(L^{-4}) .
$$

Choose arbitrarily large $L$ so $e^{-iL}$ points opposite $C$ (any phase for $C=0$). On the face $L_i=L$ the scaled amplitude $L^3|z_i(1)|/|K|$ is at least $1-O(1/L)$. On the face $L_i=2L$ it is at most $1/4+O(1/L)$. Both statements hold uniformly in all other coordinates.

For large enough boxes every target vector with entries between .4 and .8 is reached in scaled amplitudes. Indeed, add the difference of scaled amplitudes minus targets to the frequency vector and clip back to the box. Brouwer gives a fixed point. The strict inward signs on opposite faces exclude boundary fixed points, so all differences vanish. This is the [Poincaré–Miranda argument](resolveall-protocol.md). Squaring and rescaling gives an open image in actual intensities.

The determinant is consequently not identically zero. Its physical zero set has measure zero by [Mityagin](nonzero-protocol.md). Countably many regular inverse charts imply that the preimage of any null set of readings is null away from that zero set. This proves the joint law and finishes the argument.

## Checks and actual resolution

* The first diagnostic box at $L=5.10$ failed even the .5 face separation. At $L=149.62$ the sampled faces were near 1.99 and .20. These samples illustrate the proof, which alone controls entire faces.
* Direct variational integration uses the detuning derivative $p_i/(X_i+p_i)^2$ and compensates on the omitted coordinate in the input chart (always the last input here). Against separate RK45 finite differences at steps $10^{-4},10^{-5}$ the maximum absolute entry discrepancy fell from about $2.93\times10^{-7}$ to below $3\times10^{-9}$. Removing one link makes every minor containing its row singular.
* The primary smallest singular value is .06238 with port 3 omitted. At $T=.5$ it is about .00000150. The same nominal change then produces a maximum shift of only $1.27\times10^{-8}$. Even exact local recoverability does not make this usable at ordinary precision.

Use one pair of controlled launches with labeled taps and independent intensity and gain calibration. With simultaneous firm $10^{-5}$ error per fraction including drift, reject identical outputs for a difference exceeding $2\times10^{-5}$ in either planned channel. Count gaps and saturation explicitly. A statistical implementation must cover all readings jointly. The primary shift clears the budget. The fast one does not. Neither certifies a general inverse. Both classical wave amplitudes and quantum expectation values obey the same map. A click cannot reveal these continuous coordinates.

Run **python3 -B LocalExchange/resolveall.py** for all deterministic checks. Next, test whether even the complete vector can hide a change of winner.
