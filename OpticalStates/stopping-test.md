# 38P · Measure the strength cost of blanks

[Reader](stopping.md) · [Protocol](stopping-protocol.md) · [Proof](stopping-proof.md) · [Scores](stopping-scores.csv) · [Decision](stopping-test.csv)

## Preparation and record

Use a single calibrated pulse shape, coherent amplitude $m/2$ real along the reference phase. Its mean number is $m^2/4$. Draw $m$ independently with density proportional to $\operatorname{sinc}^4(0.15m)$ on $[-64,64]$. Use new preparations and independent probe records. Keep the preparation settings hidden from the controller. For every launch log the displacement, probe history, applied strengths, completion time, outcome and missing records. The width budget is the interaction with the **unit displacement**, as defined in the [proof](stopping-proof.md), accumulated until the record is final.

The ideal reference is an empty-mode test with all blanks returned by width one and $\Pr(Y=1\mid m)=e^{-m^2/4}$, where $Y$ denotes a blank. This is a target specification. A direct ideal projection can implement the probability in standard quantum theory, but cannot be assigned such a width inside the restricted linear model. A classical Poisson counter supplied the mean also reproduces the rate. The competing model is any adaptive receiver in the theorem with all terminal blanks finite. It can exceed width one as often as it likes. Use
$$
J=Y\cos(1.62m)-{\bf1}\{Y=1,\ W_{\rm record}>1\}.
$$
Thus a late blank can never add a positive score. Late means beyond a strength budget, independent of the value of the lab clock. The statistic uses unconditional probabilities. Among records with $W\le1$, take the increasing union over finite decision depths.

## Prediction and finite aperture

The [spectral test](pulses-proof.md) gives zero all-line cosine average for the probability of a blank by the cap. The weight ends at frequency 0.6 and $1.62>1+0.6$. This statement holds first at finite depth by the bound on the analytic continuation (equivalently Fourier support), then by bounded convergence. Explicitly the contour for $p(z)e^{i1.62z}f_{1,n}(z)$ can be shifted upward. On height $y\ge1$ its modulus is at most a constant times $e^{-0.02y}/|z|^4$ and the vertical sides vanish. Take the real part. The omitted probability beyond the aperture is at most $u=1/[\pi(64\cdot0.15)^3]$.

* Adaptive linear model with late penalties gives $\mathbb E J\le u/(1-u)=0.000359909\ldots$.
* Ideal target gives $\mathbb E J\ge(0.02073-u)/(1-u)=0.020377552\ldots$. The all-line integral is $3a\,\mathbb E e^{-(1.62+U)^2}/\sqrt\pi$ with $a=0.15$ and $U$ the sum of four uniforms on $[-a,a]$. The [code](stopping.py) certifies the lower bound 0.02073 by rational moments, the degree 25 Taylor lower polynomial and $1/\sqrt\pi>0.5641$. Direct integration on the actual aperture gives 0.02074116.
* Therefore matching just the ideal **unpenalized** cosine average to the conservative lower bound requires at least 0.02001764 late blanks per launch under the adaptive model. A mean absolute mismatch $\epsilon$ in the final rates weakens this floor by at most $\epsilon$. This is a necessary finite resource cost. The exact all-input Gaussian requirement is stronger and is already impossible for finite blank completions.

## Decision and controls

Take 255,342 independent launches, no early stopping of the experiment. The endpoint midpoint is 0.01036873046. Allow 0.001 systematic shift on each prediction. With $t$ half the endpoint separation minus 0.001, Hoeffding gives $\exp(-2nt^2/9)\le0.01$ in each direction because $J\in[-2,1]$. Above midpoint reject the restricted adaptive model including its resource accounting. Below midpoint reject the ideal response with blanks completed by the cap. Equality is unresolved. The second rejection alone does not identify whether the timing or the rate failed.

Keep incomplete, ambiguous and unclassified launches as intervals of possible scores, up to the entire $[-2,1]$ if necessary. Require the whole mean interval to cross the relevant threshold. In particular a silent trial is never automatically certified as vacuum. Set and record a finite laboratory deadline before data collection and include any unresolved trials. A missing fraction of 0.5% can alone make the result ambiguous.

Independently verify the mode amplitude by homodyne calibration, pulse strength by response to known drives, and readout and recovery on known ground and excited atoms. Allocate, for example, 0.0004 in score to input and weight errors, 0.0003 to wrong bits and 0.0003 to remaining drift. A wrong bit can cost two units of score. Bound widths conservatively and classify values straddling one as ambiguous. Independence, model restrictions and calibration coverage are separate conditions. Loss, multiphoton preparation errors, dark events, dead time and setting-dependent censoring must be bounded or included before a decision. This protocol reads matter probes and has no coincidence selection. The risk excludes any additional calibration failure probability. The alternative noisy Gaussian, random schedules and feedback controls in the tables are diagnostics only. No laboratory claims.
