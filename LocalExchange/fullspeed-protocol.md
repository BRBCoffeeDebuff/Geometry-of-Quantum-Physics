# 70N · Can the behavior of very long waves determine every visible frequency?

31 December 2026 UTC · [Source adf1e9de](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/adf1e9decca6f0c560c06734a3e8975ae7ac87f8) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Drop the single oscillator assumption of [70M](causalfront.md). The calibrated displacement response on a line through the origin in wave-vector space is a positive mixture of cosines of time with total weight one for each real wave number. The mixture may change with wave number. Assume even spatial response and exact support within the front $|x|\le ct$ in physical space. Test whether concentration of **all** long-wave spectral weight at the front speed forces one straight frequency law everywhere. Compare a gapless pair of speeds. Seek a proof that avoids branch analyticity or finite moments. Separate an actual impulse measurement from normalization or choosing a pole.

## Prior work

* [Creminelli, Mancini and McBlain §2.3.3](https://arxiv.org/pdf/2611.17407#page=16), Nov 2026 preprint, explicitly obtain vanishing of all higher dispersion corrections when the low frequency speed equals one for their analytic real branch. [Another Nov 2026 preprint, §§3–4](https://arxiv.org/abs/2611.38176) develops the analytic profile bounds. Those are strong precedents for the luminal limit. Our target is the **entire normalized positive spectrum**, allowing a continuum and no analytic labeling. We do not infer how invisible modes propagate.
* [Hui et al., §2, Eq. (2.5)](https://arxiv.org/pdf/2502.04215#page=5), [JHEP](https://doi.org/10.1007/JHEP07%282025%29188), use Paley–Wiener in spatial momentum at fixed time. [Carneiro's notes, Corollary 1.8, Eq. (1.25) and Theorem 1.10](https://www.enama.org/wp-content/uploads/2013/04/Emanuel.pdf#page=18) give the interpolation and Bernstein estimates. Compare [analyticity and positivity of retarded correlators](https://arxiv.org/abs/2512.10843), preprint link. Normalization by an arbitrary nonconstant susceptibility can destroy finite support.
* Searched pole bounds, positivity and sum rules, saturation, earlier interpolation methods and recent extensions. Only accessible texts, abstracts and citations. No priority claim, including for the mathematical equality case.

## Before calculation

Compare a calibrated wave of speed one with a visible mixture having .60 weight at one and .40 at half speed. Both are gapless and have front one. Test one standing mode of wave number one at time $\pi$ in an equal-arm interferometer with ideal bright probability $(1+C)/2$ where C is the real normalized response. Reject pure speed one at 35 or more bright detections in 500 launches, gain .8 and absolute bias .01. Test both worst risks against .001. Independently calibrate spatial frequency, delay, mixing, losses and phase. Hold out this delay, retain misses.

Cross-check direct local coupled oscillator evolution with spectral sums, band-limited interpolation and randomized spectral mixtures. Refine interpolation truncation and sampling separately. Challenge sign, locality, exact speed, and spectral normalization. Seed 70014, analytic checks $10^{-9}$, report a truncation bound instead of imposing that tolerance on a finite series, sampling five standard errors. Remaining variants diagnostic.

## Search log

~~~text
"microcausality" luminal "exactly linear" dispersion relation speed of sound saturating bound Goldstone pole residue
site:arxiv.org "Microcausality" luminal "linear" real dispersion relations 2026 rigidity interacting branch slope equals light speed Heller
"causality" speed of sound equals speed of light implies "linear dispersion" Goldstone saturate luminal microcausality high frequency group velocity
site:arxiv.org "Bernstein's inequality" entire functions equality case cos derivative sup norm extremal function bounded on real axis Duffin Schaeffer
sharp Bernstein inequality entire functions exponential type equality second derivative at origin cosine interpolation formula Riesz
site:arxiv.org "microcausality" "Bernstein" entire functions dispersion speed bound derivative localized impulse Green function
site:arxiv.org finite propagation speed dispersion curves multiple branches massless slope conserved sum rules acoustic branches coupled oscillator causality
site:arxiv.org "causality" "speed of sound" "saturated" bound luminality exact dispersion relation free theory
site:arxiv.org "causality" "speed of light" "higher-order" dispersion relation saturate Heller Spalinski Withers perfect fluid 2023 2026
site:arxiv.org "Microcausality Bounds on Real Dispersion Relations" light speed equality extremal profile 2026
"Bernstein" entire function extremal "Duffin" cosine equality case derivative exponential type cosine cosine lower bound
site:arxiv.org "entire functions" Bernstein cosine lower bound comparison theorem extremal real type Duffin Schaeffer delta interpolation
site:arxiv.org "causality" "sum rules" speed of sound residue spectral density causality microcausality Goldstone higher branches multiple gapless
site:arxiv.org "microcausality" spectral density positive Fourier moments sum rules distribution causality real momentum no poles response wave retarded 2026
site:arxiv.org "microcausality" "Paley" "entire" k compact support retarded commutator bound real axis gapless branches time Fourier transform
~~~
