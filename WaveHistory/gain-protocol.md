# 27R · How much of the meter has to be supplied?

28 December 2026 UTC · [Source d8e95da](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d8e95dab583c401bef2d4bae16abf9ef580e39c0) · [Previous question](intersect-proof.md)

## Small claim and prior results

Try replacing the complete normal reading law in 27Q by exact unit gain, unbiased readings and variance at most one on real pulses labeled by an open interval. The amplitude overlap of pulses at $y,z$ is $\exp[-(z-y)^2/8]$ with consistent phases. Keep the angle premise. The reading can initially have atoms. Determine if the exact implication survives small extra variance or a finite calibration list.

* The Gaussian efficiency phenomenon is established. [Gérard Letac, York lecture (2008), Proposition 5, p. 16 and example p. 19](https://www.math.univ-toulouse.fr/~letac/CramRao.pdf#page=16) identifies the exponential family from attainment of the Cramér–Rao bound in a regular Fisher model and the normal in a location family. [Nishiyama, preprint v2 (2021), Theorem 1(a,b), Eq. (8), Remark 1](https://arxiv.org/pdf/2010.13548#page=2) bounds affinity by $(\sigma_P+\sigma_Q)/\sqrt{(\sigma_P+\sigma_Q)^2+(\mu_P-\mu_Q)^2}$, sharp on two points. This already gives the limiting variance obstruction. The question left is joint rigidity for an interval without assuming a differentiable likelihood, common support or translation covariance.
* [Braunstein and Caves, PRL (1994)](https://doi.org/10.1103/PhysRevLett.72.3439), [Barndorff-Nielsen and Gill (2000), Eq. (7)](https://arxiv.org/pdf/quant-ph/9808009) and [Barndorff-Nielsen, Gill and Jupp (2003), Theorem 2, Eqs. (27), (29)](https://arxiv.org/pdf/quant-ph/0307191#page=26) connect distinguishability to quantum measurements. The last uniform attainment result assumes an everywhere positive state and a smooth score with simple spectrum at some point. [Oh et al., PRA (2019), §IV A](https://doi.org/10.1103/PhysRevA.100.012323) treats optimal displacement measurement within quantum theory. We test an arbitrary map to probabilities with one metric bound. [Lax, 2026 preprint, Theorems 2–3](https://arxiv.org/pdf/2604.27339#page=9) considers calibrated finite projective outcomes. See also the [27Q screen](intersect-protocol.md) for the separate mixture premise.
* Stability by the Gaussian spectral gap is standard. Compare [Cazacu et al., Theorem 1.3, preprint version](https://arxiv.org/pdf/2211.14622#page=6) for uncertainty deficits and distance to families of optimizers. Here the target scale and origin are fixed. [Variance and sensitivity, 2026 preprint, Theorem 3.13](https://arxiv.org/pdf/2610.35858) treats a combined statistical bound. [Nishimori and Matsuda, 2025 preprint](https://arxiv.org/abs/2506.12732) study attainment for a different geometry.
* Unbiased rounding and its variance are established [SIAM (2021)](https://doi.org/10.1137/20M1334796), [NeurIPS (2020), supplement D, Proposition 4](https://proceedings.neurips.cc/paper/2020/file/099fe6b0b444c23836c4a5d07346082b-Supplemental.pdf#page=4). Applying a common random output channel contracts statistical distance and preserves mixtures. The finite span ambiguity is familiar from incomplete tomography. Compare [Gaussian measurements for state tomography, Theorem 1](https://arxiv.org/abs/1308.2083), which concerns separating states with known measurements.

Searched the regular estimation literature and subsequent quantum attainability work, nonregular bounds, stability, tomography and quantization. The exact combination with the two backgrounds in 27Q was not located. Some links only supplied preprints, search excerpts or abstracts. No exhaustive citation tree or priority claim.

## Freeze before calculation

1. Compare a single calibrated quadrature in the ordinary coherent-state model to a classical displaced signal plus unit normal noise. Both predict a normal reading on these inputs. Try deriving it by finite differences of square roots of measures. Test the scale, failure labels and the extension from an interval. Compare exact and approximate variance assumptions, first with a common translated law, then without it. Do not fit the displacement scale to the output noise.
2. Check the finite-difference argument numerically at separations 1 through 1/128 by halves using inner products and a separate real-line quadrature (absolute squared-norm tolerance $10^{-9}$). Test a broadened normal. For finite calibration use only the two pulses centered at $\pm0.56$, reflect about their span, and compare the held-out first excitation in the central band $[-0.5,0.5]$. Check by a separate numerical projection, with held-out symmetric pairs at 0.2, 1 and 1.6. Repeat a case with the identity. No fitted parameters.
3. Try unbiased stochastic rounding to steps 0.4, **0.2 primary**, 0.1 and 0.05 and an optional continuous uniform jitter of half-width $h^3$. Compute moments and a lattice harmonic by an independent cell integral and analytic bounds. Check convergence on increasingly fine quadrature and support truncation. Examine one fixed coarse statistic as resolution changes. For a synthetic instrument use $y=0$ primary and $0.37$ held out, 20,000 independent launches per condition, half-sample check, seed 271800. Keep misses with score zero. Compare the cosine at the primary reciprocal spacing, test size 1%, 95% power, total systematic allowance 0.01 per model. One directional primary contrast only. Report the error budget and why this tests detector resolution.
4. Preserve a failed case if the infinite theorem has no uniform total variation version. Assess whether the claim saves any independent physical assumption when combined with 26L and 27Q. Separate probability law, individual mark, frequency scale and action scale.

## Search log

~~~text
m3232  derive homodyne Gaussian outcome law coherent state family from quantum Fisher information saturation unit variance Cramer Rao equality optical quadrature readout unknown POVM
m3233  Gaussian shift family characterization Fisher information variance equality Cramer Rao normal distribution location estimates efficient estimator Pitman convolution theorem
m3234  "efficient estimator" "normal" constant variance equality Cramer Rao exponential families Gaussian Fisher score variance all parameter values characterization
m3235  quantum metrology homodyne coherent state displacement unique unbiased estimator variance quantum limit Gaussian POVM covariant observable optimal quadrature Fisher efficiency
m3236  "homodyne" "optimal measurement" "coherent states" displacement parameter estimation quantum Fisher uniqueness variance Gaussian real amplitudes states measurement condition Cramer Rao
m3237  "Fisher information" "Born rule" Gaussian distribution measurement calibrated unbiased variance Fisher non-expansion Cramer Rao Lax uniqueness quadrature linear gain noise
m3238  Fisher metric contraction Fubini study "Cramér" Gaussian pointer homodyne measurement readout position derives Born probability geometry saturation displacement coherent
m3239  Hellinger differentiability local Lipschitz square roots saturation unbiased Cramer Rao constant variance exponential family quantum measurement efficiency
m3240  quantitative stability Cramer Rao inequality translation family Gaussian relative Fisher information Hellinger H1 norm spectral gap Poincare bound variance sharpness
m3241  quantitative Heisenberg Pauli Weyl uncertainty stability variance gradient ground state Gaussian closeness spectral gap Poincare inequality sharp constant 2026
m3242  "Fisher information" "stability" Cramer Rao bound L2 closeness Gaussian square-root density harmonic oscillator gap translation family quadrature
m3243  variance rigidity quantum coherent state real line measurement heterodyne optimal displacement purity uniquely identify homodyne via unbiased noise measurement theorem QFI
m3244  nonlinear response probability quantum "Born rule" "variance" no signaling quadrature Gaussian probabilities minimum uncertainty convolution wave amplitude purity measurement
m3245  unbiased variance efficient estimator exponential family Gaussian weak regularity Hellinger distance differentiability hidden discrete family likelihood estimates inequality Barankin Cramer Rao
m3246  characterisation normal distributions equality Cramer Rao bounds under differentiability in quadratic mean score saturation known mean param MLE efficiency shape normal
m3247  "location family" variance lower bound "Hellinger" efficiency Cramer Rao Fisher optimum normality sample quadratic mean differentiability
m3248  optimal unbiased estimators coherent states quadrature Helstrom Yuen Lax Holevo Gaussian translation quantum estimation unique optimal measurement unbiasedness efficient
m3249  metric non-expansion "Born rule" unknown readout calibrated variance reference data coherent Gaussians convergence quantitative stability Fisher 2026
m3250  "Gaussian" "quantum Cramér-Rao" "displacement" unique measurement coherent state probability equivalent homodyne minimax Holevo 2026
m3251  optimal quantum measurements Gaussian shift model unique minimizing variance homodyne quadrature "coherent states" Holevo estimation one parameter heterodyne quantum Fisher
m3252  coherent proof by equality Hellinger probability vectors shifts Fisher variance exponential family quantum readout stability noisy discrete singular outputs
m3253  quantized Gaussian shift "efficient" discretization Cramer Rao Hellinger approximate efficiency discrete counterexample normal unbiased measurement random rounding dithering
m3254  finite displacement Hellinger information variance expectation angle inequality probability measures quantum Cramer Rao differential Hellinger Chapman Robbins minimum variance Loschmidt
m3255  nonregular quantum Cramer Rao finite difference Hellinger distance fidelity bounds parameter estimation biased probability mean Suzuki Tsuda Matsumoto
m3256  Cramer Rao inequality Hellinger statistical model non differentiable family mean second moments Hellinger distance DQM moments expectation derivative Fisher regularity Pollard mean differentiability weak
m3257  Hellinger distance lower bound means variance probability distributions Nishiyama equality two points moment inequality
m3258  "variance" "Hellinger distance" lower bound two means probability triangle inequality Wasserstein parameter derivative Fisher
m3259  equality case Cramer Rao constant variance efficient estimator Gaussian "exponential family" normal distribution characterization notes
m3260  normal distribution efficient unbiased estimator equality constant variance exponential family Cramer Rao Fisher information one parameter proof "Gaussian"
m3261  quantum nonexpansion "Gaussian" estimator global saturation unbiased quantum Cramer Rao law all parameters unknown probabilities optical displacement variance
m3262  "stability" Cramer Rao Fisher estimation gaussian shift variance quantitative approximate efficient normal distribution families characteristic functions normal approximation
m3263  "Cramér–Rao" stability approximate equality Gaussian Wasserstein normal distribution estimator efficient constant variance bound characteristic function
m3264  Fourier characteristic function Cramer Rao efficient estimator gaussian location near equality stability score integration parameter Hellinger metric Gaussian approximation
m3265  minimal normal transport Cramer rao estimation accuracy Hellinger probability output nonlinear calibration derive gaussian measurement uncertainty coherence 2026
m3266  Gaussian Poincare Fisher information closeness relative Fisher Hellinger distance Gaussian scale deficit stability Cramer-Rao inequality score bound
m3267  "Gaussian" "Fisher" "Hellinger" Poincare inequality bounds distance normal distribution Cramer Rao efficiency Gaussian approximation
m3268  "Stability of the Heisenberg-Pauli-Weyl" uncertainty principle L2 distance Gaussian closest Hilbert norm deficit Cramer Rao Fisher 2026
m3269  Nishiyama "tight lower bound" Hellinger means variances followup citations 2021 2026 arxiv improved generalization
m3270  "efficient estimator" unbiased equality Rao Cramer "exponential family" lecture math STAT constant variance Gaussian efficient estimator characterization
m3271  "equality" "Cramér" "variance" "Hellinger" nonregular Fisher mean estimate derivative regularity Gaussian finite differences shape
m3272  "Equality" "Cramér" "quantum" one parameter global efficient exponential family Barndorff Gill extension Braunstein Caves
m3273  "Cramér" "Hellinger" finite difference expectation projective norm inequality moments uncertainty Fleming 1973 quantum state unequal systems
m3274  stochastic rounding unbiased minimum variance between neighboring points Croci higham variance error upper two neighboring step
m3275  "stochastic rounding" "variance" absolute error one quarter quantization variance minimum uniform grid
m3276  "Gaussian" calibration coherent states complete subsets phase space real line total set quantum detector tomography number finite coherent probes null space
m3277  "Fisher information" "Cramer" "DQM" efficiency equality exponential family gaussian distribution mean variance Hellinger differentiable shift
m3278  "quantum statistics" "Barndorff" "Gill" quantum exponential models uniform attainability theorem measurement variance efficient estimator Gaussian Fisher
m3279  "Barndorff" "Gill" "Jupp" information geometry uniform attainability theorem quantum exponential models extension follow up 2026
m3280  "Stability" "Heisenberg" uncertainty quantitative sharp L2 inequality McCurdy Fathi 2025 Gaussian normalized
m3281  authors Lax projective rigidity Born probability metric nonexpansion preprint followup 2026
m3282  "unbiased" "coherent" estimation "variance" equality characterization homodyne position estimator Gaussian measurement Ozawa linearity detector tomography optimum observables
~~~
