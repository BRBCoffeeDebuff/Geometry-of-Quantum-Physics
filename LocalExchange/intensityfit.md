# 89R · One squared-intensity reading in a high band

[Index](README.md) · [Prior work and test design](intensityfit-protocol.md) · [Program](intensityfit.py) · [Data](intensityfit-data.csv) · [Missing line](intensityfit-missing.csv) · [Grid](intensityfit-grid.csv) · [Controls](intensityfit-controls.csv) · [Trials](intensityfit-trials.csv) · [Precision](intensityfit-budget.csv) · [Replay](README.md#replay)

A pulse can spread out in time without losing any energy. Average its intensity and you miss the change. **Square the intensity first**, then average. This second instrument puts more weight on brief bright peaks. For a complete row of equal spectral lines, a reading near the largest possible value certifies a close fit to one aligned pulse after a time shift and a common phase rotation.

![An aligned pulse and a spread pulse have the same energy. Their squared-intensity averages and best fits change.](intensityfit.png)

The plotted pulse uses 16 equal tones with a quadratic phase centered on the band. Moving the whole band up in frequency leaves both curves on the right unchanged. This is the advantage over a [signed cubic voltage reading](signedcube.md). We lose the absolute phase. The reading also gives no timestamp. Each pulse could arrive at a different time.

## The precise guarantee

Use $d\ge2$ consecutive lines $\omega_c+k\Omega$, $1\le k\le d$, with known equal magnitudes, common polarization, one measured spatial mode and $\Omega>0$. Normalize by the intensity of one line. With $x=\Omega t$ and $|z_k|=1$ set

$$
g(x)=\sum_{k=1}^d z_k e^{ikx},\quad I=|g|^2,\quad
J=\langle I^2\rangle,\quad J_*=(2d^3+d)/3,\quad e=1-J/J_* .
$$

The average spans a beat period. The overall carrier drops out. Define

$$
F=\min_{\theta,\beta}\frac1d\sum_{k=1}^d|z_k-e^{i(\beta+k\theta)}|^2
=2-2\max_x|g(x)|/d .
$$

The equality follows by optimizing the common phase. Parseval gives the same distance for the complex waveforms divided by their mean intensity $d$. Here is an explicit finite bound,

$$
\boxed{\frac{e}{12}\le F\le K_d e,\qquad K_d=\frac{100(2d^2+1)}{3d(d+1)}<\frac{200}{3}.}
$$

For example, a 16-tone ratio $J/J_*=0.9999$ bounds the relative RMS waveform error by 0.0793 before calibration and sampling uncertainty. The constants are conservative. Use $F\le2$ when it helps.

[Theorem 1.2 of Eisner and Tao](https://arxiv.org/pdf/1012.3509#page=7) already gives the qualitative conclusion for large intervals. The fourth power of their normalized order-two uniformity norm is $J/J_*$. Our task here is an explicit estimate on every finite flat band. See the [screen](intensityfit-protocol.md) for scope and physical precedent.

## Why the intensity contains enough comparisons

Let $n_a=d-a$, $A_a=\sum_{b=1}^{n_a}z_{a+b}\overline{z_b}$ for $1\le a<d$. These are Fourier coefficients of intensity. Parseval gives

$$
J=d^2+2\sum_a |A_a|^2,\qquad
D=J_*-J=2\sum_a(n_a^2-|A_a|^2)\ge0.
$$

At equality the first beat has maximal length. Its unit summands all point the same way, so each consecutive phase increment is identical. This proves exact alignment up to slope and offset. Small error in just this first beat need not control a long row of tones. The next argument uses the whole sum.

Form a symmetric triangle of unit numbers
$V_{ab}=z_{a+b}/(z_a z_b)$ for $a,b\ge1$, $a+b\le d$. Let $B_a$ be the mean of row $a$. The row sum has magnitude $|A_a|$. Thus

$$
\sum_a n_a\sum_b |V_{ab}-B_a|^2=D/2.
$$

The first $r=\lfloor d/2\rfloor$ rows have lengths at least $d/2$. Their total unweighted squared residual $E$ is at most $D/d$. They contain a full $r$ by $r$ square. Let $\mu$ be the average of those $r$ row means. Symmetry gives

$$
2r\sum_{a\le r}|B_a-\mu|^2
=\sum_{a,b\le r}|B_a-B_b|^2
\le4E.
$$

Indeed compare each mean to the same entry $V_{ab}=V_{ba}$ and square. Centering each long row at $\mu$ instead of its own mean costs at most $(d-1)2E/r\le4E$ in addition to $E$. Every triangle entry has at least one index at most $r$. By reflection, the entire triangle therefore has squared error at most $10E$ from $\mu$.

Choosing the best unrestricted center can only improve this. Restricting it to a unit number $c$ costs at most a factor of two, since the errors per entry for a mean of modulus $u$ are $1-u^2$ and $2(1-u)$. Consequently

$$
\sum_{a+b\le d}|V_{ab}-c|^2\le20D/d .
$$

Apply [89P](wraptime.md) to $w_k=c z_k$. Its pair errors $|w_aw_b-w_{a+b}|$ equal $|c-V_{ab}|$. The constructed single-delay error is at most $5/(d(d+1))$ times their sum of squares. Undoing $c$ gives an admissible common phase, proving $F\le100D/(d^2(d+1))$ as claimed.

Conversely, by expanding the Fourier coefficients of $g^2$,

$$
D=\tfrac12\sum_{i+j=k+l}|z_i z_j-z_k z_l|^2 .
$$

For an affine phase the two products agree. The magnitude of the difference is at most the sum of the four individual chord distances to a fitted affine phase. Squaring costs a factor four. Each index appears at most $d^2$ times per position. Hence $D\le8d^3 F$ and $e\le12 F$. This argument includes $d=2$, when every pair already fits.

## How the measurement can fail

* **One gap.** For frequencies 1, 2 and 4 every unordered pair has a distinct sum from every other unordered pair. Thus $J=15$ for every phase assignment. The phases $(1,1,-1)$ cannot be fitted because the first two force equal phase on the fourth. The independent grid gives $F=0.228045$ to six decimals. A whole band shifted up gives the same counterexample.
* **Slow electronics.** The held-out chirp on 257 tones has ratio 0.911433 and $F$ between 0.054291 and 0.054293. Keeping just the mean and first beat before squaring, then recalibrating the peak, gives 0.999967. Applying the full-band inequality to this instrument would falsely certify a close fit. Integration may be slow **after** the nonlinear response.
* **Unequal amplitudes.** With independently known $0<a\le a_k\le b$, the equal-sum expansion for $D$ and the aligned reference carry the same positive weights $a_i a_j a_k a_l$. The deficit ratio changes by at most $(b/a)^4$ in either direction. For the weighted waveform fit allow a further factor $(b/a)^2$. The ripple control records both the raw and renormalized readings. A 20% ripple can make a general bound far less useful.
* **Wrong apparatus.** A linear energy meter gives $\langle I\rangle=d$ throughout. A classical square-law measurement of intensity or ideal broad, flat, undepleted second-harmonic conversion integrated over all generated frequencies implements the required fourth moment up to a calibrated factor. A coherent quantum field gives the same normally ordered response. Photon-number states and raw squared photocurrents need their own noise and ordering model. No probabilities for individual clicks follow from the classical formula.

## Replay and measurement precision

Run **python3 -B LocalExchange/intensityfit.py** in the [pinned environment](README.md#replay), seed 89018. The independent time-domain, convolution and lag calculations agreed within the registered $10^{-9}$ on 2,380 alphabet profiles and eight sizes of programmed pulses. Counts include overlap between the two alphabets. The largest recorded nonzero-deficit ratio $F/e$ in the alphabet scans was below 1.462. This suggests considerable room for improvement.

The time average is exact for $M>2(d-1)$ equally spaced samples. At the endpoint $M=2(d-1)$ the extra contribution to $J$ on the unshifted grid is $2\operatorname{Re}[(z_d\overline z_1)^2]$. The fit uses a separate Fourier grid with error at most $(d^2-1)(\pi/M_{\rm fit})^2/12$ by centering the indices, holding the best redefined common phase fixed and bounding the second derivative. For $d\le9$ the program also checks roots of the derivative polynomial of intensity within $10^{-5}$ of the unit circle. This numerical cross-check has no role in the proof.

The registered primary design uses a fixed 16-tone input with independently calibrated spacing, spectral flatness, detector bandwidth through all beat frequencies, offset, gain and nonlinearity. Check with a known chirp, delayed pulse and intensity sweep. Assume total bias in $J/J_*$ bounded by 0.00012 and independent sub-Gaussian noise proxy 0.002 on 1,600 period readings. Subtract $0.00012+0.002\sqrt{2\log(200)/1600}$ from their mean to get a one-sided lower limit. Reject $F\ge0.04$ for a mean above **0.999647**, at level 0.005. Together with [89Q](signedcube.md) this spends at most 0.01 by a union bound. These are design assumptions, with no hardware data. A failed calibration voids the inference.

A single measured number replaces phase resolution only for testing closeness to this chosen pulse family. Different paths, phase references and microscopic energy transfers can all give that same number. Conventional Fourier optics gives the shorter forward calculation. The inverse estimate makes the measurement easier to interpret.
