# 36S · What to put on the optical bench

[Read first](ruler.md) · [Bound](ruler-proof.md) · [Prior art and design](ruler-protocol.md)

## One binary comparison

Calibrate a real axis and amplitude scale in one mode using a reference and a blank. Set a driven transformation to stretch by $g=2$ and compress by $1/2$. Use weak sine and cosine probes to measure both gains in an independent run. Disconnect the input. On every launch choose an independent normal real displacement with standard deviation $\sqrt{3.75}$ in these units, keeping the source blind to the draw. Displace against the reference and record the quiet bit. Keep every launch. The signal may be any state in the calibrated plane. For a blind primary choice, compare the target pure stretched vacuum with any independent mixture of ordinary coherent waves. A standard photon detector asks for zero marks after displacement. A classical coherent mixture with Poisson registration gives exactly the same wave ceiling.

In the [primary](ruler-test.csv) the target probability is .4. The best coherent mixture has at most .34299717. Choose the target above .37149859, otherwise the coherent family. For independent trials and at most .002 absolute bias, the one-sided wrong classification probability is bounded by
$$
\exp[-2n((.4-.34299717)/2-.002)^2].
$$
At **3,279 launches** this is below .01 for either predeclared option. A result above the cutoff challenges the calibrated independent coherent-mixture model. Other nonclassical states can pass. A result below challenges the ideal target with the stipulated calibration. The two options do not exhaust the possible inputs. All other comparisons are diagnostic.

The separate question of 99% target weight needs a true probability of at least .3984 as a sufficient certificate. With empirical fraction $f$, absolute bias $b$ and one-sided error .01 use
$$
B_{\rm low}= f-b-\sqrt{\log(100)/(2n)} .
$$
The primary bias allowance already exceeds .0016. With zero bias, 899,448 launches give a margin .0016. With bias .0004, 1,599,018 give total margin .0016. These are precision calculations at $f=.4$, not a power guarantee. If this becomes a second confirmatory decision in the same experiment, preallocate risk and recompute both budgets.

## Controls

* Check temporal mode matching, the two axis gains and phase angle independently. Monitor the displacement distribution with an out-of-loop sensor and record actual settings, including clipped tails. Truncating a Gaussian outside four standard deviations and resampling changes any bounded mean by at most .000064. A variance check alone fails. For discrete implementation, two displacement laws coupled within mean absolute shift error $e$ differ in score by at most $e$, since the operator norm of the difference of the coherent projectors is $\sqrt{1-e^{-|x-y|^2}}\le |x-y|$.
* Calibrate transmission, detection efficiency, dark marks, mode leakage, gate losses and recovery. The target in the defined plane may already include loss. For transmission $\eta$ before the ideal displacement the source covariance becomes $V_x=1+\eta(g^2-1)$ and $V_y=1+\eta(g^{-2}-1)$ in vacuum units. The mean quiet probability is $2/\sqrt{(1+V_x+4v)(1+V_y)}$. One percent loss gives .399105 and two percent .398219. Additional independent dark probability $d$ multiplies by $1-d$. A detector loss following displacement also rescales the reference. Propagate all effects together and withdraw the nominal decision if the budget fails.
* Randomizing the phase reduces the predicted rate to .291572 even at the same occupation distribution. This tests information which [36R's tap](missing.md) discards. Swapping axes gives .221880. With the held-out smaller gain from [36J](minimum.md) and its own reference variance the target is .766627 and the classical ceiling .746566. The primary rule cannot be reused there.
* For the two-copy variant a fluctuating offset chosen jointly can imitate a perfect source. In inverse-stretch units let both inputs be displaced to $+a$ or $-a$. Shared signs always give .4 on the relative port. Independent signs give $.2(1+e^{-.8a^2})$. Check independence of all classical and quantum preparations and compare direct single-arm scans as well. No independent claim about a channel follows from a vacuum-input experiment.

## Numerical checks

Run [ruler.py](ruler.py) and [ruler_plot.py](ruler_plot.py) as in [Replay](README.md#replay). See [scores](ruler-data.csv), [gain scan](ruler-curve.csv), [transmission](ruler-loss.csv) and [common offset](ruler-shared.csv). Absolute target $10^{-8}$. The formal Gaussian-thermal calculation and geometric operator give the same predictions.

* [Mesh and cutoff](ruler-mesh.csv) vary the number of standard-normal Hermite nodes for the real-wave kernel and the maximum excitation used for the separate optical matrix calculation. The latter integrates each coefficient $e^{-x^2}x^{j+k}/\sqrt{j!k!}$ by real Gaussian moments and diagonalizes the matrix. The stretched pulse coefficients are propagated independently. At 12 nodes the top kernel eigenvalue is .404088. At 384 the first three eigenvalues in both calculations match .4, .24, .144 to $10^{-9}$, with a separate test on the smaller gain. Tracing the finite optical effect exposes the discarded tail. The exact bound uses neither truncation.
* [Two-copy checks](ruler-pairs.csv) use four fixed cases and twelve complex mixtures of up to ten levels in the mathematical inverse coordinates. NumPy default_rng seed 360519. Sum all binomial splitter paths and separately integrate the squared quiet function by polynomial-exact Hermite cubature. Relative vacuum probabilities agree within $10^{-10}$. Six local searches estimate the best displacement for illustration only. Their best values supply lower bounds on the actual maxima. The universal estimate is analytic.
* The laboratory control counts one binary output, one random real coordinate, one prescribed gain with reciprocal partner, an angle, an amplitude unit and an independently characterized detection plane. The optional variant uses two copies. Gaussian optimization reduces a test to a single rate. It leaves the one-mode representation and the supply of light to be justified by the preceding experiments.
