# 66E · Can a slightly biased blank imitate all six orders?

[Index](README.md) · [Prior work and test design](tiltedblank-protocol.md) · [Program](tiltedblank.py) · [Data](tiltedblank-data.csv) · [Orders](tiltedblank-check.csv) · [Trials](tiltedblank-trials.csv) · [Replay](README.md#replay)

Imagine sorting blank displays into trays by a microscopic feature the reader cannot see. Give one tray slightly more weight. The display still says blank on every trial. Can the device now reproduce the score we attributed to a coherent blank?

**Yes, even if we reverse every pair of buttons and check all three frequencies.** The first imitation below succeeds in the three original orders. Reversing the order exposes it. The second imitation passes all six. The two classical receivers use real equilibrium reversals of their programs, keep the earlier mark protected and have no access to future choices.

![Six orders make the first imitation visible but cannot expose a second tuned preparation.](tiltedblank.png)

The cost of this trick is small. It is a difference in free energy between two preparations of the blank. In units of $k_BT$ its least possible value rises from **.000531** to **.000954**. This is an exact answer for the specified stochastic class. The construction requires additional hidden states and externally specified contacts. It does not reproduce every feature of the coherent device.

## What is being matched?

Use [66C's experiment](secondport.md) with the [66D target](pricedport.md). From an initial blank apply the equilibrium reverse of button $i$ then forward button $j$. Record first symbol, second symbol or blank. For every distinct order the target law is
$$
 (f,s,b)=(.45,.34875,.20125).
$$
The reference ready distribution is $\mu=\pi(\cdot\mid R)$ for a common equilibrium $\pi$. The actual distribution $w$ can differ but must be independent of both choices. Keep the protected stationary stochastic matrices $K_i$, using their true adjoints for reversal. Allow arbitrary hidden size. The dimensionless excess free energy within the blank is $D(w\Vert\mu)=\sum w\log(w/\mu)$ in nats for Gibbs weights. The equilibrium cost of excluding already lit symbols is additional. This is a state cost, with no assertion of attainable reset efficiency.

## Three orders

Randomize over 12, 23 and 31. The second-symbol indicator results from a fixed stochastic map of the initial hidden state. Under $\mu$ it has mean at most one third by 66C. Data processing gives, for $s>1/3$,
$$
 D(w\Vert\mu)\ge s\log(3s)+(1-s)\log[3(1-s)/2].
$$
This is .0005307833. The construction below attains the bound with the full three-symbol law for those orders.

## Six orders

Choose $i$ uniformly, then $j$ uniformly from the other two. Consider an auxiliary description only for computing the law. At a remaining ready state $u$ after the reversed first program, draw two independent potential success bits for the two possible next buttons with their true conditional probabilities $h_j(u)$. Use the selected bit. The hidden class $L$ is either an already written first mark or the number 0, 1, 2 of successes among those two bits. Under $w$ its probabilities have the form
$$
 q=(f,b-H/2,H,s-H/2).
$$
Here $H$ is the chance of one successful alternative. These bits require no actual joint measurement.

Under $\mu$ the law after the first program on ready states is $\mu_u(1-h_i(u))$ by [66B](sharedblank.md). Equivalently, sample $u$ from $\mu$, draw **three** independent bits there, and declare a first mark if bit $i$ is one. If $a_k$ is the probability of $k$ ones, the reference law of $L$ is
$$
 p=((a_1+2a_2+3a_3)/3,\ a_0,\ 2a_1/3,\ a_2/3).
$$
This device for computing $p$ does not purport to realize the off-equilibrium dynamics. The actual map to $L$ is the same for $w$ and $\mu$, so $D(w\Vert\mu)\ge D(q\Vert p)$.

Choose $0<x\le1$, $y=(3-x)/2$, $z=3-2x$. For $r=(x,y^2/z,y,z)$, $p\cdot r\le1$ because the four coefficients of $a_k$ are $y^2/z,1,1,x$, all at most one. Nonnegative divergence from the normalized tilted law $p r/(p\cdot r)$ gives
$$
 D(w\Vert\mu)\ge q\cdot\log r=f\log x+s\log z+b\log(y^2/z).
$$
The unmeasured $H$ cancels. This is directly a bound on an average of three observable weights. For the target, the right side is strictly concave, with unique maximum at
$$
 f/x-2b/(3-x)-2(s-b)/(3-2x)=0.
$$
At this root $x\simeq .95844$ the bound is **.0009537420**. No fit to the simulated trials is involved. The fixed test below uses a nearby rounded value.

## A stochastic receiver that attains each minimum

Use 18 ready states. Each carries an activation pattern of three bits, with one or two ones, and one of three roles. Under $\mu$ the two entries are independent. If the equilibrium first probability is $F$, use probability $3F-1$ of two ones and the remainder of one. Within each size distribute patterns uniformly. Thus each bit has probability $F$. The actual preparation changes only the role weights.

| Design | Reference role weights | Actual role weights |
|---|---|---|
| Three orders | $F=2f/[3(1-s)],\,1/3,\,2b/[3(1-s)]$ | $f,s,b$ |
| Six orders | $F=f/x,\,2b/y,\,(s-b)/z$ | $f,2b,s-b$ |

In the second row the root equation gives $F= b/y+2(s-b)/z$. Together with $x+2y=2x+z=3$ this normalizes the weights. The two values of $F$ are .46065 and .46951. Each mark has equilibrium mass half the total ready mass, sufficient for either design.

Specify the **reversed** matrix for $i$ as follows.

* First role goes to mark $i$. The other roles are redistributed proportionally to $\mu$ on the ready states with bit $i$ zero, in two separate groups.
* For three orders, group by whether the cyclic successor bit is one or zero. In each nonconstant pattern there is exactly one cyclic zero-to-one edge, so the first group has mass $1/3$ by symmetry. For six orders, group by whether one or both remaining bits are one. The masses are $2(2-3F)/3$ and $(3F-1)/3$. These match the indicated reference role weights.
* From mark $i$ return to each ready state $u$ with probability $2\mu_u h_i(u)$, where $h_i$ is its bit. Stay on that mark with the remaining probability $1-2F$. Freeze every other mark.

This fills each target ready state with its equilibrium weight and preserves the mark weights. The equilibrium adjoint is a valid forward program with exactly the indicated activation bits. The recipe works without knowing the next command. For six orders the middle role succeeds half the time for either alternative. The last succeeds always. For three orders the middle role always succeeds for the cyclic successor. Thus the full desired laws follow. Taking the relative entropy of just the roles gives equality in each bound.

This construction uses general Gibbs-preserving kernels. For example, assign the marks energy $k_BT\log3$ and choose ready statistical weights summing to $2/3$ in unnormalized Gibbs units. This may split ready energies. It is a wider class than fixed finite bath swaps on a degenerate qubit. A forward button alone succeeds with probability $F$ in these examples, differing from .45. That check would expose **these** imitations. It would take another argument to exclude every imitating receiver.

## Checks and decision

Run **python3 -B tiltedblank.py**, seed 66005. The [matrices](tiltedblank-check.csv) reproduce all intended orders, preserve equilibrium and meet the analytic costs to $10^{-10}$. The first design gives .334458 on the three opposite orders. Using the wrong reverse in the six-order device gives .249071. Independent constrained minimization over the four pattern weights and $H$ came within $6.1\,10^{-9}$ on the [28 cases](tiltedblank-data.csv). At .852 the optimizer reported failure and that flag remains in the table. Numerical minimization does not certify sharpness.

Use all six orders, two million independent launches and the [registered score](tiltedblank-protocol.md) at $x=.96$. Score a malformed output as first, the smallest weight. Include all failures and separately check the rate of misclassification. With independently established $D\le .00060$ and adverse score error at most .00006, reject this constrained model for mean above .00078. The range is $\log(1.08/.96)$. Hoeffding gives false rejection below .01574 and missed rejection below .02616 at target mean .00095241, plus calibration risk. [Simulated means](tiltedblank-trials.csv) were .000908 for the coherent model and .000947 for its biased imitation. Both clear the line. The imitation violates the entropy budget.

Certifying that budget would require independent control of preparation, for instance a resolved spectrum and population bounds, or a verified mixing model. Check pulse reversal, label isolation, randomization, recovery and readout separately. Without those bounds, even unlimited repetitions of this experiment cannot distinguish the two full terminal laws.
