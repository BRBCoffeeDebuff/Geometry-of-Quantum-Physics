# 39V · Independent calculations and an outgoing counter

[Reader](remains.md) · [The two balances](remains-proof.md) · [Individual probabilities](remains-empty.md) · [Protocol](remains-protocol.md)

## 1. What to record

Use one launch per trial with vacuum or one prepared photon in the [39U mode](recognize-proof.md). Keep the cubic gate, pointer preparation and position decision $|Y|>3.8905918864$. Route the outgoing line to a separately powered, delayed mode selector and on/off counter matched to the freely transmitted mode $v$. This second measurement is granted access to the whole outgoing mode, including the parts outside the meter gate. It has no feedback path. Use one registered gate per source clock and one coincidence window covering the calibrated delayed readout. Keep launches far enough apart to cover both recovery periods and the mode tails to the required accuracy. A finite window that clips the mode must count that mismatch as loss.

For a calibrated efficiency of 0.8 and independent dark probability 0.001 per gate, the [four record frequencies](remains-counter.csv) are

| Prepared input | Neither | Pointer only | Monitor only | Both |
|---|---:|---:|---:|---:|
| Vacuum | 0.6053523 | 0.00000357 | 0.3945477 | 0.00009643 |
| One photon | 0.2742752 | 0.00002614 | 0.7245734 | 0.00112531 |

The unusually high vacuum monitor rate is an important prediction. With the interaction disabled the monitor should see only its dark rate on vacuum. Operate the switch on blank inputs and measure the added mean outgoing energy separately. Independently characterize efficiency versus temporal mode, leakage of the drive, cross-talk between the two registers, accidental coincidences, reference drift, number impurity including multiple photons, pulse timing, loss and recovery. Calibrate the pointer threshold with separate blanks. Report no-result and saturated trials and allow their worst-case assignments. If the source is a known mixture of vacuum and one photon take the corresponding convex combination. Other source components of total weight $\epsilon$ can change any joint probability by at most $\epsilon$ relative to the uncontaminated mixture. Coherent preparation errors require an appropriate trace-distance bound.

**Prospective primary comparison.** Use 25,000 independent one-photon trials. The model predicts $P(\mathrm{both})\ge0.8(p-bd)>0.00085$ by [the rate inequality](remains-empty.md). The claim that $v$ is always empty on yes with the same pointer marginal gives at most 0.000002, from independent dark events. Allow an aggregate systematic uncertainty of 0.00005 in either joint prediction. This includes uncertainty in the pointer rate and all missed opportunities. At seven or more coincidences reject that empty-mode prediction against this instrument. At six or fewer reject the stated instrument against that alternative. With probabilities bounded by 0.000052 and 0.0008 on the two sides, the [binomial error bounds](remains-test.csv) are below 0.00041 and 0.00026. This planning calculation assumes the stated calibration was achieved. No error rate is assigned to exploratory settings. Check the full record as well. A rate incompatible with both hypotheses calls for a model audit.

This is a test of the proposed meter and an additional **empty output** claim, within ordinary quantum optics. Destructive absorption followed by emission could also give coincidences. A passive ideal counter that takes the entire pulse would instead have a different pointer marginal. There is no Bell experiment or two-photon anticorrelation comparison in this single-line setup. No laboratory test has been performed.

## 2. Two calculations of the outgoing state

In the notation of the [proof](remains-proof.md), take $h=\Phi^{-1}(1-d/2)$, $M_2=d+2h\varphi(h)$ and $M_4=3M_2+2h^3\varphi(h)$. Under vacuum, conditioning on the standardized position $Y=y$ gives $z=(\sqrt V y+Z)/w$ with $Z$ standard normal. Differentiating the pointer wave at fixed position multiplies it by $\sqrt V(y-\sqrt V Z)/(2w)$. These identities give
$$
t=(V M_2+d)/w^2,\quad I_0=V(M_2+Vd)/(4w^2),
\quad I_1=jI_0+\frac{bV}{4w^4}[V M_4+(V^2-4V+1)M_2+3Vd].
$$
For the finite optimized readout use the [stored columns](recognize-basis.csv), reconstructing the exact contraction and thinning factor from the [39U check](recognize-check.md). Integrate the original translated pointer overlaps and their derivatives by Gauss–Hermite quadrature. Evaluate vacuum projections by integrating the amplitudes before squaring. In the unconditional calculation the momentum generates a random coherent kick with mean squared amplitude $V/4$ in mode $u$. This gives whole-field vacuum probabilities $(1+V/2)^{-1/2}$ and $(bV/4)(1+V/2)^{-3/2}$ respectively.

**Independent calculation.** Expand the exiting field in oscillator levels $k$ of $u$ and zero or one of $r$. For pointer position the coefficients of the vacuum-input branch follow by expanding
$$
\frac{\sqrt w}{(2\pi)^{1/4}\sqrt T}\exp[-w^2 y^2/(4T)]
\exp[\sqrt V w y x/(2T)-V x^2/(4T)],\qquad T=1+V/2,
$$
in powers $x^k/\sqrt{k!}$. For pointer levels $n$, the same transform of the Hermite overlaps of 39U gives the generating function in $x^k y^n/\sqrt{k!n!}$,
$$
\sqrt{(1-q)\sqrt{1-q^2}}\,
\exp[(-q x^2+2\sqrt{q(1-q^2)}xy+q^2y^2)/2].
$$
Both follow by a unit Gaussian integral against $e^{xz-x^2/2}$. Form the photon coefficients $x_k,y_{k-1}$ in [§2](remains-empty.md#2-the-original-mode-alone). Directly count levels, rotate the mode pair and use the full frequency matrix. Its off-diagonal element is $H_{ur}=(\sqrt{VH_v}-aH_u)/c$. Omitting interference gives 45.15 energy units on the primary finite yes branch instead of 43.09. Pricing all counts at $H_v$ gives only 25.81.

For the downstream test the no-click operator without dark events is $(1-\xi)^{N_v}$ at efficiency $\xi$. It acts on each photon by $I-\xi vv^*$ in the symmetrized product. The code evaluates the matrix elements between $|k,0\rangle$ and $|k-1,1\rangle$ using this two-by-two contraction. The unconditioned no-click rates follow by averaging a displaced vacuum or displaced photon over pointer momenta. With $K=bV/4$, $L=1+2\xi K$, they are $L^{-1/2}$ and $L^{-1/2}(1-\xi+\xi^2 K/L)$ before dark counts. Subtract the yes contributions to get all four frequencies.

## 3. Check and repeat

The [level sweep](remains-grid.csv) increases the cutoff from 24 to 320. The [integration check](remains-integration.csv) refines nodes independently. The 16-node finite test missed the conditional energy by 7.2, and 24 levels missed it by 0.47. With the final settings, direct counts and derivative estimates agree within $10^{-6}$ on all three caps. The position integral uses symmetry and cuts the normal tail at 14. The omitted contributions for the first moments are Gaussian tails times quartic polynomials. These numerical agreements are convergence checks. The universal [rare-event bounds](remains-bounds.csv) use a separate rational argument.

Use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 as in [Replay](README.md#replay) in a disposable copy.

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/remains.py
python3 -B OpticalStates/remains_plot.py
~~~

The [solver](remains.py) uses the 39U basis as input, without changing it. The [checker](remains_cert.py) runs separately. The [plot](remains_plot.py) and six tables including [the full outcomes](remains-data.csv) reproduced byte for byte. No random seeds or sampled trials enter these calculations.
