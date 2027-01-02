# 77I · Can one meter detect a genuine split?

[Index](README.md) · [Prior work and test design](singlemeter-protocol.md) · [Program](singlemeter.py) · [Data](singlemeter-data.csv) · [Optimization](singlemeter-checks.csv) · [Steps](singlemeter-steps.csv) · [Trials](singlemeter-trials.csv) · [Archive check](checks/singlemeter_archive.py) · [Comparison](checks/singlemeter-archive.csv) · [Replay](README.md#replay)

**One analog meter can tell whether both ports received action on some launches.** After the deposits are stored, choose one of three connections with equal probability. Read the first port, the second port, or the sum. No need to know the hidden winner. No need to measure both deposits separately on the same run.

The two lines at left are the scoring instructions. For one port the score rises from zero to one at 20% of the input action, then falls gently to zero at 100%. For the sum, reverse the score. If at most one port ever receives anything, the average is **exactly one third**. This remains true even when the center keeps most or all of the action.

![Blue and orange show the two score rules. In the simulated 70/30 case the green joint response reaches one whenever both deposits reach one fifth.](singlemeter.png)

For example, if only port one gets 60% and port two gets nothing, the three possible scores are .5, 0, .5. If each gets 30%, they are .875, .875, .5. The average rises from one third to three quarters even with exactly the same 40% left at the center.

For the [original 70/30 sweep](../PhaseRouting/FollowUp/README.md) at duration 32, the predicted average is **.70880** on the fine grid. The earlier interval proof alone guarantees **at least .52930** before instrument errors. The response is optimal in a specific sense. No other random choice among these three meter connections with one bounded score can guarantee a larger worst-case mean difference for the stated class of alternatives.

## What the meter measures

Let $x=\Delta I_1/N$, $y=\Delta I_2/N$ be stored nonnegative fractions with $x+y\le1$. Calibrate $N$ independently. Allow any remaining fraction at the center. Require that selecting a connection neither changes the stored amounts nor selects which records are retained. The sum must add **actions**, not coherent amplitudes. One implementation stores two analog charges proportional to the deposits, then uses a random switch and an isolated summing input. Validate each connection with known pairs of injected charges. A single thresholded photon counter does not supply this reading.

Write $\delta=1/k$ with integer $k\ge3$ and define
$$
 u(t)=\min(kt,1),\qquad f(t)=u(t)-t,\qquad g(t)=f(t)/(1-\delta).
$$
For the design $k=5$, $g(t)=\min(5t,1.25(1-t))$. Report $g(x)$, $g(y)$ or $1-g(x+y)$ according to the connection. All scores are in $[0,1]$. Their conditional average is
$$
 \frac13+\frac{H(x,y)}{3(1-\delta)},\qquad H=u(x)+u(y)-u(x+y).
$$
The linear terms cancel. Directly,
$$
 {\bf1}_{\{\min(x,y)\ge\delta\}}\le H(x,y)
 \le \min\{1,k\min(x,y)\}\le{\bf1}_{\{xy>0\}}.
$$
If $x+y\le\delta$, $H=0$. Otherwise it is the sum of the two capped ramp readings minus one. A positive excess witnesses genuine simultaneous sharing under the measurement premises. It gives a lower bound on the fraction of launches with **any** sharing and an upper bound on the fraction with both deposits at least $\delta$. In particular, for $0<t<\delta$,
$$
 \Pr(\min(x,y)>t)\ge\frac{\mathbb E H-kt}{1-kt}.
$$
A low score can miss tiny simultaneous transfers. The [shortest sweep](checks/singlemeter-archive.csv) illustrates this. A separate contrast from the same three marginal laws, $\mathbb E[4xy]=2\mathbb E[(x+y)^2-x^2-y^2]$, is positive for any nonzero sharing probability. But at the 20% threshold a product as small as .04 still qualifies.

### What the three histograms cannot reveal

Take the following three equally likely pairs in **tenths** of the total. In model A they are $(3,1),(1,2),(2,0)$. In B they are $(2,2),(3,0),(1,1)$. The first-port multiset, second-port multiset and total multiset are each identical between A and B. Yet both deposits reach 20% on zero launches in A and one third in B. This is a small [discrete tomography ambiguity](singlemeter-protocol.md). Even infinitely many measurements using these three connections cannot identify the exact threshold fraction without further assumptions. Without the sum connection even a mixture of $(.5,.5),(0,0)$ and a mixture of $(.5,0),(0,.5)$ have the same individual histograms.

## Sharp mean separation

Let the null consist of **all** distributions supported on $xy=0$, including misses. Let the alternatives be all distributions with at least fraction $\beta$ in $\min(x,y)\ge1/k$. Allow an independent random choice of the three connections with any probabilities, and arbitrary score functions, possibly randomized, taking values in $[0,1]$. The performance criterion is the smallest alternative mean minus the largest null mean, before measurement error. Its maximum is
$$
 \boxed{\max\left\{\frac{k\beta}{3(k-1)},\ \beta-\frac12\right\}.}
$$
This is a statement about single-reading mean differences. It does not optimize error probabilities of arbitrary multi-trial tests.

**Attainment.** The three-connection rule gives the first term and has constant null mean. The second is achieved by picking just one port fairly and scoring whether it reaches $\delta$. Its null mean is at most one half. Either use the better rule, or commit to a design for a prespecified $\beta$.

**Upper bound by explicit hard distributions.** Use integer coordinates in units $1/k$ and randomly exchange the two entries of every displayed pair. Set
$$
 \beta_*=\frac{3(k-1)}{4k-6},\qquad a=\frac{\beta}{k-1},\qquad r=\frac{(k-3)a}3 .
$$
For $0\le\beta\le\beta_*$ use these distributions, with omitted probabilities zero.

| Pair before random exchange | Null | Alternative |
|---|---:|---:|
| $(0,0)$ | 0 | $r$ |
| $(0,1)$ | $1-(k-2)a$ | $1-\beta-r$ |
| $(0,j)$ for each $2\le j\le k-1$ | $a$ | 0 |
| $(1,j)$ for each $1\le j\le k-1$ | 0 | $a$ |

The rows sum to one in each column after counting multiplicities, with all entries nonnegative. At a single port the difference of the alternative and null laws moves $(\beta-r)/2$ from zero to one. At the sum it moves $a+r$ from one to zero and $k$ in amounts $r$ and $a$. Both total variation distances equal $k\beta/[3(k-1)]$. A score between zero and one cannot separate the two means by more than total variation for any connection. Randomizing the connection does not help.

For $k\ge4$ and $\beta=1$, take half each of $(0,1),(0,2)$ under the null and half each of $(1,1),(2,2)$ under the alternative. Each of the three distances is $1/2$. Mix these two distributions with their respective distributions at $\beta_*$ to interpolate to any remaining $\beta$. By convexity the distances are at most $\beta-1/2$. For $k=3$ the first range already reaches one. This bound includes designs with varying null mean and proves the claimed optimum.

## One experiment and the older wave prediction

At $p=.7,T=32$ the [interval certificate](../PhaseRouting/FollowUp/certified.csv) bounds the probability of both ports in $[.20,.75]$ below by $\beta=3853/8192$. Hence the three-connection rule guarantees mean at least $1/3+5\beta/12=.529307\ldots$. The diagram and table use the specified equal-link sweep and uniform hidden share. These are model predictions for analog deposits.

| Duration | Fine grid mean center | Fraction with both at least 20% | Mean one-meter score |
|---:|---:|---:|---:|
| 1 | .96064 | 0 | .33333 |
| 8 | .02350 | 1 | .75000 |
| 16 | .12010 | .28539 | .56588 |
| 32 | .01146 | .63406 | .70880 |
| 128 | .00000115 | .10617 | .41047 |
| 2048 | below .000001 | .01180 | .34149 |

For the [registered comparison](singlemeter-protocol.md) use 500 independent launches. Randomize after storage. Keep every attempt. For the binary implementation compare the bounded score to a fresh independent uniform draw, recording one when the score exceeds it. Assign missing readings zero. Independently bound all mean bias by .01, with joint failure probability .001, including power normalization, switch isolation, mode mismatch, dead time, storage leakage, gain, randomization and misses. For example $g$ is 5-Lipschitz, so .002 absolute fraction error alone could use that entire budget. If calibration fails, no decision follows.

Reject the no-sharing model at **214 or more ones**. The mean threshold before rounding is $1/3+.01+\sqrt{\log(1000)/(2\cdot500)}$. Hoeffding's inequality bounds false rejection by .001 before calibration failure, and missing the registered alternative by .000180. The [binomial calculation](singlemeter-trials.csv) is tighter for iid randomized scores. A result significantly below the lower prediction instead challenges the stipulated sweep or the calibrations. Other settings are diagnostic.

No measurement here has been performed. Linear classical wave evolution with the same frequency programming predicts the same fractions. An ideal single excitation with an exclusive, number-resolving final readout is a different preparation and instrument. In that case at most one absorber receives an excitation. The score does not turn fractional classical action into photon coincidences, choose a hidden winner, distinguish a wrong single port, or derive the supplied scale $N$.

## Independent checks and replay

Run **python3 LocalExchange/singlemeter.py** in the [replay environment](README.md#replay), seed 77009. [Linear programs](singlemeter-checks.csv) minimize the largest of the two single-port and sum total variation distances on finer grids, using symmetry between the ports. They agree with the sharp bound within $10^{-7}$. The example with the same three histograms is an exact check.

The [new sweep](singlemeter-data.csv) alternates exact diagonal phases with an exact center and bright-mode rotation. A symmetric composition with weights $w,1-2w,w$ where $w=1/(2-2^{1/3})$ cancels the cubic integration error. The backwards substep is numerical. [Time-step refinement](singlemeter-steps.csv) uses 101 fixed inputs and up to 2,048 steps. The separate input grids use 200, 800 and 3,200 midpoints at 512 steps. Grid entries have no experimental sampling uncertainty.

Run **python3 LocalExchange/checks/singlemeter_archive.py** separately from the repository root. It reads the unchanged [joint trajectories](../PhaseRouting/FollowUp/joint.csv.gz) and rebuilds the [archive comparison](checks/singlemeter-archive.csv), evaluating all three possible scores, with the summed amount obtained independently as one minus the center. Input SHA256 is 5c741bda7a7f7550b0de9ee1be46c3a7f8ae2dc91c08299a4691c33a8edfb64f. The largest mean difference on matched short sweeps is below $7.4\times10^{-9}$. The 12,800-point archive grid supplies the table above. The 50,000 synthetic batches per test case check statistical power separately.
