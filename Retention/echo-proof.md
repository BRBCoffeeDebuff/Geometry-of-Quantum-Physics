# 31P · The smallest ambiguity with a known impulse histogram

[Physical explanation](echo.md) · [Prior work and frozen comparison](echo-protocol.md) · [Solver](echo.py) · [Research index](README.md)

## 1. What two frequencies measure

Choose an orthonormal train of temporal modes separated by $\Delta=1$ ns. Model a causal, stationary linear device on those modes. A narrow optical carrier supplies positive physical frequencies. The slot index is a delay coordinate in this effective model. Nothing here assumes that a positive-frequency wave has a perfectly sharp spacetime front.

One input feeds several orthogonal output paths. The time instrument sums powers over those paths. It preserves the option to analyze polarization but cannot resolve or coherently recombine the paths. The same filter acts on both polarizations. After a fixed baseline $B=5$ slots, set

$$
y_{B+n}=\sqrt{\eta}\sum_{j=0}^L u_j x_{n-j},\quad
U(z)=\sum_{j=0}^L u_j z^j,\quad z=e^{i\omega\Delta},\quad
\|U(z)\|^2=1\quad (|z|=1).
$$

Here each $u_j$ is a column in the unread path space. Negative input indices are zero. Use the time convention $e^{-i\omega n\Delta}$. A delay multiplies the spectral amplitude by $z$. A separate splitter diverts $\sqrt{1-\eta}\,x_n$ into a dump with $\eta=.8$. A unit norm input has total transmitted probability .8 and miss probability .2 by Parseval. Classical normalized energies obey the same equations. For a single photon we assume ordinary one-excitation propagation and the squared-norm detection rule. The timing baseline is referenced to the same trigger on every launch.

At any one frequency the transmitted polarization operation is simply $\rho\mapsto\eta\rho$. Even complete polarimetry leaves the phase relation between two frequencies undetermined. With common baseline divided out, their cross term is

$$
K(z,w)=U(w)^\dagger U(z).
$$

For a pair of equal coherent tones sampled over a beat period the intensity relative to its mean is $1+\operatorname{Re}[K(z,w)e^{-i(\omega_z-\omega_w)n\Delta}]$. The phase of the input pair must be known. In the implementation the two frequency indices differ by a quarter of the sampling rate (250 MHz). Taking the complex first harmonic of four samples returns $K$ with its sign. The [table](echo-beats.csv) contains energies per four-slot period in the interior of a finite tone train. It does not use a truncated train as a normalized single photon.

Pairing $w=1$ with $z=i$ gives $(1+i)/2$ and $(-1+i)/2$ in the two devices below. A free shift of the timing origin could imitate that phase difference for one pair. Shift **both** tones up by the same quarter-rate. The overlaps exchange places. A clock shift multiplies both overlaps by the same phase and cannot explain the exchange. A synchronized single-flash record independently fixes the baseline.

## 2. A disk of compatible temporal responses

Write $G_{jk}=u_j^\dagger u_k$. A single flash fixes its diagonal. The power spectrum gives sums along diagonals by Fourier expansion of $U^\dagger U$. For flat transmission every sum above the diagonal vanishes. With one or two distinct nonzero delay taps this determines the whole matrix. For two taps the cross term has no partner at the same lag, so the two columns must be orthogonal. A scalar response of finite support with flat spectrum has only one nonzero tap, by the same argument at the largest nonzero lag.

For three consecutive delays with transmitted impulse fractions $(1/4,1/2,1/4)$, every possibility has the form

$$
G(c)=\begin{pmatrix}
1/4&c&0\\
\bar c&1/2&-c\\
0&-\bar c&1/4
\end{pmatrix}.
$$

