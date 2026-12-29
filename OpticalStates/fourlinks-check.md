# 41R · Why the sharp test is difficult

[Overview](fourlinks.md) · [Proof](fourlinks-proof.md) · [Design and screen](fourlinks-protocol.md)

## Instrument

Use eight calibrated orbitals in a fermion simulator and a known free source, allowing other free modes with a verified total spectral budget. Target a coherent one-promotion state with first amplitude $\cos(.20)$ and three equal amplitudes $\sin(.20)/\sqrt3$. Apply the preparation for integrated spectral half-width at most $.20\hbar$. Verify the local state independently by undoing the ideal star rotation and counting exactly the first-promotion determinant. Include all triggers, incorrect counts and missed readouts. The analyzer comes after the costed stage. Test its phases using independent controls.

The decisive calibration is on the two-promotion sector as well as the one-promotion sector. Spectroscopy of the observed single-promotion motion alone would underestimate the peak half-width of the star by a factor $2/\sqrt3$. Check that a single drive produces the predicted second-sector splitting. For general controls bound their entire spectral widths, including hidden modes, throughout each pulse. Include clock error in an upper bound on the budget.

* **One proposed test.** The angle extrapolation predicts certainty at cost .20. The [universal cap](fourlinks-test.csv) for these inputs and controls is .999866638. The demonstrated exchange achieves .999282204. If absolute bias stays below .000013336 per hypothesis, the midpoint .999933319 gives a one-sided risk below .01 with 325,408 independent trials by the [Bernoulli calculation](helpers-check.md). At least 325,387 successes rejects the specified full-budget model. Fewer rejects the promise of certainty. Intermediate probabilities remain possible. The exact boundary binomial risks are below .00117 and $1.6\,10^{-9}$.
* This is a prospective calculation for one setting chosen after an exploratory scan. No laboratory inference has been made. Include source contamination, higher-body errors, analyzer misidentification and missed events in the bias. Trace distance of the prepared input, integrated operator error in $\hbar$ units, and detection effect norm errors add conservatively. The required precision is severe. **Checking the two energy splittings first is much easier** and addresses a narrower claim about the particular exchange.
* Conventional quantum theory has the same obstruction. A classical complex network with the entire configuration graph has the same intensity evolution. A device built only for the single-promotion graph achieves the extrapolated angle. Such a result would show why the hardware model and width convention matter.

## Deterministic and random checks

[Script](fourlinks.py), [all sector strengths](fourlinks-data.csv). Direct signed fermionic hops on up to 924 states and independently assembled subset incidence matrices agree with the collective factors to $9\,10^{-16}$. Four pairs give the sequence $1,2/\sqrt3,1$. The deliberately truncated interaction retains the first entry and has zero second entry. Its unit-width success is real under a changed generator.

[46 complex controls](fourlinks-controls.csv), seed 4123. One- and two-body terms are built from signed annihilations, with and without two additional orbitals and a complex auxiliary state. Even with no permutation symmetry imposed, the direct amplitude and the second-sector amplitude obey the identity to $1.7\,10^{-17}$. [Time refinement](fourlinks-grid.csv) compares a sparse matrix exponential action, predicted two-state motion and classical fourth-order Runge–Kutta at 1, 4, 16 and 64 steps. Maximum refined discrepancy below $1.6\,10^{-13}$ against $10^{-8}$. Five and six pairs were held out. [Scalar bounds](fourlinks-cost.csv) are deterministic, with the small-angle cosine differences evaluated using products of sines. The [sampling table](fourlinks-sampling.csv), seed 4124, includes synthetic draws at the upper bound solely to check precision. No saturating trajectory at the bound is claimed.

From the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 use

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/fourlinks.py
python3 -B OpticalStates/fourlinks_plot.py
~~~
