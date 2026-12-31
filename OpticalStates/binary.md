# 38G · When a noisy detector can do as well as a perfect recording

[The question](binary-protocol.md) · [Proof](binary-proof.md) · [Experiment and checks](binary-check.md) · [Previous result](memory.md) · [Guide](chain.md)

Two different wave histories can look exactly alike during a short recording. A device that started earlier might respond differently to them. How closely can a fresh detector copy its **probability of staying blank**?

Give one competitor a perfect description of the mean field during the recording. Give the other one quantum measurement on the light in that same interval. Neither has access to earlier information. For the one-shape detector rule studied here, **the best worst-case error in probability is exactly the same for both competitors**. This holds at every recording length and every fixed upper bound on incoming action. It does not mean a detector knows the mean field or can predict the result of an individual trial.

## One example

The receiver with memory compares the integrated history with a simple arch. Choose the [calibration](filters.md) for which a unit squared match multiplies the blank rate by $1/e$ and vacuum gives a blank 70.71% of the time. Limit the mean incoming occupation to one. Suppose the fresh detector can listen only during the arch itself.

* For the most ambiguous recording, two possible histories give blank probabilities of 26.53% and 70.52%. Both look identical to every fresh receiver. Any one answer has to miss by at least **22.00 percentage points** on one of them.
* The perfect processor can take the midpoint of the allowed range for each recording. The quantum receiver can instead measure one carefully chosen field component and use a smoother rule to accept a blank. It reaches the same largest error, giving 48.52% on the hardest pair.
* Ignoring the missing part and keeping the old detector calibration costs up to 32.37 points. Comparing zero field to an invisible pulse alone would reveal a lower bound of only 11.76 points.

![A local response fits the widest ambiguity of the full-history blank probability. Longer recordings help a balanced template particularly strongly.](binary.png)

The shaded region shows all the probabilities compatible with a given squared visible match. The orange line need only stay within 22 points of **both edges** throughout. At the far right it lies outside the shaded region. This is allowed by the stated worst-case objective. The quantum measurement does not reproduce the midpoint on every input.

## A way to test the missing memory

Play the same bipolar pulse inside the recording window every time. Before the window, play an earlier bipolar pulse with either sign. A fresh receiver must give equal rates. The specified receiver with memory predicts **70.04% versus 58.81%**. These finite-energy inputs are easier to describe than the hardest mathematical pair. They test the memory assumption. They would not certify an optimum over all possible inputs.

Keeping a longer record helps. At eight times the template duration the worst-case error is 7.77 points for the arch. For a balanced template with positive and negative area canceling, it is about 0.12 points. The [boundary calculation](memory-proof.md) supplies the amount of missing information. One angle converts that amount into a probability error.

**What came from geometry?** A single angle suffices to calculate this best error. Standard quantum optics supplies the noisy measurement and the probability rule. We allowed a new calibration for the fresh detector, including its vacuum rate. A requirement that the vacuum rate stay fixed changes the problem. For several templates the proof gives an exact criterion sufficient to achieve equality and a common leading error for long recordings. Exact equality at every duration for arbitrary lists remains open. Nothing here derives the existence of one definite record.
