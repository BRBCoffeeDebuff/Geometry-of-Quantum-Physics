# Count the visits and the photons

[One pulse](../ONE_PULSE.md) · [Previous guide](one-speed-at-a-crossing.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A brighter source, a longer wait and another trip through the same apparatus are three different resources.** They can all help with the same question. Which side of a nearly tied pair did the source choose?

## Give the receiver more copies

In the [repeated launch](zzcopies.md), the hidden setting remains fixed for each block of photons. With 70/30 gains and duration 4, a simple majority of 4,096 readings gives about 1.01% error. A [staged receiver](zzwaiting.md) achieves about the same error with 783 photons on average. The hardest 7.88% of blocks take 5,460 photons each. We pay for every request. If the error promise must hold even arbitrarily close to a tie, the average cost becomes infinite.

## Give the receiver the actual device

In a different experiment we reuse [one coherent interaction and its inverse](zzpasses.md). The receiver sends one photon through multiple times, preserving relative phase. It has to protect the wave and supply the controls. At a fixed budget of 255 uses the ideal error is 1.53%, compared with 2.20% from the best measurement on 255 independent outputs. Loss of .5% per visit raises this loop's error to 22.07%, even using the prior on empty trials.

![Loss can remove the improvement from sending one photon through again](zzpasses.png)

[Shorter retries](zzrescue.md) help. For every allowed receiver in the complete-erasure model, the best error at a fixed budget of $n$ visits has the order of the larger of $1/n$ and $\sqrt{\epsilon/n}$, with $\epsilon$ the independent loss probability per visit. Keeping the ideal scaling requires reducing loss as the number of visits rises. At fixed loss there is no such improvement in the exponent.

## Limit the source as well

Now grant an extra operation. Store an intermediate reading while keeping the same photon available. If the photon is lost, earlier readings survive. [One replacement](zzstores.md) makes it less likely that all available histories will be short. At loss $1/n$, one photon gives optimal error of order $\log(n)/n$. Two give order $1/n$ under the same total visit cap. Counting injected photons matters even when we can buy unlimited storage.

## Where that leaves the geometric explanation

A turn in wave-state space and the length of the available history explain the error rates. Standard optics and quantum measurement theory give the same predictions. All four comparisons assume a supplied photon, a calibrated interaction and a rule for making a record. Storing the record introduces another apparatus. Nothing here derives a fixed quantum of action, a physical time shortcut or a holographic origin for the detector. The next experiment removes the protected memory and keeps only destructive outputs.
