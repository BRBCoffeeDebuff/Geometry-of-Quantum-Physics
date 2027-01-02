# 78K · Hiding a small setting error from a sensitive receiver

[Index](README.md) · [Prior work and test design](privaterows-protocol.md) · [Program](privaterows.py) · [Data](privaterows-data.csv) · [Cap checks](privaterows-caps.csv) · [Vertices](privaterows-vertices.csv) · [Optics](privaterows-checks.csv) · [Samples](privaterows-samples.csv) · [Controls](privaterows-controls.csv) · [Power range](privaterows-scales.csv) · [Trials](privaterows-trials.csv) · [Replay](README.md#replay)

**Add a little of the same light back by a privately chosen route.** A tiny wiring error can give away which experiment we are doing. An extraordinarily sensitive receiver could read it. The proposed repair makes each of the two possible inputs vary over a small region. In the overlap even a perfect reader cannot say which setting supplied the wave.

![Overlapping sets of possible local amplitude rows and the tradeoff between hiding the difference and losing photon throughput.](privaterows.png)

This yields a conditional separation for the [seven optical settings](samerow.md). With the error model below, even a purpose-built local wave receiver gets at most **88.51%** valid single reports. A 95% efficient photon reference through exactly the same optics gets at least **92.17%** before other faults. A success means just one report on a supported output, with no guard mark. All blank and simultaneous records stay in the count.

There is an expensive premise. The private optical variation must be calibrated as a **distribution**, including its independence and its effect on all modes. Simply storing thousands of possible settings in a digital controller can fail completely. No apparatus calibration or data are claimed.

## The instrument and its adversary

Keep [78G's four optical input paths and receiver addresses](samerow-data.csv). Select the basis uniformly after commitment. A row is a list of four complex amplitude coefficients producing the wave at one output by linear combination. A repeated name like 78 occurs at the same device in settings 7 and 8, with the same intended unit row $u$. Let $v$ denote the actual unit row of the main mixer for the chosen setting. Require $\|v-u\|_2\le h=.00025$, including phase, with a unitary main mixer.

The actual row reaching the receiver is
$$
 T=a v+b R,\qquad b=.0075,\quad a=1-2b,
$$
where $R$ is uniform in the unit ball of $\mathbb C^4$ (eight real coordinates). Draw *independent* $R$ for the four physical receivers. These draws are private to the optical apparatus, fresh after commitment, and the main mixer is fixed conditional on the prior state and setting. All internal field modes must undergo the **same** row transformation, including any auxiliary signals visible at the receiver.

Condition on the complete pre-existing state. This may include the incoming classical fields of any strength, histories, arbitrary common causes, response tables and local random tapes. Each receiver reports by any measurable rule of its local combined waveform and that state. It may measure phase, resolve individual time bins and act discontinuously. It cannot access the current random control values, the other outputs or an independent copy of the setting. The responses may be different at every receiver. Given these conditions the four remaining flag draws in a setting are independent. We do not infer this property from measured singles rates.

## A passive optical realization

1. Divide each of the four incoming paths into a main branch with **power fraction** $a$ and four auxiliary branches each of fraction $b/2$. Their sum is one. The four main components pass through the chosen main unitary.
2. For receiver $j$, take the $j$th auxiliary branch from each input. Add one empty mode and mix these five paths. Use a uniform random complex unit row of length five and keep its first four coefficients as $R_j$. Such a row is a normalized complex Gaussian vector. The squared length of its first four entries has distribution $\mathrm{Beta}(4,1)$ and their direction is uniform, giving a uniform eight-real-dimensional ball. Route all unused outputs away from the receivers.
3. Combine the main output with that auxiliary output by a two-path splitter with amplitude weights $\sqrt a,\sqrt{2b}$. The transmitted amplitude weights from the original inputs are $a$ and $b$. Terminate the other output separately. This splits amplitudes using empty modes. It makes no copies of a photon.

The splitter construction is lossless with the discarded outputs included. Equivalently the matrix of four rows $R_j$ has operator norm at most two by its Frobenius norm, so $aU+bR$ is a contraction. The apparatus is active in the choice of mixing, passive in energy. It avoids [78I's fixed-bank limitation](fixedbank.md).

## What can an arbitrarily precise receiver learn?

Let the two actual main rows for one repeated name be $v_1,v_2$. On the real unit sphere a chord $h$ subtends angle $2\arcsin(h/2)$. Thus for our small errors
$$
 \|a v_1-a v_2\|_2\le 2ah\sqrt{1-h^2/4}=\Delta .
$$
The random rows are uniform in equal balls of radius $b$. The total variation distance between their laws is the fraction of one ball outside the other. The common lens is twice the cap cut by the bisecting plane. Integrating perpendicular slices of the unit ball gives
$$
 d=\frac{2\int_0^z(1-t^2)^{7/2}\,dt}{B(1/2,9/2)}
   =I_{z^2}(1/2,9/2),\qquad
 z=\min(1,\Delta/(2b)).
$$
Here $B$ and $I$ are the beta function and regularized incomplete beta function. The distance is at most $d=.0763468121$ using unrounded parameters. When $b=0$ any nonzero shift can give distance one.

At fixed incident wave and hidden state, “this receiver fires” defines a measurable subset of row space. Hence the two conditional probabilities for a repeated name differ by at most $d$. This is an input-level bound and survives arbitrary amplification or nonlinear conversion at the receiver. The same response rule on the two appearances and privacy of the perturbation are essential. See [the prior comparison](privaterows-protocol.md) for approximate noncontextuality and randomized smoothing.

## A sharp bound from paired probabilities

For the seven settings with ten repeated names, suppose only that the two conditional probabilities for each pair differ by at most $d\in[0,1]$ and that scored flags are conditionally independent within each setting. Then
$$
 \boxed{\Pr(\text{success})\le\frac{6+F(d)}7,\quad
 F(d)=\max\{d,\,2d(1-d),\,3d(1-d)^2\}.}
$$

**Proof.** For an upper bound silence the guards. For a setting with probabilities $p_j$, the sole probability is $\sum_j p_j\prod_{k\ne j}(1-p_k)$. No setting contains both copies of a name. Holding all other names fixed, the objective is affine in the two probabilities $(p,q)$ for one name together. Therefore we may optimize one pair at a time at the vertices of the square intersected with $|p-q|\le d$. These vertices are
$$
 (0,0),\ (0,d),\ (d,0),\ (1,1),\ (1,1-d),\ (1-d,1).
$$
The same list covers degeneracies at zero and one. Each pair starts as a common bit. At most one appearance can have that bit flipped with probability $d$. These flips are independent within any one setting.

By parity at least one setting has the wrong number of initial ones. It contains at most three supported names. Pad with a constant zero if necessary and set $q=1-d$.

| Initial ones | Largest candidate probabilities for exactly one after flips |
|---|---|
| 0 | $d,2dq,3dq^2$ |
| 2 | $d,2dq,dq,2dq^2+d^3$ |
| 3 | $d^2,3d^2q$ |

Zero probability cases are omitted. For the two-one row, $2dq^2+d^3\le3dq^2$ for $d\le1/2$ and it is at most $d$ above a half. Also $3d^2q\le d$. Thus no bad setting improves beyond $F(d)$. The other six settings each score at most one. Average over any prior state to conclude.

**Sharpness.** Start with 17, 25 and 34 on, leaving only setting 8 blank. In that setting turn on one, two or all three supported names independently with probability $d$ each, choosing the best of the three options. Their other appearances remain off. This realizes the bound. The crude rule of adding ten disagreement probabilities to the count would give a ceiling of .96621 here, too weak to separate the two predictions.

For the stated optical parameters the adversary can actually attain the stronger bound. Use main phase $+\phi$ on all rows in 8 and $-\phi$ in the other settings, $\phi=2\arcsin(h/2)$. The three affected pairs attain the maximum separation. Send four distinct orthogonal normalized waveforms, one per path, such as four separate time bins. A phase-referenced local receiver can read the entire row from the waveform. The small balls of distinct *names* are disjoint after allowing both phase errors, as checked from the listed rows. Always report 17, 25 and 34. For each supported name in 8, report only in the part of its positive-phase ball outside its negative-phase ball. This has probability $d$ only in 8 and zero elsewhere. Guards stay silent. This adversarial pulse differs from the reference photon preparation. The ceiling covers even such unrestricted classical alternatives. Sharpness does not claim one counter passes all independent source qualifications.

## Photon prediction and proposed decision

The single photon occupies the state $\psi=(0,1,-1,0)/\sqrt2$. For a realized optical matrix, the probability of a mark at row $j$ is $.95|T_j\psi|^2$. The sum of **all** four probabilities subtracted from one gives the blank probability. The sum over the supported rows gives success, and the other rows give guard-only failures. There are no simultaneous marks in the ideal photon reference. Auxiliary vacuum ports introduce losses but no extra photons.

By symmetry $\mathbb E R=0$ and $\mathbb E|R\psi|^2=1/5$. In a setting with $k$ supported rows,
$$
 P_{\rm photon}=.95\left(a^2\sum_{j\ \mathrm{supported}}|v_j\psi|^2 + k b^2/5\right)
 \ \ge\ .95\left(a^2(1-2h^2)+2b^2/5\right).
$$
There are at most two guards, each orthogonal to $\psi$ in the target, and the actual main matrix is unitary. This proves the stated uniform lower bound. The exact average for the phase example is .92174429. The wave ceiling is .88505749.

Record every gate, its setting, controller states in an isolated logger, all four raw flags, and reset or recovery errors. With .005 further adverse probability per launch conditional on history, compare a wave ceiling .89005749 to a photon floor .91673501. Using the unrounded calculations, **reject the specified local field model at 7,379 or more valid single marks in 8,192 launches**. The binomial upper tail under the ceiling is .000908, with reference miss probability below $1.55\times10^{-7}$. The same bounds hold for adaptive histories meeting the conditional limits, by uniform coupling. Include .001 separate joint calibration risk. This is one prospective decision and brings the nominal allocation from 77S through 78K to .028. The other perturbation sizes are diagnostic only.

Independently calibrate complex rows with phase-referenced probes over all admitted delays, frequencies and polarizations. Qualify source statistics, detector efficiency, dark and double gates, recovery, simultaneous registration and setting independence. Bound distribution errors, correlations, switching side signals and any light escaping back into the main arms. One sufficient condition would be a conditional **joint** total variation error for the real tested apparatus within the remaining fault allowance for each setting, including everything else the receiver can observe. Neither a mean calibration nor a finite histogram establishes this against arbitrary responses. Our example is a mathematical design with a demanding open qualification problem.

## Attempts to break the protection

* **Digital grid.** Put the row perturbation on finitely many points. A generic nonzero shift between the two centers makes the actual point sets disjoint. The field of four distinct time bins again reveals the row. Mark 17, 25 and 34 as before, and let 78 respond only at its setting-8 points. Now every setting succeeds. Even a very fine grid can have total variation distance one. The saved [finite example](privaterows-scales.csv) works from amplitude $10^{-9}$ to $10^{20}$ with rescaled response bands. This differs from [78E](sixdials.md), which used a specified threshold law with few crossings.
* **Correlated variations.** Take ideal main rows. In each setting choose one supported name with the desired ideal photon weights $p_e$. For a selected name draw the private squared-volume coordinate $Q=\|R\|^8$ uniformly on $[0,p_e]$. For an unselected one draw it on $[p_e,1]$. Use uniform directions. Each individual perturbation is still uniform on its ball. A local receiver can identify its name, extract $Q$ from the waveform and report when $Q<p_e$. Exactly one reports. This demonstrates why the conditional product law is important. Guards remain silent.
* **Side information.** Revealing the added row permits its subtraction. A frequency channel that misses the perturbation gives an unmasked observation directly. Removing variation with a nonzero optical error has the same problem. The controlled examples recover perfect imitation. An extra uncalibrated direction can matter more than its energy would suggest.

## Reproduction and assessment

Run **python3 LocalExchange/privaterows.py** in the [replay environment](README.md#replay), seed 78011. We compared the beta formula with direct numerical slicing and independent polar sampling. A separate finite maximization eliminates one variable at a time from the $6^{10}$ paired choices. It agrees with the local defective-context enumeration and the formula on ten bias levels including endpoints. Splitter-stage amplitudes, energy balance, contraction and all physical addresses are checked directly. The smallest distance between distinct *intended* names and guards is .76537. At 262,144 simulated launches the sensitive field strategy gave .88474 versus .88506 predicted, and the photon gave .92100 versus .92174 predicted. All sampling checks met the protocol. The plotted wave ceiling is attained for the registered parameters. The proof of the bias bound applies even where the particular optical construction is not shown to attain it.

**Decision.** This removes the premise that the receiver varies smoothly in its input. It adds calibrated continuous randomness and strict physical isolation, replacing the even stronger requirement of exact repetition. The passive readout of a single photon is still easier to predict by ordinary projection. Neither calculation supplies a universal action scale or a microscopic click. The outstanding obstacle is how to verify the protection using finite controls or finite measurements.
