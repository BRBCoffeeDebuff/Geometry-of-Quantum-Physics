# 41N · Two totals per launch

[Reader guide](totals.md) · [Derivation](totals-proof.md) · [Frozen comparison](totals-protocol.md)

## What an instrument would report

On every independent source trigger choose an axis before readout, independently of the source. In each lower, upper pair measure in the original basis for $z$, or the eigenbasis of $J_x$ or $J_y$ via a balanced splitter at one of two phases. Count the totals $a',b'$ in its two output groups. Write $n=a'+b'$ and $d=(a'-b')/2$. All outcomes including empty and double occupations are used. No resolution of which orbitals contributed to each total is needed. This is a proposed test of **fermionic** orbital preparations. The same counts from a photon counter have a different algebra.

| Setting | Probability | Contribution $g$ | Range |
|---|---|---|---|
| $x$ | $3/14$ | $d^2-n/4$ | $[-1.5,1.5]$ |
| $y$ | $3/14$ | $d^2-n/4$ | $[-1.5,1.5]$ |
| $z$ | $8/14$ | $-2(a'-1)^2$ | $[-8,0]$ |

For selected setting $i$, lower range end $l_i$ and probability $p_i$, log $Y=-11+(g-l_i)/p_i$. Its mean is the sum of the three setting means, exactly $\langle H\rangle$. Its range is $[-11,3]$. Log unreadable launches separately and assign score zero, propagating their contribution as bias. This differs from observing both counters empty. Uncontrolled censoring precludes a conclusion.

* One primary comparison. All free sources score at most zero. A 95% target plus 5% reference preparation has mean 1.8. Classical random assignment to one matching promotion with independent balanced transitions in the transverse tests gives zero. An unrestricted classical box aware of the setting has no such limit. Conventional fermion quantum mechanics supplies the entire calculation.
* Independently calibrate the modes and both quadratures using known superpositions, and the response to all sixteen pairs of totals using different orbital patterns within each total. Check phase alignment, number saturation, leakage and correlations with setting. Only use diagonal response on the strength of an independent validation. Require at most .05 absolute total score bias, e.g. .02 in operator norm on the summed rotated effects, .02 from counting and .01 from erasures and drift. A uniform pattern error probability $e$ costs at most $14e$ in the score. A missing fraction $f$ assigned zero costs up to $11f$. At 1% independent loss per particle the target shifts by $-.0598$, outside the full budget.
* [Cut](totals-test.csv). For 625 independent launches reject the free upper bound when $\bar Y>.90$. At or below .90 reject the promise of mean at least 1.8. Each one-sided error under its respective hypothesis is at most $\exp[-2(625)(.85/14)^2]<.01$ conditional on the calibration guarantee. Neither decision establishes the alternate hypothesis. To quote a separate one-sided lower confidence bound on local fidelity at risk $\alpha$, use $\max(0,\bar Y-.05-14\sqrt{\log(1/\alpha)/(2M)}-1)$ for $M$ launches. Reserve its error budget if drawing both inferences. Other axis and loss studies are diagnostic only.

## Replay and negative controls

[Code](totals.py) builds raising operators by signed fermionic bit flips. It separately rotates occupied columns, computes all exterior minors and sums the resulting detector patterns, including the hidden occupations. A third check works directly with the reduced covariance. No wave or detector dynamics are integrated here.

* [420 random determinants](totals-data.csv) across two, three and four pairs, zero or two spectators, seed 4115, all particle totals including the endpoints. Four pairs held out. Largest discrepancy or positive bound excess below $5.7\,10^{-14}$, tolerance $10^{-9}$. [All sectors](totals-sectors.csv) compare exact angular momentum predictions and dense diagonalization.
* [Equal rotations](totals-curve.csv) and [sources](totals-sources.csv). At $x=1/3$ either omitting the count penalty or repeating $x$ in place of $y$ gives a false positive of $4/3$. The true free score is zero. The wrong setting also passes calibration on the intended target. A test on known **free** probes is essential.
* [Loss](totals-loss.csv) separates thinning of each detected particle from loss of an entire trigger independently of the readout. [Sampling](totals-sampling.csv) uses seed 4116 for nested samples up to 100,000. The promised mixture gave 1.7213 in 625 trials and 1.7905 in 100,000, with predicted standard errors .1212 and .00958. These draws quantify finite counts only. No experimental data were acquired.

Run from the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/totals.py
python3 -B OpticalStates/totals_plot.py
~~~
