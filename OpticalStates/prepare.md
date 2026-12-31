# 36W · What can we actually prepare?

[The state before loss](latent.md) · [Proof](prepare-proof.md) · [Numerical comparison](prepare-check.md)

Imagine having a mathematical catalog of optical pulses and a small collection of laboratory tools. Does every pulse the tools make fit somewhere in the catalog? [36V](latent.md) gave a conditional yes. Turn the question around. **Can those tools get arbitrarily close to every entry?**

For any positive effective transmission, the answer in this idealized model is also **yes, for the state before readout loss and with permission to keep only announced successes**. There is a large price. At one setting the simulation puts 99.36% of the accepted pre-loss state along the intended direction. Only one launch in about 46 million succeeds. A more ambitious setting costs roughly 117 billion launches per success.

## The trick

Make a correlated pair of modes. Keep one and ask a precise question of its partner. The answer prepares the retained mode. To ask whether the partner has exactly one excitation, combine it with a separate pulse announced by a click, amplify two complementary wave components and ask for silence at both detectors. The comparison is very selective at high gain. The proof controls the error even when the signal has arbitrarily many excitations.

We also need comparisons with superpositions. Ordinary interference with reference waves supplies the relative phases. An established polynomial construction organizes the required comparisons for many modes. The new step in this argument is tracking the approximations and success rates for the restricted detector model. The [prior work](prepare-protocol.md) already gives synthesis with stronger tools.

![Before and after loss, acceptance rate and sensitivity to dark heralds](prepare.png)

## A phase you can check

Choose an equal combination of vacuum and one excitation. Set their relative phase to plus or minus a quarter cycle. The two preparations have the same occupation probabilities. Add a known reference at the end and they give different chances of silence. With the primary settings, the probability of the **whole** requested record is .05769% versus .03317% per launch.

At half transmission even a perfectly prepared target, once transmitted, has only 85.36% overlap weight with the original target. The construction cannot undo the final loss. A fixed rate of false heralds also breaks the clean approximation. Those effects matter before any discussion of an actual experiment.

The claim concerns approximation with finite circuits of growing size. It does not explain why a run has one particular record, establish a fundamental amount of action, or show that optical controls describe all of matter.

[Assumptions and synthesis](prepare-proof.md) · [Primary design and estimates](prepare-check.md) · [Research index](README.md)