Eliminating the two endpoint entries gives the middle Schur complement $1/2-8|c|^2$. Thus the exact set is $|c|\le1/4$. The boundary needs two unread directions. The interior needs three. Factoring a positive matrix gives the tap columns. Flatness then gives an isometry on every input train. A passive cascade realization follows directly. Project onto the highest column with its orthogonal projector $P$. Multiplying the transfer by $I-P+z^{-1}P$ removes the highest term without introducing a negative power because $Pu_0=0$. Repeat to reach a constant unit vector. Reverse these steps using ordinary nonnegative delays $I-P+zP$. Constant basis changes and unused vacuum inputs complete the device. This is the elementary column version of lossless filter factorization. The [positivity check](echo-disk.csv) includes radii .25 and .251.

In particular, split equally into two paths, delay the lower one by a slot, mix by the same real Hadamard splitter and delay the lower path again. Put the same additional phase $a=e^{i\phi}$ on both lower delays. Multiplication gives

$$
U_\phi(z)=\frac12\binom{1+az}{az-a^2z^2},\qquad c=a/4 .
$$

The switch from $\phi=0$ to $\pi$ changes neither the lengths nor any separate-frequency polarization reading nor any entry of the impulse histogram. Its only effect on the polynomial coefficients is to reverse the sign of the middle tap. The alternative $\phi=.61$ uses a genuinely complex overlap. Three taps with repeated lag and two hidden paths therefore suffice and are minimal in this flat, finite scalar-input class. This is not a minimum for arbitrary dispersive or lossy devices.

## 3. How much of that disk can a pair see?

For $t=z\bar w$ the measured kernel is

$$
K(z,w)=\tfrac14+\tfrac12t+\tfrac14t^2+
(1-t)(cz+\bar c\bar w).
$$

Writing $z=e^{i\alpha}, w=e^{i\beta}$, the last parentheses equal $2e^{i(\alpha-\beta)/2}\operatorname{Re}[ce^{i(\alpha+\beta)/2}]$. Thus **one** distinct pair gives only one real projection of the unknown disk, despite the complex measurement. A special tangent reading can identify one boundary point. To resolve arbitrary compatible responses, two independent projections are necessary and sufficient. Our pairs have mean angles $\pi/4$ and $3\pi/4$. The other two pairs serve as predictions.

For arbitrary finite support, inverse Fourier transformation in both frequencies recovers every entry of $G$. Any two lists of columns with the same Gram matrix are related by a single isometry on their spans. Map each linear combination to the same linear combination of the other list. Equality of norms makes this well-defined and inner products agree. The full kernel determines all pulse probabilities under the stated access. A single frequency-dependent unitary rotation on unread paths preserves only the frequency diagonal in general.

Neither result identifies a physical mechanism for each wait. A delay element acting as $x_n\mapsto x_{n-1}$ could be one flight segment or a synchronous one-cell memory with empty initial state, $b_{n+1}=x_n$, $y_n=b_n$. The latter preserves $|x_n|^2+|b_n|^2=|y_n|^2+|b_{n+1}|^2$ in the ideal slot model. It is stationary in slot index. A laboratory memory requiring active clocks would need its own resource audit. Replacing a delay with either realization leaves the entire measured kernel unchanged. Even a static path of one optical length can be folded in different ways. An interior energy probe or a geometry-dependent perturbation measures something else.

## 4. Why there is no universal earliest member of this disk

Send $x=(1,e^{i\psi})/\sqrt2$. Relative to the first accessible slot, the four probabilities divided by $\eta$ are

$$
(1/8,\ 3/8+\operatorname{Re}(ce^{-i\psi}),\
3/8-\operatorname{Re}(ce^{-i\psi}),\ 1/8).
$$

Both settings place the first response at 5 ns. With $\psi=0$ the transmitted means are 6.25 and 6.75 ns. Reversing the second flash exchanges them. A relative quarter turn gives equal means for the two real devices. An incoherent mixture of the two individual times erases the contrast. A fastest route alone, even augmented by the entire single-flash histogram and separate-frequency operations, cannot predict this change. A model that carries the relative phases can.

