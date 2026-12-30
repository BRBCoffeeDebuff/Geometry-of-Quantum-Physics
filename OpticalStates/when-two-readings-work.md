# When do two readings tell the whole story?

[Research plan](../RESEARCH_PLAN.md) · [Earlier guide](what-crosses-the-cut.md) · [One signal](one-signal.md) · [Reproduction](#reproduction)

**Two readings can describe how phase moves through a device. A later switch can make a third, hidden fact matter.** The example below seemed to require a new kind of geometry until we found an ordinary quantum implementation with one extra bit of memory.

## A test with a surprise

Send a wave through ten stations. Each station can turn the relative phase of two paths by a multiple of 30 degrees. At the end, combine the paths and subtract the output powers. Repeat with the last setting turned another quarter cycle. For a balanced input those two mean readings are the cosine and sine of the accumulated angle.

If every link needs only two real coordinates and ordinary mixing, it is possible to reconstruct the entire response from 582 carefully chosen mean readings. The [calculation](tworeadings.md) includes a lower bound on that count for reconstructing all nearby response tables. It allows the state space to have straight sides. On a twelve-position dial, the measured data constrain its outline to within about 3.53% of a circle in these coordinates.

Now let just two adjacent stations share one extra number. The first can tell the second that a turn happened. The second uses this information to reverse a component only when it also turns. Every one of the 582 readings can agree. One held-out reading changes from **+0.966 to −0.966**.

![Two coordinates pin down the shape closely. A third can hide a reversal.](tworeadings.png)

You can test this particular hidden record much more cheaply than reconstructing the full device.

| What you ask | What the calculation gives | Required premise |
|---|---|---|
| [Can we see a rotating plane in one average?](fringeplane.md) | At the ideal score the tested operations must rotate two directions at every link. | A full round state space, independent controls and affine operations |
| [Can four preparations and three readers expose the extra coordinate?](localvolume.md) | The constructed table exceeds even a round ball's volume limit. | The whole carrier is described by the assumed state space. |
| [Could a larger quantum device do it?](paritymark.md) | Yes. Four levels suffice and three cannot reproduce the example. | One transmitted system without entanglement assistance or another input-dependent signal |
| [Must a copy remember the turn?](turnprogram.md) | With an unknown qubit and exact responses, the input and the turn are both recoverable. | A trusted source sends no label telling the switch which state it received. |

## What the boundary tells us

The simple quantum copy has two parts. A two-level system carries the wave. A second two-valued record remembers whether the first station turned. A controlled rotation then gives the requested output, after which the apparatus can discard that record. Under the trusted-input premise any exact quantum copy must allow recovery of the same information, even if it stores the two parts together.

The [shortest exact check](turnprogram-proof.md#smallest-exact-comparison-among-these-readers) asks two binary questions on different trials. The angle between their effective directions is 90 degrees for one history and 120 degrees for the other. A single quantum carrier answering both questions exactly has to keep the two histories distinguishable. The noisy version uses four questions and the [calibration budget](turnprogram-check.md) is demanding.

A boundary in this argument is a place where we specify **everything the next operation can use**. The need for that information is a precise constraint on a proposed holographic description. It does not establish a physical extra dimension. A surface that reproduces all the readings we thought to ask can still miss a history a new reader can see.

## End-to-end assessment

The shortest conventional calculation adds the angles, rotates two amplitudes and squares them. The geometric approach helps explain **which memory that calculation is using**. For predicting the ordinary ten-station experiment its derivation is longer. It did expose an exact failure of an incomplete description and a test that detects the failure.

The constructed switch is hypothetical. No experimental evidence here departs from conventional quantum mechanics. We still import a preparation, a state space or dimension premise, and a measurement rule. The [minimum over a time history](what-the-switch-keeps.md) measures a frequency displacement under specific conditions. It does not choose a unique observed outcome or fix the quantity of action in it. The next question is what resetting an actual memory costs, keeping information, energy and action separate.

## Reproduction

The [research record](README.md) contains each proof, prior-work screen, protocol, numerical controls and data. Starting from local commit 112737d92d2a466bfd113c62602e814d3f452371, Notes 54A–54E generated 18 tables and five figures. From the repository root, under the [pinned environment](README.md#replay), replay in a temporary directory.

~~~sh
python3 -B OpticalStates/verify_turnmemory.py
~~~

All outputs reproduced byte for byte. The preceding [six studies](what-crosses-the-cut.md#replay) add 19 tables and six figures.
