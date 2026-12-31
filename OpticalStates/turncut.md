# Two triangles close the gap

[Proof](turncut-proof.md) · [Checks](turncut-check.md) · [Literature](turncut-protocol.md) · [Setting list](turncut-rates.csv)

The [half-turn proof](separatecut.md) assumes a whole circle of questions. Here is a test with just six possible dial angles per reader and 48 scored combinations of preparation, questions and answer.

Give three readers the three arrows of a triangle, one arrow each. Sometimes swap two arrows. Sometimes hand out two copies of one arrow. For a record made before the questions, the swaps constrain what the readers can do when two questions coincide. But a record pointing along a special direction can escape one triangle's test. Turn the whole triangle by 30 degrees and repeat. Now every possible record is exposed by at least one of the two tests.

![Two trines and the angular lower bound on their combined sensitivity](turncut.png)

For the ideal channel, separated readers can rely entirely on a classical record on **at most 1.8913%** of launches on average. A decoder allowed to see all questions can manage **6.25%**. The gap is a prediction about resources under the [preparation and timing assumptions](separatecut-proof.md). The apparatus need only report three signs. No observer has to tell which launches used a quantum memory.

There is a price. Uniform upward errors of about one in ten thousand per scored probability can exhaust this certificate. The [calculation](turncut-check.md) treats probabilities as known. Sampling error has to be budgeted separately.
