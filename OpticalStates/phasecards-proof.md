# A positive angle representation and its sharp timing limit

[Picture](phasecards.md) · [Screen](phasecards-protocol.md) · [Checks](phasecards-check.md)

## Model and scope

A launch has a finite list of marks with any joint distribution fixed before the phase choice. Given the list, the exits are independent, with sign $\sigma_j\in\{-1,1\}$ and mean $\operatorname{Re}(u_j e^{i\phi})$, $|u_j|\le1$. In the clock version each mark also has a preassigned arrival slot. The model may choose a different distribution for every preparation and, for timing, each fixed delay and marker apparatus, but not for each scanned phase. Arbitrarily many shared variables are allowed. The click law is an assumption. In particular the response is sinusoidal, more restrictive than arbitrary settings-dependent processing.

Use a passive balanced two-path delay with a single occupied input, both output beams and all times retained, integer delay $d\ge1$, and common phase $\phi$. An auxiliary path label has overlap $\rho\in[0,1]$ and is independent of unmeasured source labels as in [48V](visibility-proof.md). We consider the intrinsic output probabilities first. Symmetric independent loss can subsequently erase each mark. Quantum calculations start with boson states and the Born rule.

## Totals admit one list even across delays

Embed the temporal pulse by zeros on the integer line. In Fourier angle $\theta$ with kernel $e^{it\theta}$, a shift by $d$ multiplies by $e^{id\theta}$. Counting all exit times pulls either one-body outcome back to multiplication by

$$f_\sigma(\theta)=\tfrac12[1+\sigma\rho\cos(\phi+d\theta)].$$

The two terms sum to one. In a number sector, the probability of any sign string is the integral of $\prod_j f_{\sigma_j}(\theta_j)$ against the single joint spectral probability law of the incident state on the tensor factors, tracing out internal labels. This follows by applying the isometry on each factor, then the two complete output projections. Summing strings gives the bosonic number probabilities. Coherence between total numbers is immaterial. For a finite input aperture the zero extension is essential. The compressed effects at different shifts need not commute on the input window.

Consequently draw $n$ and a correlated list of Fourier angles just once per launch, using that joint law, and use $u_j=\rho e^{id\theta_j}$. This supplies a common explanation for **all** common phases, delays and overlaps without reading time. The same argument works for a frequency-preserving multiport transfer with one occupied spatial input using the appropriate frequency-dependent probabilities. A second occupied input could introduce interference outside this construction. These are conventional facts about spectral counting. In particular the count certificate of [48X](nocap.md) cannot on its own distinguish this mark rule from quantum amplitudes.

## All arrival records at fixed delay and small overlap

Use a time basis, omitting vectors outside the input. Write $e=|t\rangle$, $f=|t-d\rangle$. The one-particle effect at output time $t$ and sign $\sigma$ is

$$E_{t,\sigma}(\phi)=\tfrac14[ee^\dagger+ff^\dagger+\sigma\rho(e^{i\phi}ef^\dagger+e^{-i\phi}fe^\dagger)].$$

Sample an arrival and phase label with the positive operator measure

$$M(t,d\theta)=(e+e^{-i\theta}f)(e+e^{-i\theta}f)^\dagger \,d\theta/(4\pi).$$

Integration and summation give $I$. After drawing the label, use mean $2\rho\cos(\phi-\theta)$. This is a valid sign probability for $\rho\le1/2$. Averaging against $M$ gives the stated $E$ by integrating the first harmonic. Tensor the same measure over the input number sector and sample its joint probability using the quantum state. Conditional independent routing then reproduces every time and port assignment, including all coarse grainings. This is a mathematical representation of the record, not a postulate about an actual hidden measurement. An individual mark's allowed contrast can be as high as one, even if the path overlap is lower.

## No universal extension above one half

Use input times 0 and $d$, with the superposition of all $n$ quanta at 0 and all $n$ at $d$, equal amplitudes and zero relative phase. The sole overlapping time is $d$. With all photons registered there, the unnormalized sign-string probability is

$$4^{-n}\left[1+\rho^n\cos(n\phi)\prod_{j=1}^n\sigma_j\right].$$

Each of the two paths for the whole pulse has amplitude magnitude $2^{-n}$ before superposition normalization. The two marker waves have overlap $\rho^n$. Thus the event mass is $2^{-n}$, and the parity moment on that event divided by this mass is $\rho^n\cos(n\phi)$. A classical mixture of the two launch times drops the cross term.

For independent sinusoidal tags the conditional product of means has coefficient at frequency $+n$ equal to $2^{-n}\prod_j u_j$. Its cosine amplitude is at most $2^{1-n}$. The middle event is phase independent even conditional on the tags. Averaging cannot increase this bound. Use $\phi_j=\pi j/n$ for $j=0,\ldots,2n-1$ and multiply by $(-1)^j$. The grid isolates this cosine coefficient exactly because the product has degree at most $n$. In observable terms with indicator $I$ for exactly $n$ registered marks, all at that time, and $Y$ their sign product,

$$\mathbb E\big[I\big((-1)^jY-2^{1-n}\big)\big]\le0.$$

Every launch is counted. Symmetric independent loss may be drawn before the sign decision, so this still holds with lost marks, even for a random initial list length. The quantum input at efficiency $\eta$ gives $(\eta/2)^n(\rho^n-2^{1-n})$. For any $\rho>1/2$ choose $n$ with $(2\rho)^n>2$. This proves sharpness **over unrestricted occupations**. For one photon alone the time mass and conditional contrast from the diagonal and off-diagonal state entries always give a valid tag since $2|\rho_{ij}|\le\rho_{ii}+\rho_{jj}$ for a density matrix. For a fixed cap the example supplies an obstruction above $2^{1/n-1}$, without proving a general converse at that cap.

## What the obstruction does not cover

The two-mark aligned bound is attained for angles $\theta,-\theta$ uniform, giving $\cos(2\phi)/2$. Drop conditional independence and a shared device can choose an unbiased first sign and set the other from a joint parity coin of mean $\rho^2\cos(2\phi)$. Both single means are zero. The full pair signal at the middle then agrees. The remaining arrival patterns have no alternative launch time in common and can be sampled with fair signs. More general phase-dependent loss, nonsinusoidal hidden responses and detector cross-talk also require independent treatment. This is no space-like separation test.
