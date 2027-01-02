# 69B · Guessing all the middle routes

[Index](README.md) · [Prior work and test design](routeguess-protocol.md) · [Program](routeguess.py) · [Data](routeguess-data.csv) · [Checks](routeguess-checks.csv) · [Random](routeguess-random.csv) · [Grid](routeguess-grid.csv) · [Trials](routeguess-trials.csv) · [Replay](README.md#replay)

Imagine an eight-pulse experiment. On some runs an outside observer guesses the four middle routes. On other runs the experimenter checks one randomly selected triple of pulses for interference. If the wrong sign occurs at most 15 times per ten thousand on average, **the best possible chance of guessing all four routes is 9.236%**. A blind uniform guess gets 6.25%. The [previous bound](outlet.md) allowed 15.74%. An explicit meter reaches the tighter limit while all sixteen words are equally common.

On long trains, a recording device can do much better by copying **everything occasionally** than by trying to learn each route separately. At one percent wrong signs, even as the train gets arbitrarily long, the best complete guess succeeds two percent of the time in the limit.

![Whole-word success and the change from independent weak markers to rare complete records](routeguess.png)

## Physical comparison

Each pulse supplies a two-dimensional route space. Z distinguishes the paths and X interferes them at a calibrated balanced combiner. Choose the measurement independently of the preparation. The outsider receives only E, any system already outside all $m+4$ pulses, with no subsequent message. It may keep quantum memory until guessing. Use the same state in both settings, including any source fluctuations. A guess is scored against all m interior Z readings together. Two pulses at each end are kept from the outsider. A sign measurement instead gives the product $G_i=X_i Z_{i+1} X_{i+2}$ for a uniformly random starting position $1\le i\le Q=m+2$. Put
$$
 C=\frac{1}{2Q}\sum_i(I-G_i),\qquad e=\langle C\rangle\le\epsilon.
$$
All scores are dimensionless. No sequential emitter hypothesis, uniform prior or purity assumption enters the upper bound. The exact comparison is within ordinary quantum mechanics. A classical source told the setting before preparation can supply an ideal train on sign trials and a known word on guess trials, achieving zero errors and perfect guessing. The timing and trust assumptions matter.

## A translation of each sign

Index interior routes by binary words x. Write $f_i$ for the mask which flips the members of $\{i,i+2\}$ inside the interior. Put $T_f|x\rangle=|x\oplus f\rangle$ and
$$
 L=\frac{I-Q^{-1}\sum_i T_{f_i}}{2}.
$$
For any measurement on E, condition on a guess y, and purify the remaining conditional state. Group the amplitudes by interior word x and let $v_x$ be the norm in each group. This is a unit vector. Each sign maps group x unitarily to group $x\oplus f_i$, even when it acts on a buffer. Cauchy's inequality bounds its expectation above by $\sum_x v_x v_{x\oplus f_i}$. Thus $e_y\ge v^\top L v$. With $s>0$,
$$
 \Pr[\text{right}\mid y]=v_y^2
 \le (s+e_y) A(s),\qquad A(s)=\langle 0|(sI+L)^{-1}|0\rangle .
$$
This is Cauchy applied with the positive matrix $sI+L$. Translation makes the inverse diagonal constant. The outside measurement leaves the unconditional visible state unchanged, so averaging gives $P\le(s+\epsilon)A(s)$ for every s.

Characters $(-1)^{k\cdot x}$ diagonalize the translations. The eigenvalue u is the fraction of masks having odd overlap with k. Pad k with two zeros at each end. Count changes at distance two, separately along odd and even sites. Each chain has zero endpoints, hence an even number of changes. Choosing those edges determines its string. For $r_1=\lceil m/2\rceil,r_2=\lfloor m/2\rfloor$, the spectral weights at zero are
$$
 u=\frac{a+b}{Q},\qquad
 w_{ab}=2^{-m}{r_1+1\choose a}{r_2+1\choose b},\qquad a,b\text{ even}.
$$
Write $A=\mathbb E_w[(s+u)^{-1}]$, $B=\mathbb E_w[(s+u)^{-2}]$. For $0<\epsilon<\bar u=\mathbb E_w u$, minimize the bound at
$$
 \epsilon=A/B-s=\frac{\mathbb E_w[u/(s+u)^2]}{B},
 \qquad P_* = A^2/B .
$$
The right side for the error increases strictly from zero to $\bar u$ because increasing s gives greater relative weight to every larger u. The derivative of the bound is $A-(s+\epsilon)B$. At zero error $P_*=2^{-m}$, and at or above $\bar u$ it is one, by the limits below. For $m\ge2$, $\bar u=1/2$. For $m=1$ a mask is empty so $\bar u=1/3$. At $m=4$ the weights are $(1,6,9)/16$ at $(0,1/3,2/3)$. The stated error gives $s=.00702707$.

## Can a physical meter attain the bound?

Take the normalized projector onto the joint positive space of all the signs. They commute. Every nonempty product flips at least its leftmost site, so its route diagonal vanishes. Thus the projector has rank four and the normalized state has uniform full route diagonal. Set $v=(sI+L)^{-1}|0\rangle/\sqrt B$. It is nonnegative by the geometric series in the average translation, with unit norm, $v_0^2=A^2/B$ and $v^\top L v=\epsilon$. At the endpoints take the uniform vector and the localized vector respectively.

Write a fresh meter coherently, leaving the interior word alone,
$$
 |x\rangle\longmapsto |x\rangle\sum_y v_{x\oplus y}|y\rangle .
$$
Reading y succeeds with probability $v_0^2$. For any pair of words connected by sign i the meter overlap is $\sum_z v_z v_{z\oplus f_i}$, independent of x. Tracing the meter thus multiplies the initial unit sign by exactly this number. This proves attainability without a sign or phase conflict. It permits an arbitrary joint interaction over the block.

## Long trains and checks

With fixed s the spectral variable tends in probability to $1/2$. Before conditioning both edge counts to be even, the total fraction has variance $1/(4Q)$ and conditioning has probability $1/4$. Hence $A\to1/(s+1/2)$. Take a limit superior first and only then send s to zero. For $m\ge2$ and $\epsilon\le1/2$, a matching lower example writes a full copy on fraction $2\epsilon$ of trials and leaves the rest alone, giving $2\epsilon+(1-2\epsilon)2^{-m}$. Therefore the limit is $\min(2\epsilon,1)$. In contrast, independent binary pure tags of overlap r give $e=[4(1-r)+(m-2)(1-r^2)]/(2Q)$ from the four single and remaining double flips. Separate optimal binary reads succeed jointly with probability $[(1+\sqrt{1-r^2})/2]^m$.

The [checks](routeguess-checks.csv) diagonalize the full visible operator $\Pi_{x=0}-A C$ and independently apply the writing operation. Its largest eigenvalue agrees with $sA$ for 15 cases to $10^{-9}$. A separate logarithmic grid leaves $1.15\times10^{-7}$ excess at 1,920 intervals. The initial direct inverse-square calculation overflowed at a small root bracket for 400 bits. Scaling by s before squaring fixes this. Random mixed states test necessity only. Independent simulated batches use seed 69002 and five standard errors. The plot compares analytic probabilities, without sampling error.

Reuse the single [69A test](outlet.md#experimental-and-numerical-checks) unchanged. With 18,000 independent identical blocks, at most eight negative or missing products, and absolute score bias bounded by .0001, false certification of the underlying $\epsilon=.0015$ ceiling is below .000066. High power applies near ideal signs. A source exactly on the boundary rarely passes. Simulated guesses use separate blocks. The ceiling concerns the underlying preparation, with no selection on a trial's signs. These observations would constrain available records. They do not specify how one detector makes a lasting mark or why a fixed energy would change hands.
