# 30T · A finite comparison with unknown additive costs

[Explanation](bias.md) · [Screen and design](bias-protocol.md) · [Code](bias.py)

## Three settings suffice

Use the [30S](routes-proof.md) costs in units $E_*L$. Two random differences $z_1,z_2$ add to the cost if A is chosen at gate 1 or 2 respectively. Subtracting a constant for the B alternative changes no comparison. Negative differences are advantages. Both differences may share any hidden input. Require that their **joint law** be fixed over the three settings. Neither one can depend on the candidate mark at the other gate. Choose a global minimum, with arbitrary tie handling.

For two balanced pulses with $0<d<1$ the four objectives in order AA, AB, BA, BB are

$$
1+z_1+z_2,\quad d+z_1,\quad d+z_2,\quad 1.
$$

AA requires both $z_i\le d-1$ by comparison with the mixed records. Conversely strict inequalities suffice. BB requires both $z_i\ge1-d$, again with strict inequalities sufficient. At a long gap $d'\ge1$ each decision is separate. At A input fraction r, A wins strictly if $z_i<2r-1$ and B wins strictly if $z_i>2r-1$.

Choose $d/2<r<1/2$. Every offset pair permitting AA at the short setting forces AA in the low-A control with both shares r. Every pair permitting BB forces BB in the high-A control with both shares $1-r$. Integrate these inclusions against the same law to obtain

$$
\boxed{
P_{\rm short}(AA\ \text{or}\ BB)
\le P_{\rm low}(AA)+P_{\rm high}(BB).
}
$$

Different actual draws on different blocks are fine. The comparison does not identify hidden variables with measured quantities. It requires use of the same probability measure in the three integrals. Dependence, atoms, and worst-case ties do not weaken the inclusions. A gap-dependent **correlation** of the two biases can break the premise even when each marginal distribution stays unchanged.

For $d=.25$, $r=.15$ the ordinary independent reference gives left side .5 and right side .045. The 30S box perturbs each short objective by at most .014, so AA requires $z_i\le-.722$ and BB requires $z_i\ge.722$. The most restrictive long thresholds are −.704 and .704, and the long gap 1.5 remains above one. The strict containments therefore hold throughout the box, even with setting errors correlated with the hidden state if the joint bias law itself stays fixed. The comparison need not hold at $r=d/2$ with atoms and biased tie handling.

## What all long-gap calibrations determine

Suppose the model gives the ideal product distribution for **all** long-gap p,q in (0,1). For $t_i=2p_i-1$ the probability of AA lies between the probabilities of both strict and both weak lower-tail events for $z_1,z_2$. By using thresholds just below and just above any interior pair and taking limits, both joint probabilities must equal $(1+t_1)(1+t_2)/4$. The same argument for individual A probabilities gives continuous uniform marginals on $[-1,1]$ with no endpoint masses by the limiting values 0 and 1. Thus the biases are independent uniforms. This identifies the law by calibration. It does not explain its physical origin.

Consequently AA and BB each have probability $d^2/4$ on a short balanced pair. The probability of a repeated destination is $d^2/2$. The missing mass goes equally to AB and BA by symmetry. At zero length the repeats vanish, at one they recover ordinary independent records. At $d\ge1$ the model is exactly two separate random thresholds. Only in this latter regime does the rule give the full independent statistics across all splits. The temporal interaction then has no selection effect.

For the general comparison the four minimizing regions are polygons in the bias square. Intersect the square with the three half-planes for each word and divide area by four. An independent calculation at fixed $z_1=x$ compares the best cost for second mark A before adding $z_2$,

$$
a(x)=\min(C_{AA}+x,C_{BA}),
\qquad b(x)=\min(C_{AB}+x,C_{BB}).
$$

The conditional probability of second A is the uniform distribution function at $b(x)-a(x)$. Assign the first label using the winning entry within each minimum and integrate over x. At $p=.55,d=.25$, the exact area outputs for the two later settings are

| Later A fraction | AA | AB | BA | BB | Earlier A |
|---:|---:|---:|---:|---:|---:|
| .10 | .0034375 | .490546875 | .323203125 | .1828125 | .493984375 |
| .90 | .2671875 | .303203125 | .426796875 | .0028125 | .570390625 |

The change .07640625 is a failure of the earlier observable to be independent of the subsequent choice. Neither conditional selection nor a hidden reordering of the two pulses was used. At held-out .43 and .17 the first probabilities are .435737375 and .493401625. These are diagnostics, with no new significance assigned.

**Broken control.** Use the calibrated uniforms only for the long controls. Use independent ±3 differences at the short balanced setting. Each local difference now dominates the possible saving from the shipment, so all four words occur equally often. The displayed inequality fails. This copies the three numbers by changing the law. It neither explains the change nor fixes single-pulse statistics at every other setting. It also shows why the result should not be attributed to all models with random boundaries.

## What to record

Use independent two-gate blocks prepared as in [30S](routes-proof.md#first-lock-the-record). The short balanced and two long equal-split controls are randomly interleaved in equal probabilities. The first bit in each **gate** is the A flag, whether B also fired or neither fired. In the short setting score +1 if the two A flags agree. In the low setting score −1 for two A flags. In the high setting score −1 for two absent A flags. Else score zero. Log both lamps' flags and timestamps and the setting and clock for every gate. Unconditional first-gate dependence on a later intervention is a separate diagnostic with the delayed choice of 30S.

The ideal null has mean at most zero. The quantum or discrete independent particle comparator has mean $(.5-.045)/3=.1516667$. The [48 two-gate patterns](bias-flags.csv) use the vacuum, one and two input mixture (.00075, .999, .00025), .997 transmission and .0001 dark probability per window and detector before residual errors. Their predicted mean is .1513961. Verify source independence, linear fractions, mode overlap, efficiency, dark response, guard intervals, recovery, readout windows and control isolation independently. Check all repeat rates against randomized gaps and prelaunch blank controls. Such checks cannot prove invariance of the unobserved bias distribution. In particular, detector memory can depend on the gap.

Within each setting the score range is one. A bit error on either gate changes a block's event indicator by at most one. A conservative union allowance per gate is .001 source, .002 split, .003 loss, .0001 dark and .0002 residual readout failures, totaling .0063. Twice this leaves .0074 within the .02 bias budget for any other effects on the mean. Under the payment model the calibration must separately justify the report with a full unit at either site. No optical conversion from a fraction to a click is assumed.

For the predeclared 8,192 independent blocks, reject the stipulated fixed-law model at 614 points or more. The score range across settings is two. One-sided Hoeffding bounds at .02 and $.1513961-.02$ give [size below .00000426 and power above .9999979](bias-test.csv). A low score alone cannot establish this law. Across the five primary 30P–T comparisons the sum of nominal false rejection bounds stays below .00065. A combined calibration failure budget of .009 would keep family error below .01. This is a prospective allocation, with no apparatus data or certified temporal scale.

## Reproduction

Run bias.py and bias_plot.py in the [shared environment](README.md#replay). [110 rows](bias-data.csv) compare clipping with adaptive integration split at all changes of linear formula. Worst difference below $3\times10^{-16}$ against $10^{-8}$ target. Independent uniform draws, seed 3002001 and 65,536 pairs per row, give maximum absolute frequency error .006493 within the simultaneous 99% Hoeffding radius .00932 for 440 events. [225 atom pairs](bias-atoms.csv) including ties were checked against strict long wins over the tolerance corners. The continuum statement uses the analytic bound above. No model was refitted at the short interval.
