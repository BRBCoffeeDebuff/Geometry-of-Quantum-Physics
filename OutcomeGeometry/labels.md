# 35X · Can the geometry of light tell us what to count?

[Proof](labels-proof.md) · [False passes and instrument](labels-check.md) · [Sources](labels-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

Give a detector a set of symbols. It might show a circle, a square, a triangle, or one of many other marks. No symbol comes with a number. Could the geometry of light tell us which one means zero, which means one, and so on?

**Yes for a family of ideal optical comparisons with a strong agreement condition.** We can infer the numbering of the records, their probabilities, and under further calibration their energies. The detector and its capacity to make a record are already present.

## Two ways to ask whether the same thing happened

Draw the difference between two pulses as a function of time. The [minimum on a sheet](../ActionScale/boundary.md) gives the action of that difference. Assume the probability that one wave passes the test for the other is the exponential of minus this action divided by a calibrated scale $a$. This is the usual prediction for matched coherent light. It is an extra physical rule.

Randomize the phase of the pulse on each launch. Then compare two quantities.

* Read the detector twice on independent launches. How often are the two symbols the same?
* Make a fresh wave and use a test matched to another independently drawn wave. How often does it pass?

Suppose the two rates agree, down to arbitrarily faint inputs. We need either comparisons between different brightnesses as well, or the [common geometry of matched measurements](gram.md). In the second version, the sharp record symbols must have corresponding preparations that can be told apart perfectly.

## How the first symbols acquire numbers

In one mode, measure brightness $t$ as incident wave action divided by $a$. Averaging the wave comparison over phase produces a sum of squares. The terms before squaring are
$$
 e^{-t},\qquad e^{-t}t,\qquad e^{-t}t^2/2,\qquad e^{-t}t^3/6,\ \ldots
$$

These are familiar Poisson probabilities. The hard question is whether another list of numbers could give the same comparisons.

As brightness approaches zero, the first term goes to one. That identifies the vacuum symbol. Look at the remaining probability, divide it by its leading small factor and take the limit again. The remaining weights have to be nonnegative, add to at most one in the limit and have squares summing to one. Only **one** weight can survive with value one. That identifies the next symbol. The [proof](labels-proof.md#2-why-even-unlabeled-records-have-to-fall-into-place) shows why this argument can be repeated and why the comparisons fix each weight over the whole calibration family.

At brightness one the probabilities of zero, one and two are about 36.8%, 36.8% and 18.4%. A mean of one is a poor way to prepare a sure single.

## The test that fooled us

For two modes, rotate the two one-unit readings by 45 degrees. Leave the other readings alone. At equal brightness in the two modes, the probability that a pair of readings matches stays the same at **every brightness**. Even a long scan can miss the change.

![Equal powers hide a rotated detector. At unequal powers the record agreement rates separate. Rotating higher levels can be almost invisible at low brightness.](labels.png)

At mean actions .25 and 1.25, the matching rates are **17.42% and 14.93%**. [A proposed comparison](labels-check.md#fixed-paired-comparison) uses 21,099 pairs of launches, with stringent control of errors. The exact reconstruction needs arbitrarily accurate comparisons. A very high reading can change substantially while leaving only a tiny trace in a weak-light test.

## Which detector? How much?

With the shared geometry, calibrate two different ways of mixing the waves. The theory then gives the ordinary multiphoton counting probabilities. In particular, a single step entering a 70/30 splitter is received entirely at one output, with respective chances 70% and 30%. For two identical single steps entering opposite sides of a balanced splitter, both leave together.

To turn a symbol into joules, require a definite energy per symbol and independently check mean absorbed energy against incident wave energy over the calibration family. At one angular frequency $\omega$ the symbol numbered $n$ then has energy $na\omega$. Only a mean follows if a given symbol can pay a random amount.

**What remains unexplained.** The reference action entered the wave comparison at the beginning. The new agreement condition needs a physical explanation. A model of the actual choice and preservation of one outcome is missing. Ordinary quantum optics predicts all these results directly once the quantum state and the detector are supplied. This is a conditional reconstruction of an optical law, with no new experimental evidence for a theory of all quantum physics.
