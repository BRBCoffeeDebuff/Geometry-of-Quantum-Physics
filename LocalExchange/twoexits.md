# 68P · Keep both exits

[Index](README.md) · [Prior work and test design](twoexits-protocol.md) · [Program](twoexits.py) · [Data](twoexits-data.csv) · [Refinement](twoexits-grid.csv) · [Trials](twoexits-trials.csv) · [Replay](README.md#replay)

**Keep the other beam.** Put the same analyzer P at the beginning and end. In the middle use a splitter Q. At both exits measure how much light falls outside P. The two amounts have to agree for ideal projections on a prepared P input. This works with a dim beam in one mode, a bright beam in another and any relative phases.

Why? Without the splitter the outside component would be zero. The two pieces that add to zero have equal lengths. No reconstruction of the internal directions is needed. An optical element redirecting one piece can break the equality.

![Balanced escape on two arms, a reset of one arm and the effect of leakage in the initial preparation](twoexits.png)

## What this replaces

The [earlier comparison](backfilter.md) used a third filter and needed equal illumination. [A biased source](biasedbeam.md) can fake all its reset numbers. Here the same biased example gives zero outside P on **both** arms. The original ideal example gives about .16609 on each. Redirect all Q successes into a shared direction and leave the other arm alone. The Q arm now gives zero, the other still gives .16609. The discriminating signal is the asymmetric change.

On independent launches from the same source use a bypass or measure both paths. Tag the intermediate arm without resolving its internal directions. A binary detector at each final analyzer reads inside or outside P. Include the unregistered and ambiguous trials as separate categories. Power fractions use the incident power before the splitter. Counts use the number of prepared trials before it. Never normalize an amount by the flux in its own arm. The bypass must cover the same preparation and final P. Use random interleaving and keep the source independent of the path choice. This is a local apparatus test.

## One vector identity, including preparation error

Represent an input by a matrix $W$ with $\mathrm{tr}(WW^\dagger)=1$. A single column is a pure wave. Multiple columns describe incoherent weighted fields or a purification of the quantum density $WW^\dagger$. In both standard descriptions the squared Frobenius norm after a sequence of projections is the unconditional output. Let $T=I-P$. Write
$$
 a=TQW,\quad b=T(I-Q)W,\quad a+b=TW,\qquad
 l_+=\|a\|^2,\quad l_-=\|b\|^2,\quad \delta=\|TW\|^2 .
$$
Here $\delta$ is what would escape on the bypass. If $\delta=0$, amplitudes are opposite and $l_+=l_-$. This probability symmetry also follows from the [known alternating-measurement law](twoexits-protocol.md). The vectors are defined in a common calibrated output frame, before any arm-specific reference phases. Independent constant phase shifts on the two arms leave powers unchanged.

The triangle inequality gives
$$
 |\sqrt{l_-}-\sqrt{l_+}|\le\sqrt\delta\le\sqrt{l_-}+\sqrt{l_+}.
$$
Moreover $b-a=T(I-2Q)W$ has norm at most one since $I-2Q$ is a unitary reflection. Hence
$$
 |l_--l_+|=|\operatorname{Re}\langle b+a,b-a\rangle|\le \sqrt\delta.
$$
This second bound is sharp. With P along the first axis and incident vector $(\sqrt{1-\delta},\sqrt\delta)$, use the reflection taking this vector to the second axis. Its negative eigendirection is along the difference of the two vectors when they differ. Then $l_--l_+=\sqrt\delta$. For $\delta=1$ use any reflection fixing the second axis. A coherent preparation error can enter at first order in amplitude, even when its leaked power is small. The first inequality is often stronger for two weak escape signals.

The [68N example](backfilter.md#sharp-bound-from-three-averages) has squared principal cosines $x_j^2$. For input weights $w_j$, the ideal escape on each arm is $\sum_j w_j x_j^2(1-x_j^2)$. This follows from the two-dimensional split of each principal pair and agrees with $c-Y=.25-.0839100346\ldots$ for uniform illumination of the specified 300 modes. Coherences between different principal planes cancel in the total power. For a general source the change caused by redirection may vanish. The effect size belongs to the specified alternative, while the bound holds for every input.

## A single rejection rule

Take 1,800 independent prepared trials with both outputs observed and 1,800 independent bypass trials. The complete apparatus produces fractions $\hat l_+,\hat l_-,\hat\delta$ of registered escapes per launch. Keep missed trials in the denominators. Require independently bounded absolute systematic error at most .002 in each **unconditional** probability. Characterize detector efficiencies, incident flux drift, alignment, path-dependent loss, accidental clicks and recovery on separate trials. With heralded single photons, multiphoton contamination and gate timing must also fit this allowance. There are no extra tests on selected subsets.

Reject ideal projection under this calibration only if all three conditions hold
$$
 \hat l_->.12,\qquad \hat l_+<.009,\qquad \hat\delta<.009 .
$$
Under ideal projection at least one is true of the underlying probabilities
$$
 l_-\le.09,\qquad l_+\ge.0225,\qquad \delta\ge.0225
$$
because the two smaller square roots would otherwise sum to less than .30. Thus at least one required fluctuation is bounded by a binomial tail from .092 to .12 or from .0205 to .009. With $B(t,p)=\exp[-1800(t\log(t/p)+(1-t)\log((1-t)/(1-p)))]$ the larger bound is below .000562. Dependence between the two arm counts is allowed. For the specified reset with true probabilities $(0,.16608996\ldots,0)$ the miss bound is $B(.12,.16408)+2B(.009,.002)<.000016$ by the union bound.

This uses 3,600 prepared launches excluding calibration and assumes both arm measurements can be performed on the same preparation. For analog data the same exponential bounds apply to independent fractions bounded in $[0,1]$ by convexity of the exponential. Unbounded or background-subtracted readings require a different error model.

## Controls and decision

The [simulation](twoexits.py) compares direct field projection with the principal-angle sum, tests 1,000 random complex frames and inputs and includes zero and full transmission. [Orientation grids](twoexits-grid.csv) approach the analytic leakage bound on refinement. [50,000 simulated experiments per case](twoexits-trials.csv), seed 68016, use multinomial outcomes on the two arms and independent bypass counts. The grouped means passed five-standard-error checks, and identities used $10^{-9}$. These checks do not certify laboratory biases.

* Losing the outside-P light on the Q arm alone produces exactly the same three escape rates as redirection. An audit of the complete output totals can detect missing light. Ignoring it gives a false interpretation.
* Redirecting **both** arms into P can leave the measured difference zero. Such an operation need not respect either output subspace. Commuting P and Q with input in P also give zero on both arms. These escapes alone cannot identify what happened.
* A constant phase applied to either complete arm changes no measured power. Changes of basis that mix accepted and rejected directions before the last test can matter. An uncalibrated final analyzer invalidates the rule.

**Keep the two-arm test.** It removes the purity calibration for this comparison. The price is access to both paths with matched final filters. The experiment can falsify a specified instrument, including its loss assumptions. It does not distinguish ordinary waves from quantum state update or explain the origin of a record.
