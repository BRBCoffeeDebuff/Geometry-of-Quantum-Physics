# 63G · Equal time histograms can hide perpendicular waves

[Index](README.md) · [Prior work and test design](scatter-protocol.md) · [Program](scatter.py) · [Data](scatter-data.csv) · [Refinement](scatter-steps.csv) · [Waveforms](scatter-series.csv) · [Replay](README.md#replay)

Send one shaped pulse past a bit that already carries a mark. The contact never changes. The wave can temporarily move into a local resonance and lower the bit. When the wave leaves, the bit is up again. Which gap was present?

**No intensity measurement as a function of time can tell in the example below.** Both returned waves have precisely the same power at every instant. Their frequency power spectra match too. Yet a receiver that coherently compares the whole waveform with one fixed template gives probabilities 1 and 0. The two wave histories are perpendicular in the space of complex pulses.

![The output powers coincide. The real amplitude is common and the imaginary amplitudes are opposite](scatter.png)

## A specific stationary contact

Take a lossless one-port traveling envelope and an initially empty local resonance. There is one probe excitation. When it travels, the old bit is up. When stored, the bit is down. In a rotating description, let the incident carrier frequency be $\omega_c$, and the local frequency $\omega_c+(d_1+d_2)/2$. In the traveling state the bit adds $d_j$. Hence the detuning of the stored state relative to the incident channel is $+a$ for the low bit gap and $-a$ for the high gap, with $a=(d_2-d_1)/2$. Frequencies are angular and bit energies are $\hbar d_j$. A conversion that annihilates an incoming excitation and lowers the bit while populating the resonance, together with its adjoint, is assumed. The ideal broadband coupling gives the [standard input-output equations](scatter-protocol.md)
$$
\dot z_\pm=-(\kappa\pm ia)z_\pm+\sqrt{2\kappa}\,f,\qquad
y_\pm=f-\sqrt{2\kappa}\,z_\pm,\qquad z_\pm(0)=0 .
$$
Here $\kappa>0$ is amplitude decay rate, $|f|^2,|y|^2$ are fluxes and $|z|^2$ is the probability of temporary bit absence. The identity $d|z|^2/dt=|f|^2-|y|^2$ counts all the incident norm. In Fourier space the multiplier has unit modulus. For finite-energy spectra the outgoing probe therefore carries the same energy distribution when the bit returns. The contact can exchange bare energy during passage. The [63B strict commutator](borrow.md) is not assumed.

This is a one-excitation envelope model of a new probe. The marked bit is stable without incident excitation. We assume it has already been separated from the original outgoing wave. We have not derived these contact equations from microscopic detector physics.

## An exact example

Let $D_t$ denote differentiation, and choose a real function $u$ with $u=u'=0$ at both ends, extended by zero. Use the [known derivative pulse](scatter-protocol.md)
$$
f=[(D_t+\kappa)^2+a^2]u.
$$
Rescale $u$ so $\int|f|^2dt=1$. Substitution gives
$$
z_\pm=\sqrt{2\kappa}(u'+\kappa u\mp iau),\qquad
y_\pm=R\pm iB,\qquad
R=u''+(a^2-\kappa^2)u,\qquad B=2\kappa a u .
$$
This ensures exact emptying at the specified time $T$ and identical output powers. Orthogonality additionally requires $\int RB=0$ and $\|R\|^2=\|B\|^2$. Put $m_2=\|u'\|^2/\|u\|^2$, $m_4=\|u''\|^2/\|u\|^2$. Integrate by parts to get
$$
m_2=a^2-\kappa^2,\qquad m_4-m_2^2=4\kappa^2 a^2 .
$$
Thus $m_4=(a^2+\kappa^2)^2$. In particular $a>\kappa$. The perpendicular real components each carry half the norm when the test succeeds.

For $u\propto\sin^2(\pi t/T)$, $m_2=(2\pi/T)^2/3$, $m_4=3m_2^2$. Solving gives
$$
\frac{\kappa}{a}=\sqrt{2-\sqrt3},\qquad
T=\frac{2\pi}{\sqrt{3(a^2-\kappa^2)}}.
$$
At $a=0.5$, $\kappa=0.258819$ and $T=8.479664$. The area $\int |z_\pm|^2dt=1/(2\kappa)=1.93185$ follows by expanding the norm and using $\|B\|^2=1/2$. The simulated peak absence is about 50.5%. The [25% peak requirement](shelf.md) was deliberately removed here. Comparing devices solely by final restoration hides this change.

## What the receiver actually needs

Split the output into its two normalized orthogonal real temporal modes $\sqrt2R,\sqrt2 B$ and measure in their circular basis. Equivalently project onto the low-gap template $y_+$. Its one-excitation probability is $|\langle y_+,y\rangle|^2$. This requires phase-coherent processing **across different times**, possible in principle by storing and recombining modes. Integrating instantaneous powers or counting early versus late arrivals alone gives equal results. A classical wave projected on the same template also gives fractions 1 and 0. Neither calculation derives an individual event.

The price of removing timed exchanges at the contact is a prepared incoming pulse, a known carrier and a coherent receiver. The squared sine produces jumps of $f$ at the edges. They are legal for a square-integrable ideal baseband envelope with unlimited detunings. A literal positive-frequency optical field with a hard bandwidth cutoff cannot be strictly time limited. Sharp edges can also invalidate finite absolute spectral energy in the envelope idealization. These restrictions matter for physical use of the energy statement. A smoother drive and truncated spectrum require their own error analysis.

## Checks and proposed comparison

Run **python3 -B scatter.py** here. DOP853 evolves the local amplitudes directly from the input. A separate [piecewise constant incident field](scatter-steps.csv) with an exact causal recursion at 131,072 steps agrees in amplitude, overlap and integrated storage within $2\times10^{-10}$. [Direct controls](scatter-data.csv) use the nominal temporal projection throughout. A squared-sine trial changed to a fourth power with the original tuning still empties the resonance but leaves output overlap 0.55175. A square input leaves 21.45% stored. An additional loss channel with amplitude decay rate 0.02 returns the mark when it drains the resonance and diverts 7.13% of the incident norm by $T$. The table includes this channel and the residual. A 0.05 carrier offset makes the two time histograms different. No record is conditioned on timely emission.

Use 10,000 independent trials per gap per event for projection into the template, bit down at $T$ and a reflected arrival in the first half. The ideal rates are $(1,0,1/2)$ and $(0,0,1/2)$. Calibrate incident normalization, timing, linewidth, carrier, bit preparation, losses and both receiver modes independently. Assign all failed reads a predeclared outcome and include their bias. With bias below 0.005 reject a calibrated rate outside $0.005+\sqrt{\log(12000)/20000}$ of the prediction, about 0.0267, at simultaneous risk 0.001. Predictions apply to the specified apparatus. The numerical benchmark is an envelope calculation, with no laboratory observations.

The geometry is that of a boundary waveform retaining information unavailable to any histogram of arrival times. Conventional coupled-mode theory supplies both this geometry and the dynamics. The calculation motivates finding the least duration and a physically smoother pulse with the same properties.
