# 37K · Distinguishing the two sharp observables from 37J

[Picture](split.md) · [Protocol](split-protocol.md) · [Proof](split-proof.md) · [Solver](split.py) · [Plot](split_plot.py)

## Proposed measurement

Use a single matched oscillator mode in the pre-loss calibration. Compare direct launches with independently randomized routing through a balanced splitter against blank. Equalize the phase of both outputs relative to the input reference, the delay to each meter and the recovery times. Use independently checked copies. Swap their positions on control runs. Independently measure mode mismatch, power ratio, loss, external energy scale, phase reference, dark response, saturation and correlated electronics. Report any trial with missing gates or invalid readings as a score interval $[0,1]$. A genuine zero energy gives score 1. Clipping can be bounded using a calibrated threshold. Compare using both endpoints and declare inconclusive if the decision changes. Use all launches, without conditioning on detection.

The primary source has coherent amplitude 1 in the fixed phase frame. The score is $e^{-Y}$ in the units of [37J](forms.md). In one arrangement measure the direct score. In the other multiply the two scores **on the same launch**. The statistic is the first average minus the second.

| Energy rule | Direct | Split | Difference |
|---|---:|---:|---:|
| Usual sharp energy | .531464 | .531464 | 0 |
| Extended sharp form | .745160 | .719221 | .025939 |
| Zero or two per excitation | .648994 | .648994 | 0 |
| Exponential per excitation | .606531 | .606531 | 0 |
| Round odd readings to adjacent evens | .606631 | .624016 | −.017385 |
| Threshold at one | .600424 | .564422 | .036002 |

For the conventional oscillator, $\Pr(N=n)=e^{-|z|^2}|z|^{2n}/n!$ gives the first row by summation, with independent Poisson variables of half the mean after splitting. A classical fixed-intensity meter gives $e^{-1}$ in both arrangements. Classical illumination with ideal independent Poisson counts reproduces the conventional first row. The extended form is a mathematical alternative within the quantum description. Its physical implementation is unknown.

## Sample design

The [sole primary pair](split-test.csv) is the first two rows. For $M$ independent launches in each arrangement, the one-sided tail for a difference of bounded averages at displacement $x$ is at most $e^{-Mx^2}$. At absolute combined bias .001, one-sided error .01 and threshold .01296940039, **32,145 launches per setting** suffice. Above the threshold favor the extended form and below it the standard one in this pair, with equality inconclusive. Controls carry no additional rejection claim. Calibration trials cost extra.

An absolute energy error $r$ in these units changes a valid score by at most $r$. Bound the two split contributions separately. Relative scale error $\epsilon$ contributes at most $|\epsilon|/[e(1-|\epsilon|)]$ per scaled total for $|\epsilon|<1$. Charge changes of the two input states using trace distance including any mode loss and timing mismatch. Bound differences in meter responses, including correlations, independently. If the total budget is unsupported the nominal risks do not apply. Uncorrected 20% independent loss in every copy still passes the splitter test. It changes the score to .60309. Phase averaging could conceal a disagreement of either sign. No data from an apparatus were used.

## Two independent spectral methods

For the alternative, write a positive-energy eigenvector as $x+c w$ using [37J Eq. 2](forms-proof.md#counterexample-on-the-very-same-hilbert-space). Testing against each $e_k$, $k\ge1$, at eigenvalue $t$ gives $(k-t)x_k=tc/k$. For noninteger $t$, the full vector therefore has entries $c/(k-t)$. The $w$ equation gives

$$
1-\sum_{k\ge1}\frac{t}{k(k-t)}
=1+\gamma_{\rm E}+\psi(1-t)=0 .
$$

There is a unique root in $(j,j+1)$ for every $j=0,1,\dots$ by strict decrease and endpoint limits (value 1 at zero). At a positive integer $t$, the equation at $k=t$ forces $c=0$, and the $w$ test kills the remaining component. There are no other positive eigenvalues. The correction $x$ is in the form domain and the component tests extend by continuity. The normalized squared coefficient is $1/\sum_{k\ge1}(k-t)^{-2}=1/\psi_1(1-t)$. Here $\psi$ is the digamma function and $\psi_1$ its derivative. Compact resolvent and the exact vacuum complete the expansion.

* [Direct sum and splitter](split-data.csv). Form the bounded exponential from 36 positive roots plus vacuum. Omitted spectrum contributes operator norm at most $e^{-36s}$. Truncating a coherent state to occupations below $L$ costs at most twice the square root of the omitted Poisson probability in any bounded expectation, using an unnormalized projection. The splitting isometry preserves that norm. Compare product averages with the explicit number-state amplitudes $2^{-n/2}\sqrt{\binom{n}{k}}$ at cutoffs 8, 16, 32 and 64. Deterministic differences at 64 are below $10^{-9}$. Truncation bounds exclude floating-point and root-solving errors.
* [Independent finite form basis](split-grid.csv). Solve the generalized eigenvalue equation using the full extra direction as in [37J](forms-check.md#spectral-calculation-without-using-the-resolvent-answer). Increasing the basis from 8 to 256 gives final disagreement about $7.92\times10^{-8}$ on the primary difference. At $z=i$ and $-1$ the differences are −.019685 and −.015091. The second exponential rate and brighter and weaker settings are in the tables. No exact floating-point enclosure is claimed.
* [Direct operator check](split-operator.csv). Compute $V^\dagger(B\otimes B)V-B$ on successively larger number subspaces through occupation 19. Its norm there is .15106 for the extension, .02318 for a .2-radian rotation between levels one and two and below $10^{-12}$ for the tested compound Poisson meters. Split inputs with at most 19 excitations have at most 19 in each arm, so upper-level matrix elements are unnecessary for this compression.
* [Broken assumptions](split-controls.csv). A classical mark is deterministic one with probability $\cos^2\phi$ and a unit-mean exponential otherwise. Its score changes with phase but the same-phase split passes. For the dependence test, choose a random common gain of zero or two with equal probabilities per launch, applied to all excitations. On unit brightness the shared-gain split gives .71060 while independent gain choices give .67980. Apparent agreement can rely on a common hidden choice.

Run split.py and split_plot.py as in [Replay](README.md#replay). All checks are deterministic. The 241 plot phases are a calculation grid.