In fact the issue is general. At any deadline $N$, the cumulative output for a causal train starting at zero is a positive quadratic form in the input samples through $N$. If two such devices have the same impulse histogram, every diagonal element of those forms agrees by stationarity. If one device were at least as early for **every** input at that deadline, the difference would be positive semidefinite with zero diagonal. Its two-by-two principal minors force every entry to vanish. Applying this at each deadline gives equality of all slot probabilities. Subtract consecutive cumulative forms and choose arbitrary inputs to recover the entire tap Gram matrix. Therefore any two distinct compatible Gram matrices have some deadline and two inputs giving opposite orderings. The crossing remains possible even with one polarized component and known common loss.

This qualification is important. With **only** a flat spectrum fixed, the prompt response can release all energy immediately after the baseline. Requiring the measured flash histogram removes this option. A claim that an energy minimum over fewer constraints determines the actual device needs a physical argument for choosing that minimum.

## 5. Instrument and reproducibility

Send one photon in a coherent superposition of neighboring time modes, or send a classical pulse pair and integrate both rail energies. Match the two output clocks and sum the two corresponding time bins. Measure the common baseline by bypass and a short test pulse. Determine the splitter transmission and relative phase with independent power and interference references. Use independent switched controls for timing walk, detector jitter, missed events, unequal efficiencies, dark counts, coincident and multiphoton events, recovery time, accidental overlaps and source coherence. Alternate the configurations randomly at fixed launch count and retain the trigger even when no valid arrival is recorded. The simple counting simulation assumes one ideal excitation per launch, no extras or dark counts, no saturation, and a single monitored loss probability. The bound below requires independent validation that all defects together shift each relevant probability by at most .03. The tone scan is a separate calibration using a phase reference. It is not postselection of the one-photon sample.

Let $\hat D$ be the observed difference in fractions of **all** launches recorded in the 6 ns slot. The only inferential comparison rejects the equal-probability rule at $|\hat D|>.20$ for 1,024 independent trials per device. Its biased null contrast is at most .06. The positive alternative contrast is at least $.40-.06=.34$. Hoeffding on the two independent means gives false rejection at most $2e^{-1024(.14)^2}<4.0\times10^{-9}$ and miss at most $e^{-1024(.14)^2}<2.0\times10^{-9}$. A real test would need to include uncertainty in calibration within the remaining budget. A null with verified sensitivity challenges this coherent implementation. A positive result challenges a restricted invariant-clock rule. It is standard wave interference and has no power to distinguish quantum theory from the normalized classical pulse energies.

Use the [pinned environment](README.md#replay) and run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B Retention/echo.py
MPLBACKEND=Agg python3 -B Retention/echo_plot.py
~~~

* [Slot data](echo-data.csv) use direct propagation through two real splitters, shifts and phases. [Independent frequency matrices](echo-refine.csv) use a periodic Fourier grid. Eight samples wrap the last bin to the beginning for double flashes, giving field error .4472. At 16, 32 and 64 samples the maximum difference is below $1.8\times10^{-15}$. These are exact finite convolutions up to roundoff once padded, with no continuum extrapolation.
* [Beat checks](echo-beats.csv) recover the complex coefficient from the first two pairs. [Disk](echo-disk.csv) verifies positivity and flatness independently. [Imbalance and incoherence](echo-controls.csv) include a .56 second splitter, which changes both histograms and the contrast. An unknown splitter cannot be absorbed into a phase fit. The dephased control gives .30 at both real phase settings. Algebraic tolerances were $10^{-9}$, numerical refinement $10^{-6}$.
* [Sampled trials](echo-test.csv) gave 477 versus 102 second-slot records in 1,024 attempts per device. The larger run is a separate sampling check. Exact marginal binomial ranges allocate .01 across 20 simulated counts by Bonferroni. Seeds 3116001–2. No apparatus data were used.
