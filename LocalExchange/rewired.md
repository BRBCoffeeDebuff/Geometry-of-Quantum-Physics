# 84P · Rewire the detector between launches

[Index](README.md) · [Prior work and test design](rewired-protocol.md) · [Program](rewired.py) · [Data](rewired-data.csv) · [Matrix checks](rewired-matrix.csv) · [Precision](rewired-trials.csv) · [Replay](README.md#replay)

**Change the physical wiring twice.** A reader could remember that its second socket fired and report the same thing again. Give the second pulse an independently scrambled route to the sockets. A copied socket number now tells us nothing about which optical port the second pulse used.

One calibration suffices for a stronger statement. A detector may lose pulses, add unrelated marks, remember the first reading or react jointly to both windows. If its behavior depends only on what reached the physical inputs, independent scrambling reduces all those effects on one centered comparison to a single coefficient. The coefficient can vanish. That is exactly what happens with a pure copier.

![A calibrated coefficient for nine joint reader models. Reusing a wiring instead of drawing a second independent one breaks the identity in several examples.](rewired.png)

## Experiment and scope

Use $m$ logical output paths including the center, in this note four. After the optical network, route each window's paths to the detectors with independent uniform physical permutations $\pi,\sigma$. Register both separately and undo the assignments on the records. The reader must have no other information about the permutations, logical path, program, or comparison arm. This includes path-dependent timing, polarization and side signals. Swapping names in software alone cannot do this.

First suppose a single photon reaches this stage in each launch. If the apparatus might respond coherently to a superposition, apply independent random signs to the optical modes before routing, fresh in each window. Averaging signs kills every cross term $|i\rangle\langle j|$ for $i\ne j$. Equivalently assume a reader already diagonal in path. The sign argument needs no two-photon dephasing claim. Condition on the resulting pair of logical paths $i,j$. Whatever happens next has a joint distribution $R(Y,Z\mid a,b)$ of the physical bit vectors given the two physical input labels $a=\pi i,b=\sigma j$. It may contain arbitrary correlations between the reader outputs. Require this same law on reference and test trials. The two-window electronics need no independence. Independent trial blocks are required for the error calculation below.

For the physical record $Y$ write $u(Y)=Y-(\sum Y_\ell)\mathbf1/m$. Compute the score
$$
 S=\langle\pi^{-1}u(Y),\sigma^{-1}u(Z)\rangle.
$$
All masks count, including empty and multiple. For $m=4$, $\|u\|^2=h-h^2/4\le1$ for $h$ marked paths, so $|S|\le1$. This is a different statistic from raw pattern agreement in [84O](repeatgate.md).

## Why just one coefficient?

Given $i,a$, the remaining logical paths are routed uniformly over the remaining sockets. For fixed $Y$ the conditional mean after undoing the routing is
$$
 E[\pi^{-1}u(Y)\mid i,a,Y]=
 \frac{m}{m-1}u(Y)_a(e_i-\mathbf1/m).
$$
Indeed entry $i$ is known and all other entries must share its negative equally. Even conditioning on **both** records and physical destinations, the two residual permutations remain independent and uniform by the blindness assumption. Apply this identity on both sides and average the independent uniform destinations. Thus
$$
 E[S\mid i,j]=\Gamma(\mathbf1_{i=j}-1/m),\qquad
 \Gamma=\frac{1}{(m-1)^2}\sum_{a,b}E_R[u(Y)_a u(Z)_b\mid a,b].
$$
Since $|u(Y)_a|\le(m-1)/m$, $|\Gamma|\le1$. A repeated reference path, for instance two launches each deliberately entering path 1 before the scramblers, measures $(1-1/m)\Gamma$. The reference has to match the modes and timing seen in the experiment. An arbitrary reader cannot be calibrated by a reference it can distinguish from a signal. The symmetry principle is related to [randomized readout mitigation](rewired-protocol.md).

For the two [84O programs](repeatgate-settings.csv), let $D$ be the repeated minus fresh probability of equal **logical** paths, including the center, under the calibrated one-photon network. Here $D=.516538$. On the single-photon pair sector the predicted score difference is exactly $\Gamma D$. This is an identity for the finite list. It uses no slow-sweep approximation. The detector behavior is compressed into one constant, while predicting $D$ still requires the optical transfer and the specified program distribution.

## Detectors that try to fool it

All $24^2$ wirings and 16 ordered logical pairs are averaged explicitly in the [program](rewired.py). [Each entry](rewired-matrix.csv) agrees with the coefficient formula within $10^{-10}$ for nine reader laws. These include a random joint response with seed 8416, a joint device coupling the first mask to the second, and a deliberately reversed second report.

| Reader | Calibrated $\Gamma$ | One-photon pair score change |
|---|---:|---:|
| Perfect | 1 | .51654 |
| Efficiencies and dark events of 84O | .57360 | .29629 |
| First hits disable those sockets | .42980 | .22201 |
| First hits remain marked on second window | .42980 | .22201 |
| Copy first report, ignore second pulse | 0 | 0 |
| Report complement on second perfect window | −1 | −.51654 |

Dividing by a near-zero calibration is unstable. Use an unnormalized difference. With **one common** wiring per pair a copier gives apparent calibration .75780 yet zero difference, violating the prediction by .39143. A reader informed of the wiring can replay the first **logical** label on the second report, giving $S=.75$ always. It imitates perfect reference calibration but gives zero difference. Independent hidden routing, matched timing and no access to the assignments are substantive physical requirements.

## Quantifying source impurity and sampling error

Take the illustrative independent source of 84O with probabilities .06, .93 and .01 for zero, one and two photons. If one input is vacuum and leaves no information about its permutation, averaging over that permutation gives zero score even with arbitrary reader memory. Nonempty pairs outside the one-photon pair sector have probability $.94^2-.93^2=.0187$. Their worst-case contribution to the contrast is .0374 since the score lies in $[-1,1]$. Thus the one-photon prediction is $.93^2 D\Gamma$ with this extra two-sided allowance. The bound allows arbitrary action on the multiphoton sector, including different coincidences.

Preselect 4,096 independent pairs for each of the repeated, fresh and reference samples. Let $\widehat\Gamma=4\bar S_{\rm ref}/3$ for a separately verified one-photon reference. At overall 95% coverage, Hoeffding and a union bound give allowances
$$
 h_D=2\sqrt{\log(80)/4096}=.06542,\qquad
 h_\Gamma=(4/3)\sqrt{2\log(80)/4096}=.06168.
$$
With .02 further **externally bounded** error in the contrast for calibration, source, switching and transfer imperfections, reject the common model if
$$
 |(\bar S_{\rm repeated}-\bar S_{\rm fresh})-.93^2 D\widehat\Gamma|
 > h_D+.93^2 D h_\Gamma+.0374+.02 .
$$
The [combined allowance](rewired-trials.csv) is .15037. The nominal prediction with the inefficient reader is .25626. Neither the assumed calibration precision nor the source has been demonstrated. If an independent bound gives reference pair contamination $e$, add $.93^2 |D|(8/3)e$ using the full score range. Without such a bound a reference of unknown quality cannot supply the stated sensitivity. Separate arms randomly in time, measure delay dependence and monitor assignment leakage. If the reader changes across blocks the experiment needs a revised uncertainty analysis. The other simulated readers are checks of the identity, outside this single prespecified rejection decision.

**Decision.** A fixed reader with memory can be handled for this score, with no inference about a fundamental memory in light. The approach trades detector assumptions for independent optical permutations, dephasing when needed and a matched reference. It is still a conventional optical prediction. The [replay](README.md#replay) uses the stored finite setting table. Next ask whether a calibrated single-photon reference is necessary.
