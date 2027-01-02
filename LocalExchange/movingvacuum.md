# 70T · How a moving reference rules out slower waves

[Index](README.md) · [Prior work and test design](movingvacuum-protocol.md) · [Program](movingvacuum.py) · [Data](movingvacuum-data.csv) · [Angles](movingvacuum-grid.csv) · [Mixtures](movingvacuum-random.csv) · [Amplitudes](movingvacuum-amplitudes.csv) · [Filtered sector](movingvacuum-contacts.csv) · [Trials](movingvacuum-trials.csv) · [Replay](README.md#replay)

**A signal front and a moving observer constrain opposite sides of the same comparison.** If every sufficiently slow moving observer must see a nonnegative frequency for each excitation, no visible wave can slip below the line $\omega=c|k|$. A separate calculation from local field response puts an upper bound on the mean squared frequency. Together they leave only that line.

This supplies a conditional reason for the match on the expanding sphere to reach its maximum. It assumes that the same c applies to propagation and to the family of admissible moving observers. It also needs source-free fields, local contact laws and positive spectral weights. Those are substantial physical inputs. The result does not derive relativity or quantization from the geometry of phase.

![A moving reference reveals some slow components. A massive component with higher derivative weight passes every frequency-sign test](movingvacuum.png)

## The short argument

Keep the [field premises of 70S](curlcontact.md). Let $r=|k|>0$ and choose any unit transverse test polarization. Divide its magnetic response measure by $ar^2$ to get a probability measure $\nu_k$ over nonnegative angular frequencies. It can contain many lines or a continuum.

1. **Upper bound from spatial support.** On the line through k, the normalized cosine response extends to value one at zero wave number. This follows from Faraday induction and the transverse electric contact in 70S. It has spatial exponential type at most $ct$ and is bounded by one on the real axis as shown in [70Q](fourrays.md). The interpolation inequality of [70P](threedirections.md) gives $C_t(k)\ge\cos(crt)$ for $0<crt<\pi$. Fatou's lemma at short times gives $E_{\nu_k}\omega^2\le c^2r^2$. No rotation symmetry, pole count or branch smoothness is needed.
2. **Lower bound from the spectrum condition.** Along $x=vt$ a phase $e^{i(k\cdot x-\omega t)}$ has signed frequency $\omega-v\cdot k$ in the original time units. Conversion to proper time multiplies by a positive factor. Impose nonnegativity on the visible positive-frequency transition spectrum for every $|v|<c$. Taking v parallel to k and approaching c gives $\omega\ge cr$. The same statement holds for the opposite-momentum terms in the cosine measure.
3. **Conclusion.** The nonnegative random variable $\omega^2-c^2r^2$ has nonpositive expectation. It vanishes almost surely. A basis of the two transverse polarizations suffices to exclude any mass elsewhere by positivity of the matrix measure. In particular
$$
 G_B(t,k)=a(|k|^2I-kk^T)\cos(crt).
$$

**The second curl law.** For any visible positive-frequency transition write $C=i k\times$ and denote its amplitudes by E,B. Faraday gives $C E=i\omega B$. Because $C^2 E=r^2 E$ on transverse vectors, $-i\omega E=(\omega^2/r^2)C B=c^2 C B$. A nonzero transverse E at nonzero k cannot be hidden by zero B on such a transition. These are the two source-free Maxwell curl equations on the tested spectral sector. The result concerns transition matrix elements and linear response. It does not identify operators on every state, a Gaussian vacuum, static sectors invisible to a time derivative, or the quantum measurement rule.

For single-sign waves with these frequencies and the separately stipulated preparation and readout of [70J](fronttrace.md), all the left endpoints coincide (or all right endpoints under reversal). The boundary maximum and [shortest waiting time](fastlight.md) then follow. A single-sign overlap and a real causal impulse remain distinct.

## What is prior work, and what was assumed?

[Earlier work](movingvacuum-protocol.md) relates passivity to the spectrum condition and proves Lorentz-invariant spectral boundaries under causality and positivity in all frames. Ordinary massive particles meet that positivity condition. Our use of the term stability here is precisely the visible spectral sign assumption. An experiment that registers no clicks for a few velocities cannot imply full thermodynamic passivity. Nor do we assume a proof that an arbitrary classical oscillator has a quantum vacuum. The new comparison within this program is how the local curl normalization supplies the complementary **upper** moment bound. Standard free Maxwell equations yield the same dispersion by direct substitution with many fewer steps.

## Failure cases worth retaining

* With only the original laboratory's positivity, the two-speed model of 70S remains possible. The slow mode acquires negative signed frequency for a sufficiently fast co-directed reference. Its second curl relation has its own speed squared.
* Without transverse electric response the [massive vector](curlcontact.md) has positive signed frequency for every subluminal reference and the correct leading signal front. Its normalized uniform-mode limit moves.
* Keep both divergence conditions but relax the first-derivative contact restriction. Add to a free wave an independent massive vector sector with **both** fields passed through $\ell C$. This removes its longitudinal electric part, preserves Faraday, and is a local derivative preserving the cone. In units $a=c=1$, its contribution to the mixed contact is $\ell^2 C^3$, giving total $(1+\ell^2r^2)C$. The magnetic response has weights $C^2$ at r and $\ell^2r^2C^2$ at $\sqrt{r^2+\mu^2}$. The leading quadratic term stays fixed. Positivity in moving frames holds. Yet the normalized second moment divided by $r^2$ is $1+\ell^2\mu^2/(1+\ell^2r^2)$. The normalization by $1+\ell^2r^2$ need not preserve spatial locality. This invalidates an extension to arbitrary local differential contacts.

## A finite-speed comparison

For a calibrated spectral sample draw a direction uniformly and independently in three dimensions. Program a moving phase reference at speed $\beta c$, $0<\beta<1$. Let $d$ be the negative-frequency fraction and $X=\omega/(cr)$. The directional cosine is uniform on $[-1,1]$. Thus
$$
 d=\tfrac12 E(1-X/\beta)_+,\qquad
 E(X-1)^2\le2[1-\beta(1-2d)] .
$$
The second relation uses $EX^2\le1$ from the contact hypotheses and $EX\ge\beta(1-2d)$. It also applies to any mixture of calibrated conditional laws obeying that moment bound. At $\beta=.9$, even exact d zero permits a slow component of speed $.91c$. There is no guarantee about frequencies absent from the sampling law.

For the [registered comparison](movingvacuum-protocol.md) the pure law gives zero flags before error. The mixture with .4 at half speed gives $d=.088889$. With sign gain .8 and absolute bias .004 the worst rates are .004 and .067111. Reject at 18 or more flags in 600 launches retaining all misses. The exact false alarm and miss risks are below $9.32\times10^{-11}$ and $1.82\times10^{-5}$. Calibrate direction, signed phase, spectral weighting, reference speed and resolution especially near zero. This is an engineered spectroscopic comparison. A moving atom has additional matrix elements, energy thresholds and switching effects.

[Checks](movingvacuum.py), seed 70020, compare sign probabilities with discrete angular quadrature (error at most one grid interval), independent direction draws up to 400,000 and 1,500 random moment-constrained spectra. Complex vector transitions check both curl signs, and a filtered massive sector checks the derivative exception. Algebra passes $10^{-9}$ and the statistical checks meet five standard errors. No experiment was performed. An overall field rescaling remains possible, and no indivisible action or individual event follows.
