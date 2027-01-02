# 77M · A quarter-turn reveals a shared pair

[Index](README.md) · [Prior work and test design](pairturn-protocol.md) · [Program](pairturn.py) · [Data](pairturn-data.csv) · [Checks](pairturn-checks.csv) · [Cutoffs](pairturn-grid.csv) · [Trials](pairturn-trials.csv) · [Replay](README.md#replay)

**A pair picks up twice the angle.** When both photons are in the same arm, reversing its sign multiplies their joint amplitude by $(-1)^2=1$. Turn it by a quarter cycle instead and the joint amplitude changes sign. At a balanced mixer this can switch the chance of seeing an empty exit between one half and zero.

![Shared two and shared six photon inputs have the same sequence of signs at the four marked phases. The overlap control limits what independent preparations can do.](pairturn.png)

There are two catches. Six photons can give the same alternating pattern at a smaller scale. Even ordinary coherent waves generate a four-phase signal in a saturating counter. We still need the four measurements of overlap between paths from [77K](fringeandblank.md). The combined test can certify path entanglement under the quantum analyzer model. It cannot count the photons in the original source.

## Four readings of one exit

Keep the [77L assumptions and apparatus](oddprofile.md#claim-and-apparatus). Let $F(\phi)$ be the probability of silence at the difference port when the second input is advanced by angle $\phi$. A different random setting applies to each scheduled trial. Keep the four switch measurements giving $C$, the chance that both arms were occupied after fixed loss and before ideal detection. First suppose there are no dark events.

$$
D_2=\tfrac12[F(0)+F(\pi)-F(\pi/2)-F(3\pi/2)].
$$

For **all separable states of the two paths**, including arbitrary internal modes and photon numbers,
$$
\boxed{2|D_2|\le 2\sqrt C-C.}
$$

### Why the extra factor of two is valid

For a product input $\rho\otimes\sigma$, independently randomize each local sign in the mathematical calculation. Write $\bar\rho=(\rho+R_\pi\rho R_\pi^\dagger)/2$ with $R_\phi=e^{i\phi\hat n}$ and use the same prescription for $\sigma$. This changes neither occupation probability. The relative phase acquires either zero or $\pi$ with equal probability. The measured difference $D_2$ is therefore the empty-exit probability for these averaged states minus that probability after one more quarter-turn.

In the real inner product of [77L](oddprofile.md#geometry-of-the-proof), write $Q_{\bar\rho}(z)=\langle z|\bar\rho|z\rangle$ and let $S$ rotate the argument by a quarter-turn. On these sign-invariant functions $S^2=I$. Since $S$ preserves the measure it is self-adjoint there. Consequently $P=(I-S)/2$ is an orthogonal projection, and
$$
D_2(\rho,\sigma)=2^{m+1}\langle P Q_{\bar\rho},P Q_{\bar\sigma}\rangle
$$
for $m$ matched internal modes with the same measure as before. This gives the same Cauchy–Schwarz reduction to two self-comparisons.

Put $u=\Pr_\rho(\mathrm{occupied})$. In the self-comparison both inputs are empty with probability $(1-u)^2$. At either phase, **the two exits now have equal empty probabilities**, because a sign reversal exchanges the exits while leaving the averaged input unchanged. Off the joint vacuum, at most one exit can be empty. Thus each empty probability ranges from $(1-u)^2$ to $(1-u)^2+[1-(1-u)^2]/2$. Their difference is at most $u(2-u)/2$. The lower endpoint follows from total-number conservation. The projection formula makes the self-difference nonnegative.

For the second source put $v=\Pr_\sigma(\mathrm{occupied})$. We get
$$
|D_2|\le\tfrac12\sqrt{uv(2-u)(2-v)}
\le\sqrt{uv}-uv/2.
$$
Use $C=uv$ for products and concavity for mixtures. The bounded-operator and finite-mode limit arguments of 77L apply. An independent common dark probability scales $C,D_2$ equally, preserving the bound.

### How tight is it?

* Two identical independent local superpositions $\sqrt{1-u}|0\rangle+\sqrt u|2\rangle$ give $C=u^2$ and $D_2=u(1-u)$. Their ratio to the bound tends to one at low occupation. No larger uniform coefficient can replace the 2.
* Aligned identical coherent inputs of intensity $x$ give $u=1-e^{-x}$, $C=u^2$ and $D_2=u^2/2$. They approach the limit at the bright end. The optimal separable curve at **intermediate** $C$ remains open.
* Just taking $F(0)-F(\pi/2)$ gives $u$ on these same waves. This exceeds the putative bound $u-u^2/2$ for every positive $u$. Dropping the two opposite settings while keeping this bound fails. No minimality claim for all possible designs follows.

### What the phase cycle selects

For $2k$ equidistant phases, let $D_k$ be the mean of $F$ on even steps minus its mean on odd steps. A Fourier term $e^{i\ell\phi}$ contributes 2 if $\ell=k\bmod 2k$ and zero otherwise, by a finite geometric sum. This is ordinary [phase cycling](pairturn-protocol.md). A coherent superposition $(|n,0\rangle+e^{i\theta}|0,n\rangle)/\sqrt2$ gives
$$
F(\phi)=2^{-n}[1+\cos(n\phi+\theta)] .
$$
Thus $D_2=2^{1-n}\cos\theta$ for $n=2,6,10,\ldots$, otherwise zero. All have $C=0$. An ideal pair at $\theta=0$ gives .5 and a six-photon state gives .03125. A pair with relative phase $\pi/2$ is invisible to the chosen real contrast. The alternating measurements do not determine $\theta$ or $n$.

## Registered test

Use a pair in the equal coherent superposition of both photons left and both right. Each arm has independent per-photon survival $\eta_A$ or $\eta_B$. Only survival of both photons keeps the off-diagonal term. Hence $C=0$ and
$$
2D_2=(1-d)\eta_A\eta_B V\cos\theta
$$
for dark probability $d$ per gate and coherence fraction $V$. This is the conventional quantum prediction. The supplied state and detector law remain assumptions.

The tangent at $C=.16$ gives $2D_2-1.5C\le.4$. Choose each mixer phase with probability .1 and each switch setting with probability .15. Score success on silence for the even steps and on a click for the odd ones. For the switches score a click for blank or both and silence for either single. The mean is $.5+(2D_2-1.5C)/10$. A missing record uses the silence fallback. Keep every attempt.

Use the [same independent calibration checks](fringeandblank.md#a-fixed-test-with-no-fitted-fringe), including all four angles, recovery, the common detection gate, orthogonality in the switch settings and any dependence of dark events on the phase control. A false click on 60% of the odd phase settings alone would give .62 success on vacuum. The individual dark controls are essential. The nominal alternative uses both transmissions .8, $V=1,\theta=0$, $d\le.01$. Allow .01 arbitrary contamination replacing good launches and .004 conditional success bias in either direction. This gives the null ceiling .544 and alternative floor $.99(.5+.99\cdot.8^2/10)-.004=.5537264$.

For 100,000 scheduled launches reject separability with the stipulated controls from **54,888 successes**. [Conditional binomial tails](pairturn-trials.csv) give sampling risk .000981 rounded up and power above .9989 before allowing .001 joint calibration failure. The combined false-rejection bound is below .002. If both this and the 77K/77L sign test are run, a union bound is below .004 including both calibrations. No selection among other angles or thresholds. Halving the coherence makes this particular decision nearly powerless. No experiment was run.

## Independent calculations

Run **python3 LocalExchange/pairturn.py** in the [replay environment](README.md#replay), seed 77013. One method exponentiates the full number-conserving mixer in every total-number sector and applies the chosen phases. The other groups amplitudes by second-arm occupation modulo $2k$. For each sector it adds **four** times the real product of each residue amplitude conjugate with its partner $k$ steps away, counting the pair once. A first draft used two and failed the direct check. The two conjugate terms and the two phase averages supply separate factors of two.

[Examples](pairturn-data.csv) include occupations through 10, independent local pairs and an ordinary coherent wave. [Cutoff refinement](pairturn-grid.csv) reaches 48 per arm with error below $10^{-8}$. [Random products and mixtures](pairturn-checks.csv) vary occupancy and sample count separately. [Synthetic batches](pairturn-trials.csv) use 100,000 binomial samples per case. The geometric bound is a conditional proof. The probability calculations give a possible measurement, with no change to quantum theory.
