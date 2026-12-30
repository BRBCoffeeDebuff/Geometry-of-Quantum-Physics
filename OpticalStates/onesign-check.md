# Counting test and separate path demonstration

[Guide](onesign.md) · [Proof](onesign-proof.md) · [Protocol](onesign-protocol.md) · [Calculation](onesign.py) · [Figure](onesign_plot.py)

Use the [pinned environment](README.md#replay) at repository root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/onesign.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/onesign_plot.py
~~~

* The [linear programs](onesign-data.csv) maximize the hypothetical full double probability with fixed monitor and balanced rates. They constrain the two branches, positive signed return and pass ceilings in both directions. All 56 cases, including ratios below one and endpoints, agree within $10^{-9}$. Raising $K$ above $1-m$ cannot increase the analytic ceiling. The explicit assignment attains it at equality.
* The [direct complex calculation](onesign-matrix.csv) uses 720 random pairs and projectors in dimensions 2, 3, 6 and 11, seed 4524. It computes returns independently before comparing to the scalar formula at four ratios. Maximum absolute identity error is below $10^{-14}$. Leaving out the half-turn gives errors up to .9924. These checks supply no statistics about an experiment.
* For the [45W examples](branchreturn-proof.md) call the third coordinate of the mixed-branch model yes. At $t=1$ the required signed return is .13728. At $t=3$ [it is negative](onesign-failure.csv), about $-.04991$. In the indefinite example designate the smaller coordinate of the .99/.01 preparation yes. The corresponding values are .2 and $-.04$. Both lack the signed operation with the postulated response. For the oblique bit choose input 1, verifier 2 and branch 1. Then $A=.9>q=0$. Reciprocity already fails.
* In a [two-path illustration](onesign-rail.csv) prepare a calibrated lossless splitter at power $p$, attenuate the other path to $1/9$ **power**, turn that path by $\pi$ and undo the preparation. Record incident power, return, other output and loss. At $p=.25$ the return is zero, compared with .25 for a zero phase turn. Quantum single-path superposition probabilities and classical energy fractions coincide. Check $p=.6,.8,1$ and ratio 7.25 as further controls. Independently calibrate the phase, insertion loss and splitter before the return measurement. A discrepancy larger than propagated uncertainties would test the optical implementation only. There is no method here to produce unknown labelled copies of the hypothetical full pair or to undo a destructive click.

## One prospective decision

Use the [four-route setup, source alternatives and safeguards](matchcost-check.md) with the same independent monitor and common input assumptions, absolute rate biases at most .002 and disjoint clocked trials. The alternative remains at least 99% single photons with at most 1% pairs, effective main efficiency .8, monitor .18–.19 and dark probability .0002. The algebraic score at $t=3$ is
$$
 S=r-1.5C-.375M .
$$
Allow .002 total extra on the null for the [three model errors](onesign-proof.md), sufficient if each is at most .0005. This is a conditional sensitivity target, not an accomplished calibration. It must be justified independently for the required inputs. Readout biases add at most .00575 in either direction. The null mean is then at most $.625+.002+.00575$. Before bias the alternative has $S\ge .80004-1.5(.00336)-.375(.19174)=.7230975$.

Use **4,000 trials per route**, 16,000 total. Reject only if $\widehat S>.674$. For independent shots Hoeffding's one-sided bound is $\exp(-2n g^2/2.890625)$ with $n$ trials per route, since the two full contributions have weights .5 each and the remaining weights are $-1.5,-.375$. Take distances $g$ to the adverse means above, rounding the reference down to .723. [Size and miss bounds](onesign-test.csv) are .00902 and .00565 rounded up. At 3,800 per route the size bound fails .01. [Seven design comparisons](onesign-ratios.csv) use a midpoint calculation before the extra model allowance. The half-turn alone has insufficient margin. The decision uses just ratio three, with no scan on experimental data and no second decision using 45V. All numerical design choices precede any real trials.

A rejection bears on the conjunction of source, geometry, detector and calibration assumptions. Agreement with the reference would not distinguish the temporal geometry from standard quantum optics. This weaker set of assumptions costs four times the launches of the 45V design.
