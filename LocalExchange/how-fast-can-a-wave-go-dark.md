# How fast can a wave go dark?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-the-clock-gives-away.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine three meters displaying shares that add to one. Draw their readings as a point in a triangle. The closer the point is to an edge, the smaller the corresponding reading. Now ask a physical question. **If the point reaches the edge, has a wave actually gone dark?**

![Straight and curved paths of the same initial shares can give exactly the same statistics of an edge crossing.](outward.png)

## A useful picture and a failed identification

Place a pin at the three input weights. Draw a second point uniformly inside the triangle. Move it directly away from the pin until the first share reaches zero. Label the trial by that edge. The chance for each label equals the corresponding input weight. This geometry of the known selector has [earlier sources](outward-protocol.md).

We found a simple reason to try that motion. If combining entries of the input and the starting point has to combine their instantaneous velocities the same way, expansion away from the pin is the only continuous outward rule up to speed. Among smooth autonomous motions with the same joint location and time of exit, the straight flow [minimizes the mean integrated squared speed](outward.md) of the displayed shares. A curved competitor matches **all** contact statistics, but changes the result on about one in six matched starts in our 60/30/10 simulation. The contact data cannot establish the path.

A wave has amplitudes. Their squares give the readings. Reaching zero intensity at constant rate forces the amplitude to move infinitely fast. Even the weaker requirement of finite mean integrated squared wave speed [fails for the old occupation law](emptyface.md). A balance reaching zero and a wave reaching zero are physically different proposals.

## What time and distance do explain

Measure time in units such that the normalized wave can turn at most one radian per unit time, ignoring any common phase. A component carrying half the intensity needs at least $\pi/4$ time to go dark. This distance is an angle between possible wave states.

A further requirement concerns a quantum measurement of one unknown input. Suppose the eventual label has exactly the probabilities of a sharp basis measurement, and the time is also a valid reading of that same instrument. Suppose the named component of a uniformly prepared residual wave actually reaches zero by the recorded time. For $m$ components our [sharp bound](fastface.md) gives

$$
 \Pr(\text{finished by }s)\le 1-\cos^{2(m-1)}s,\qquad 0\le s\le\pi/2 .
$$

The bound can be reached for every deadline at once. Two constructions explain what is being assumed.

| Construction | What works | What it requires or gives away |
|---|---|---|
| [Plan a shortest arc](fastface.md) | The right label, fastest common clock and a compatible distribution for the whole contact point. | The planner already knows the winner and the phases. |
| [Give every eligible mode its own dark time](allzeros.md) | One rotation meets all those times without first sorting the scores. | The controller knows the phases and the gains. A later probe of the remaining wave can reveal too much. |

The [two-sided pointer](twosides.md) explains why merely making an ordinary sign amplifier smoother is insufficient. A smooth encoding that passes the clock test can cost extreme precision. The easier binary escape uses a finish line measured from the input-dependent balance point.

## The smallest decisive failure

Give the observer the first label and ask one later yes-or-no question about the remaining wave. No clock. No display of the individual powers. Two different randomized procedures prepare the **same mixed quantum state**. Any fixed quantum instrument must give the same joint frequencies.

For the rotation with all the dark times, the simulations give **3.76% versus 7.51%** for “label 1 and yes.” A [proof using the remaining angle](aftermark.md) gives a positive gap for any path meeting the same scheduled-zero promises with the stated calibrated probe. The difference invalidates this proposal for a readable output of a single-excitation measurement. A wave emulator with the input program supplied separately can produce it.

## End-to-end assessment

* **Geometry.** Keep the conditional speed bound. The first-contact picture and the [time-history surface](../ActionScale/boundary-proof.md) describe different spaces. One concerns possible detector shares. The other computes a continuous action from wave data using a minimum over extensions of a boundary history. No physical extra time direction or shortcut through space has been inferred.
* **Simplicity.** The geometric argument is short for the speed bound. For the joint allowed record, measuring a basis label and sampling an independent delay is simpler than programming the residual motion. The boundary description does not explain the controller.
* **Physical prediction.** No experimental departure from quantum mechanics. Keeping the visible label and clock while concealing the remaining motion gives no explanation of how a detector actually writes one durable mark of a fixed amount. The source scale, irreversible record, matter and spacetime dynamics remain open.

The next physical problem is the contact itself. Identify a local interaction and a source of stored energy. Follow what a later observer can actually recover, including marks, misses and any outgoing modes. Do not add an unobserved programmed controller just to retain the geometric picture.
