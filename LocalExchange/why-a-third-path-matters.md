# Why a third path matters

[One pulse](../ONE_PULSE.md) · [Previous guide](who-knows-the-gain.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A third path lets us divide a contribution without changing the rest.** That is the step missing from a two-path experiment. It gives a short geometric explanation of why a probability has to equal a squared projection, once the detector satisfies a particular symmetry.

## First try to fool the argument

Two separated laboratories share a pair. The first laboratory selects a measurement basis. The second can vary its analyzer. To test whether the basis choice could send a message, keep every second-laboratory outcome, even those for which the other laboratory saw nothing. Compare the two logs only afterwards.

Imagine a 70/30 input to a binary analyzer. Instead of 70%, try assigning
$$
 \frac{.7^2}{.7^2+.3^2}=84.48\%.
$$
The complementary input gets 15.52%. With two equally frequent opposite labels the overall answer is still 50%. This wrong law can therefore pass the no-message check for a maximally entangled **two-path** pair.

Give each member a third path. On equally weighted labels the same proposed response predicts an overall yes rate of one third when the analyzer selects a single path and one fifth when the remote labels describe equal path combinations. That would reveal the distant choice. Discard the proposal.

## The geometry that does the work

At the first laboratory use either the three paths themselves or the three different combinations produced by a Fourier mixer. Think of these as two coordinate systems for waves. Allow each of the six labels its own response curve. The key assumption is that the curve uses only the angle between the local analyzer and the ray assigned to the label.

![The three paths differ while the Fourier mixer sees the same three intensities](threerays.png)

Here is how to read the picture. The blue analyzer divides its squared amplitudes 70/25/5. The orange analyzer divides them equally, with a phase change on two paths. In Fourier coordinates every pair of bars matches. Consequently the two analyzers give the same total when the distant laboratory uses that basis. Since the chosen basis cannot send a message, the totals also match in path coordinates.

[One adjustable phase](threerays.md) makes this work for any split. The total must stay the same when we change $(x,y,1-x-y)$ to $(x+y,0,1-x-y)$. First exchanging paths shows that their response curves coincide, using the fact that a zero projection gets zero response. Then the two smaller contributions add to the larger one. A nonnegative additive response with the correct full-scale value is linear. The input to that linear function is the **squared length of the projection**.

## A check a real instrument can attempt

For 70/30 we can replace the ideal scan by [two lists of settings](spliterrors.md) with specified weights. They need 22 distinct three-way splits. Under the symmetry and endpoint assumptions, the difference in their local yes rates times 1.6 gives the error in one joint probability. The factor is sharp for the tested sums. An apparatus that senses a relative phase outside the selected projection can evade this inference. The [counterexample](threerays-trials.csv) changes the tagged probabilities while leaving the local totals alone.

A second caution concerns [reusing the same hidden threshold](tworecords.md). This assumption gives an observable 2.18 percentage point change in a specified lossy two-record experiment. Extending it unchanged to remote preparation would [permit signalling](masksteer.md). Two individually correct histograms do not protect a theory from failure in their joint record. No such signal has been observed here.

## Are we closer to a geometric theory?

**Proof.** In one fixed three-path geometry the argument replaces six unknown response curves and unknown tag frequencies with a single probability rule. The usual quantum calculation contracts the two rays and squares their inner product. It gives the same predictions in fewer steps. The geometric argument helps explain which symmetry makes that rule necessary.

**Simplicity.** The earlier [two-path argument](../Fields/axes-proof.md) needed a partially entangled source and harmonic analysis. Three paths and a single phase adjustment make the reason for additivity much easier to see. We still assume the pair geometry, the meaning of the remote labels, sharp endpoints, ordinary probabilities and a symmetry of the receiver. The test does not establish any of them automatically.

**Physical distinction.** None for the surviving probability law. Time evolution can set the relative phase. A boundary that records additional phase information could change the symmetry assumption. To use holography as an explanation we need to state what information actually reaches the detector and how it enters the response. A shorter spacetime route, a universal amount of action and the production of one lasting record remain open.

The next experiment asks whether the symmetry can be reduced to specific, independently testable operations on the unobserved paths.
