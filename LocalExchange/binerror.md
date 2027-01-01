# 71Y · How bad can an apparently accurate meter be?

[Index](README.md) · [Prior work and test design](binerror-protocol.md) · [Program](binerror.py) · [Data](binerror-data.csv) · [Trials](binerror-trials.csv) · [Many levels](binerror-many.csv) · [Costs](binerror-cost.csv) · [Replay](README.md#replay)

Imagine a meter that gives the wrong answer on one in a hundred reference pulses. Does that mean it is within one percent for **every** pulse? A classical flip can behave that way. A small rotation of the measuring basis can give the same reference statistics and be wrong by ten percentage points on a suitable superposition.

There is still a guarantee. Add the failure probabilities over a full orthonormal set of reference levels and take the square root. Even a user holding an entangled companion cannot distinguish the meter from the ideal one by more than that bound in a single use. We can estimate the sum indirectly with the filtered test. When the source supplies trustworthy labels, simply keeping them is much cheaper in our example.

![Two meters with identical reference error can differ on superpositions. A rarely tested direction destroys a uniform bound.](binerror.png)

## From calibration to all inputs

Restrict the input to a fixed finite space. Let $P_i$ be the ideal energy projections, possibly of rank greater than one. Let $N_i$ be the actual effects after assigning every record to one bin, with $\sum_i N_i=I$. Define

$$
L=\sum_i (I-P_i)N_i(I-P_i),\qquad
K=\operatorname{Tr}L=\sum_i\operatorname{Tr}P_i(I-N_i).
$$

The trace identity uses cyclicity and completeness. In dimension $d$, $K/d$ is the error probability for a uniformly sampled orthonormal energy basis. Define $\Delta$ as half the diamond norm between the two channels reporting a classical bin and discarding the measured system. Equivalently maximize the trace distance of the resulting label and companion over inputs and companions. Then

$$
\Delta^2\le\|L\|_\infty\le K.
$$

**Proof.** For any fixed input with companion, the optimal binary decision after reading label $i$ is a projection $T_i$ on the companion, namely the positive subspace of the corresponding output difference. Thus it suffices to bound the operator difference of

$$
P=\sum_i P_i\otimes T_i,\qquad E=\sum_i N_i\otimes T_i.
$$

The first is a projection by orthogonality, and $0\le E\le I$. Put $Q=I-P$. Expanding the square gives

$$
(P-E)^2=P(I-E)P+QEQ-(E-E^2).
$$

Each term of $QEQ$ can have $N_i$ replaced by $(I-P_i)N_i(I-P_i)$ because $Q(P_i\otimes T_i)=0$. Similarly, in $P(I-E)P$ use $P(P_i\otimes(I-T_i))=0$. Dropping the companion factors by bounding each by identity gives upper bounds $Q(L\otimes I)Q$ and $P(L\otimes I)P$. The blocks are orthogonal and $E-E^2$ is positive. Hence $(P-E)^2\le\|L\|_\infty I$, proving the claim. This argument concerns only the label statistics and the remote reference. It cannot certify what remains in the meter.

For a binary measurement the exact distance is $\|P_1-N_1\|_\infty$, as the two differences have opposite sign and the companion factor is $T_1-T_2$ of norm at most one. An extremal eigenvector suffices. A real rotation with sine $r$ gives distance $|r|$ by diagonalizing the two-by-two difference. Independent classical flips of probability $r^2$ give distance $r^2$. Both have $K=2r^2$. No bound linear in $K$ with a fixed coefficient can work near zero.

## One mixture without labels

For [71X](quietoperator.md), write $a_i=e^{-s E_i}$ at each distinct nominal energy $E_i$. Assign $b=e^{-s y}$ to the nearest $a_i$, breaking ties by the lower transformed value. For at least two distinct energies let $g_i=\tfrac12\min_{j\ne i}|a_i-a_j|$. Assume the stationary probe has least eigenvalue $w_i>0$ within each energy block. Every wrong bin costs at least $g_i^2$ in the squared difference. Positivity then gives, in the ideal filter model,

$$
4\mu=4\mathbb E Z\ \ge\ \sum_i w_i g_i^2\operatorname{Tr}P_i(I-N_i)\ \ge\ hK,\quad
h=\min_i w_i g_i^2,\qquad
\Delta\le\min(1,\sqrt{4\mu/h}).
$$

For finite data use an **upper confidence limit** on $\mu$ and conservative lower bounds on $h$. A negative upper limit challenges the assumptions. The guarantee concerns rounded answers. An arbitrarily small displacement of every exact real reading can still give disjoint continuous and atomic distributions.

If free to prepare the mixture, the largest possible $h$ is $1/\sum_i \operatorname{rank}(P_i)g_i^{-2}$. To attain it, put mass $h/g_i^2$ on each basis direction in block $i$. Any larger minimum would require trace greater than one. This optimizes the conversion factor only, ignoring input cost and variance. Extremely small gaps make the procedure poor. The five-dimensional check includes a direction with preparation probability $10^{-6}$ on which the answer is always wrong. The transformed square is only $10^{-8}$. There is no dimension-independent conclusion without coverage information.

## A decision that favors the simpler experiment

Use equal populations in two levels, $a=(1,.25)$. Require $\Delta<.20$ and allow absolute calibration bias .0001 in each method's observable. A bad meter has $K\ge .04$.

| Procedure | Necessary ideal mean for a bad meter | Certify only if | False certification bound |
|---|---|---|---|
| Three settings, no label | $\mu\ge .000703125$ | Mean below .00035 in 64 million attempts | .000275 |
| Uniform known levels | Error at least .02 | Zero mistakes in 400 attempts | .000323 |

The first bound is $\exp[-2n(.000703125-.0001-.00035)^2]$ for a score of unit range. The second is $(1-.02+.0001)^{400}$. Their sum is below .001 even if both are tried. The price of zero tolerance is a possible 3.93% chance of failing to certify a perfect device with positive mislabeling bias at its limit, compared with at most .034% in the first method. These are sufficient designs and the power differs. Failing to certify does not establish a bad device.

Both methods need independent launches, a stable meter, calibrated energy bins, full accounting of blank and lost signals, and a trustworthy ensemble **at the tested input**. The first adds a verified filter and quiet-branch calibration. The second needs trustworthy individual preparation labels that are hidden from the meter. Check the preparation on separate samples and bound source, switch and timing errors, for example by a joint total variation budget of .0001 after converting input errors by trace distance. No actual instrument has demonstrated that budget here.

## Independent checks and decision

The program compares exact binary eigenvalues, direct conditional probabilities, summed wrong assignments and the moment bound. For four five-dimensional meters under three preparation designs it tests 80 random sets of reference projections and 80 random entangled inputs per case against the analytic inequality. The sampled maxima are lower bounds. The nearly misbinned edge case also checks the gap factor. Matrix checks pass at $10^{-10}$ and count simulations with seed 71025 pass the registered diagnostics. The two full-size ideal simulations certify while both rotations with $r=.20$ fail certification as expected. The code also records shorter samples. See [multilevel results](binerror-many.csv) and [exact risks](binerror-cost.csv).

Prefer direct labels where they exist. Unknown launches still motivate the unlabelled test. All the bounds take a sharp energy target and quantum probability calculus as inputs. They cannot explain the origin of the target action.
