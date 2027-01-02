# 88F · One photon and many visits

[Index](README.md) · [Prior work and test design](zzpasses-protocol.md) · [Program](zzpasses.py) · [Data](zzpasses-data.csv) · [Direct checks](zzpasses-trials.csv) · [Replay](README.md#replay)

**Giving back the apparatus is different from handing over photographs of its output.** A photon sent through a calibrated interaction and its inverse can accumulate a small phase difference many times. In the ideal binary sweep, a fixed budget of $n$ such uses permits mean decision error of order $1/n$. Independent copies of the outgoing wave give order $1/\sqrt n$ at fixed size. The improvement needs coherent access to the programmed device.

At 70/30 and duration 4, the 255-use receiver gives **1.53%** error against **2.20%** for the best joint measurement on 255 independently prepared outputs. With .5% uniform loss per scheduled use, 72.15% of the loop trials are empty. Guessing the more likely label on every miss gives **22.07%** error. At this loss level the advantage disappears.

![A reusable interaction outperforms separate copies only after many ideal passes, and shows a strong loss penalty](zzpasses.png)

## How to build the phase comparison

Use the same continuous prior and binary label as [88C](zzcopies.md). Assume known phase offsets and a matched implementation of the full coherent forward column transformation $U(x)$, its inverse and arbitrary known unitary controls on the accessible path modes. The initial photon is in a known mode. Dilate the two fixed [88B effects](zerotrace.md) to a known linear optical isometry, extended to a unitary with empty inputs. Applied after the sweep this gives a preparation $A(x)$ with output $v=A|0\rangle$ and label-2 probability $q=\|Pv\|^2$ on a known group of modes $P$.

Use two reflections
$$
 W=(2vv^\dagger-I)(I-2P),\qquad
 2vv^\dagger-I=A(2|0\rangle\langle0|-I)A^\dagger.
$$
On the two normalized components in and out of $P$ this is a rotation with eigenphases $\pm\varphi$, $\cos\varphi=1-2q$. The one-dimensional endpoints follow by continuity. This is [standard amplitude estimation](zzpasses-protocol.md). Each application costs one inverse and one forward use. In the original action router a literal inverse would erase the deposits. This is a new coherent readout of the programmed optical transformation, with no intervening measurement of the rotors.

Prepare $M$ coherent path groups indexed $j=0,\ldots,M-1$ with amplitudes
$c_j=\sqrt{2/(M+1)}\sin((j+1)\pi/(M+1))$. Apply $W^j$ conditional on path group $j$. For each step the two known reflections can be controlled while running $A^\dagger,A$ on every path. On idle paths these cancel. This uses $n=2M-1$ scheduled traversals including the initial preparation. It assumes that path labels are preserved through the same interaction, or identical copies of it. It needs coherent storage and mode control growing with $M$.

Measure the Fourier phase of the path register, declaring label 2 for negative cosine. Only the integral of the covariant phase measurement over that semicircle is needed. This is a binary effect and can be implemented by a known unitary dilation. It is also realizable by a Fourier basis with an independent uniform random offset over one grid cell. Given either eigenphase the error in phase has the even density
$$
 K_M(t)=\frac{1}{2\pi}\left|\sum_j c_j e^{ijt}\right|^2 .
$$
The sign probability is the same for either eigenphase. Integrating the trigonometric expansion gives
$$
 P(2|x)=\tfrac12-\frac2\pi\sum_{l=1}^{M-1}
 \frac{\sin(l\pi/2)}{l}\cos(l\varphi)\sum_{j=0}^{M-l-1}c_j c_{j+l}.
$$

## A pass-counted rate and a coefficient for this design

Write $k=q'(p)>0$ as in [88C](zzcopies.md). At the tie $\varphi=\pi/2$ and $\varphi'=2k$. For a small fixed additive phase error $t$, the length of the wrongly classified launch interval is $|t|/(2k)+O(t^2)$. Indeed there is only one crossing, locally invertible, and the phase stays away from it outside any fixed neighborhood. Either eigenphase has that same leading length.

Take $t\in[-\pi,\pi]$. The sine vector gives $\mathbb E\cos t=\sum c_j c_{j+1}=\cos(\pi/(M+1))$ by its three-term recurrence with zero endpoints. Hence $\mathbb E t^2=O(M^{-2})$, by $1-\cos t\ge2t^2/\pi^2$. Large phase slips contribute only order $M^{-2}$ and $M|t|$ is uniformly integrable. The rescaled density at $r=Mt$ converges on compact intervals by a Riemann sum to
$$
 f(r)=\frac1{2\pi}\left|\int_0^1\sqrt2\sin(\pi s)e^{irs}\,ds\right|^2
 =\frac{2\pi(1+\cos r)}{(\pi^2-r^2)^2},
$$
with removable singularities. The second moment bound gives tightness. Integration by parts using $d[(\pi^2-r^2)^{-1}]=2r(\pi^2-r^2)^{-2}dr$, followed by partial fractions, gives $\int |r|f(r)dr=2\operatorname{Si}(\pi)-4/\pi$. Thus the risk of this receiver satisfies
$$
 \lim_{n=2M-1\to\infty}nR_{\rm loop}=
 \frac{2\operatorname{Si}(\pi)-4/\pi}{k}.
$$

**No ideal control can improve the power of $n$ in this access model.** On a compact neighborhood of $p$, both $U$ and its inverse have operator derivative bounded by $B$, for example $T$ times the maximum absolute branch-frequency derivative there by variation of constants. Substituting the two settings $p\pm d$ into any protocol with $n$ uses changes the final trace distance by at most $2nBd$. Replace one use at a time and use contraction under all parameter-independent operations, including stored controls. This also covers bypasses and a choice of inverse if the coherently controlled matrices are fixed in the same phase convention. For $0<d<1/(4nB)$ the equally weighted pair has error at least $1/4$. Integrating both sides of the tie gives $1/(8nB)$ for sufficiently large $n$. We have proved the optimal rate, without optimizing its coefficient. No access to an additional control signal that directly reveals $x$ is allowed.

## Checks and costs

Run **python3 -B LocalExchange/zzpasses.py**. At six inputs per setting and three register sizes, direct matrix reflections and quadrature of the final path probabilities differed from the Fourier formula by less than $3\times10^{-12}$. Refining the launch quadrature from 256 to 512 nodes per side changed receiver risks by under $1.2\times10^{-14}$. At 1,023 uses the predicted scaled primary error is 3.94975 and the observed value 3.93819. All three scaled errors were within .31% of their limits. Equal path weights gave a growing scaled error on this grid. Fully erasing path phases gives a uniform Fourier phase and 50% error for this decision. A blind prior guess gives 30% error on 70/30 and beats some low-budget variants. There is no universal improvement at small $n$.

**Loss and a test.** Equal transmission on all modes at each step preserves the conditional wave. With a pure one-photon source, ideal counters and transmission $\eta$ per step, no click has probability $1-\eta^n$, one click $\eta^n$ and coincidences zero. Count all no-clicks as prior guesses. Record every gate, verify mode-independent loss, unexpected multiple counts, recovery, dispersion and inverse fidelity separately. With 63 uses at .995 transmission compare sine and equal weights on separate fresh blocks. The predicted error reduction is $(.073427-.059709)\times .995^{63}\approx.0100$. With 120,000 independent blocks per arm reject equality for an improvement above .00500 plus certified bias, one-sided Hoeffding at .05. The lossless versus lossy comparison in the plot is illustrative. No time savings are assumed. The scheduled sweep duration is $nT$ in the normalized units before storage and control delays.

This uses ordinary optical interference, multiple physical visits and a new measurement. Neither shorter paths for light nor a special origin of photon counts follows. The immediate issue is whether the loss penalty persists for every receiver allowed to replace lost photons.
