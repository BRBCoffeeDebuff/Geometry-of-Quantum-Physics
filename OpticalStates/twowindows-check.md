# 42J · Computation and a simpler control

[Guide](twowindows.md) · [Proof](twowindows-proof.md) · [Protocol and sources](twowindows-protocol.md)

## A reproducible preparation

Use intervals $(-1,1)$ and $(D-1,D+1)$ for $D>2$. Choose two translates of the same real waveform. Each has a unit plateau on its window, zero elsewhere except for a compensating negative part of area −2 in the open gap between the end of that window and the start of its translate by $D$. More explicitly one can use a rectangle of length $(D-2)/2$ immediately after each plateau, of height $-4/(D-2)$. Then the packets have disjoint supports. An overall sign flip of the second one changes neither the instantaneous power nor any connected-interval score. The primitives are continuous, compactly supported and have square-integrable derivatives. Compensation uses the whole real displacement label and stays outside both measured windows. The additive two-interval observables are insensitive to it by their mean functional.

The [data](twowindows-data.csv) use nats, unit field and one time unit for each half-width. Signs refer to **physical** time coordinates increasing in the same direction.

| Separation | Same sign | Reversed | Difference | $D^2$ times difference |
|---:|---:|---:|---:|---:|
| 3 | 9.270709 | 7.751490 | 1.519220 | 13.672979 |
| 10 | 8.445398 | 8.311327 | .134071 | 13.407063 |
| 40 | 8.381772 | 8.373395 | .008378 | 13.404141 |
| 80 | 8.378628 | 8.376533 | .002094 | 13.404129 |

The predicted limit is $64\pi/15=13.40412866$ without fitted parameters. Both held-out results agree to better than one part per million in the numerical extrapolation. At 80, an absolute error below .001047 on a single inferred joint score is necessary for separated symmetric error intervals of that form. Preparation and model error would consume some of this allowance. A resolved entropy difference alone supplies no launch count for measuring it.

## Independent calculation

Use $x=\cos\theta$ on each unit interval with the second coordinate **reflected** for the matrix calculation, i.e. physical time $D-x$ there. The tests $h_j(x)=\sin(j\theta)$ extended by zero have $\tau(h_i,h_j)=\delta_{ij}\pi j/2$. For example the finite Hilbert transform of $h_j'$ inside the interval gives $j\sin(j\theta)/\sin\theta$, by the cosine integral or Chebyshev recursion. They are limits of interior tests in the form norm, since cutting the square-root endpoints at scale $\delta$ costs $O(\delta)$ in squared norm by scaling. Smooth interior tests have rapidly decaying sine coefficients after the change of variables. Normalize each mode to variance one.

The skew block has entries $\pm4\sqrt{ij}/[\pi(i^2-j^2)]$ when the indices have opposite parity and zero otherwise, from direct integration. One common sign choice suffices. Reflection reverses this block and the source in the second window is expressed as a **density with positive integration measure**. The cross covariance $C$ uses $-1/[\pi(D-x-z)^2]$ integrated against the two normalized modes. A two-dimensional sine transform gives these integrals. In the sum and difference basis the symmetric blocks are $I+C,I-C$ and the skew form connects them. Whiten using Cholesky factors and compute singular values $\lambda$ of the connecting block. Weight the squared transformed source components by $2\operatorname{atanh}(\lambda)/\lambda$. This constructs the finite Gaussian state response from vacuum variance and the commutator, without inserting the predicted separation dependence.

* **Independent exchange check.** On the first interval keep the unit profile. On the second in reflected coordinate $z$, take $(D^2/4-1)/(D/2-z)^2$. This is the positive density obtained by transporting the first under the Möbius interchange $p(t)=D/2-(D^2/4-1)/(t-D/2)$ of [Arias et al., Eqs. (5.47), (5.85)–(5.89)](twowindows-protocol.md). In that even sector the two nonlocal terms cancel by parity. The remaining answer in our single-interval normalization is
$$
 4\pi\int_{-1}^1\left(\frac{2}{1-x^2}-\frac{2}{(D-x)^2-1}\right)^{-1}dx .
$$
This follows from the logarithmic derivative of the product of the two endpoint ratios. This profile generally differs from the constant second plateau. The code evaluates the integral separately.
* **Finite-mode bias.** On that check at $D=3$, 16 modes per arm miss .0505 nats and even 512 miss .000053. [All raw grids](twowindows-grid.csv) are retained. Use $(32S_n-12S_{n/2}+S_{n/4})/21$ for a numerical extrapolation canceling putative $n^{-2},n^{-3}$ terms. This is an empirical convergence check, with no rigorous truncation certificate. The maximum extrapolated error on the exchange check is below $4.5\times10^{-8}$ and the maximum change from the preceding three levels below $3.1\times10^{-8}$, within the $10^{-6}$ target. The raw grids alone do not meet that target.
* **Other errors.** [Regulator scan](twowindows-regulator.csv) clips singular values at $1-\epsilon$ because roundoff can put them at unity. At $D=3$ and 512 modes, changing $\epsilon$ from $10^{-6}$ to $10^{-12}$ changes the gap by roughly .00029. Tightening to $10^{-14}$ changes it by under $5\times10^{-8}$. The reported tables use $10^{-12}$. [Independent quadrature refinement](twowindows-control.csv) and [one-window integral](twowindows-gram.csv) check the numerical ingredients separately. No statistical sampling was used.
* **Negative controls.** Artificially zero the inter-interval covariance. Both signs now give the same answer up to roundoff and the scores tend toward $8\pi/3$. For a tilted second trace $z-c$ in reflected coordinates, the code also estimates the null value $c$ by dividing the contrast for $z$ by the contrast for a constant. At $D=3$ it is about .30267. This is a constructed cancellation using calculated responses. The infinite-dimensional null-space argument is in the proof.

## Direct control at the same preparation

Store the first plateau, delay it by $D$ and interfere it on a balanced mixer with the second. Include the storage device in this comparator. Gate the plateaus, rejecting the compensators by hardware timing and logging all missed gates. For matched real pulses the normalized difference of output energies $C=(E_+-E_-)/(E_++E_-)$ is the signed overlap divided by the common energy. Same signs predict $+1$, reversed signs $-1$. For an empty trigger preassign zero. Ordinary real waves yield these results by a two-component rotation. Coherent optical propagation gives the same mean output energy pattern. In a weak beam the normalized **trial** statistic need not equal the ratio of means, especially on blanks.

Use calibrated bright pulses or analogue signals for this control, and verify that the bias of the bounded trial contrast, including blanks, is at most .01 per sign. Check the reference path phase, storage efficiency, time alignment, splitter balance, bandwidth, compensator leakage, offsets, saturation and recovery separately. If amplification or higher input energy is used, the absolute entropies change by the known squared amplitude factor. None is needed to compute the ideal contrast. For independent trials choose equal signs for nonnegative mean contrast. The [Hoeffding bound](twowindows-test.csv) gives 10 sufficient repetitions at error below .01 for either promised input. This single sign decision is the physical control. The rest are theoretical checks with no claims of multiple experimental discoveries. A failure here challenges alignment, preparation or the linear-wave model. No direct measurement of algebraic relative entropy is proposed.

Run [twowindows.py](twowindows.py) and [twowindows_plot.py](twowindows_plot.py) per [Replay](README.md#replay). Six tables and a figure reproduced byte for byte.
