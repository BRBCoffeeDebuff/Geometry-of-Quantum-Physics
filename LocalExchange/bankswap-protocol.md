# 67Z · Can two fixed receivers use stored energy to imitate independent photon records?

31 December 2026 UTC · [Source f3b863eb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f3b863eb50cb4606c6e480af6d34110b921d810d) · [Plan](../RESEARCH_PLAN.md)

## Failure to investigate and literature

The missing-switch check in [67Y](rayshare.md) suggests a counterexample. With a half unit stored at just one of two receivers, a uniformly chosen input aimed at that receiver in one of two unbiased bases might pay a unit every time and maintain a hidden random store. Compare physical swapping and relabeling. Seek the sharp efficiency for an arbitrary finite list of distinct binary bases with fixed assignments and fair single-photon output. Test the guessed upper boundary $2/m$ for $m\ge2$ by randomly serving two settings at a time. Allow a finite store depending on the apparatus. Do not assume the smallest capacity.

* [Barrett et al., §V](https://arxiv.org/pdf/quant-ph/0205016#page=7), [PRA](https://doi.org/10.1103/PhysRevA.66.042111), analyze two-sided memory in Bell statistics. [Jin et al., §4.3](https://arxiv.org/pdf/1005.0906#page=8), [JPSJ](https://doi.org/10.1143/JPSJ.79.074401), use a memory and a threshold in an event-based detector. [Brida et al., pp. 2–3](https://arxiv.org/pdf/1303.5281#page=2), [JPSJ](https://doi.org/10.7566/JPSJ.82.034004), test an event-based model with rapid random phase changes. These precedents make memory and switching essential controls. Their particle and learning mechanisms differ from tracking a local energy supply.
* [Classical detector records, sections on loss of independence and stored readiness](https://arivero.github.io/navstokgap/notes/local-detector-coincidences.html), online research notes, explicitly discuss shared preparation, thresholds and costs. [67V](twolamps-protocol.md) and [67Y](rayshare-protocol.md) record the closest guessed-setting and pure-state counting results, including steering efficiency $1/m$. We seek an exact independent **sequence** with current settings unknown before commitment, local payments funded throughout, no usable energy transfer after the switch, and arbitrary earlier information at the source. A shared store location and information returned from previous gates are allowed. Search limits include different names for storage and access to indexed work. No claim of priority.

## Checks fixed before extending the argument

Prepare photons in $I/2$, record every setting, heat by receiver, and total discarded energy but no observation of stored energy by receiver. No waste on full payments and exactly unit waste on blank launches. Compare fixed labels with a physical swap chosen independently after commitment. Allow a common random program and discard on unused settings. Verify normalization, local balance at every step, the conditional hidden distribution, single-launch ensemble coherence and arbitrary finite sequences. Check two real bases at 45 degrees and a nontrivial complex pair, then three, four and five bases and bin thinning. The target has independent letters A, B, blank with probabilities $\eta/2,\eta/2,1-\eta$.

Enumerate short records independently by forward field propagation and check all hidden-state transitions for small examples to $10^{-9}$. Compare simulated frequencies, including repeated and blank events, over 100,000 or more independent trajectories with seed 67026. Require agreement within five sampling errors. Try physical random swaps with the same unadapted input policy, clearing the stores, and revealing their location. Predict at least one effect analytically before simulation. Use a separate rejection rule for the explicit mechanism and a universal bound only if proved. Keep the [67X](aiming.md) design as the primary practical comparison for the routed class.

## Specific predictions before computing

Use the balanced two-setting pair. Both lamps pay one whenever their locally available sum reaches one. The source aims at the lamp holding .5, guessing the current basis fairly. In a matched basis, physical swapping heats the other lamp and leaves the store in place. In a mismatched basis it heats the prepared lamp and flips the store. Therefore after a swapped gate, the location of the remaining .5 is always **opposite** to the paid lamp. A following unswapped gate must heat that opposite lamp. Mere software relabeling preserves independence. Clearing the initial reserve without changing the prepared aim should leave half the first gates blank.

Use 128 consecutive nonoverlapping pairs, two independently fair swap choices per pair, retain every pair. Count a physical swap then no swap with the same single withdrawal twice. Predict zero ideally for this rule, $1/8$ for perfect independent photons. Conditional on at most .001 probability per pair of a false success in the specified wave mechanism, reject at four or more. For photons allow .95 independent absorption, probability .998 of a single photon per gate and at most .001 absolute loss per pair of otherwise valid successes. Require .001 false and .05 miss. This is a specification test of one response mechanism. Check its performance separately from the universal theorem.

## Search log

~~~text
single photon classical detector model local energy storage half photon hidden variable exact simulate beam splitter two measurement settings accumulation threshold energy detector classical adaptive memory
"single photons" beam splitter "memory" event based simulation learning detector interference switching settings memory De Raedt finite energy
site:arxiv.org classical wave local detector storage loophole energy accumulation threshold beam splitter single photon simulation conservation stochastic polarization
site:arxiv.org "memory loophole" switching settings threshold detector efficiency classical hidden variable conservation energy local detector
site:arxiv.org conditional invariant distribution hidden markov output i.i.d. weak lumpability stationary deterministic emission hidden state mixed states unifilar
site:arxiv.org shared randomness classical detection loophole guess two settings loss threshold 2/m steering simulation prepare and measure qubit
photon accumulator passive energy conservation single-photon 50/50 divider hidden state detector memory threshold Khrennikov optical power Bell pulse detection loophole
site:arxiv.org classical simulation optics single qubit measurement memory polarization detector finite battery energy measurements passive heralded simulation Born rule
site:arxiv.org classical detection energy reservoir hidden bit Bell efficiency two receivers switched measurement detectors single photon heat accumulation Khrennikov threshold signal detection
site:arxiv.org randomly switched phase test event based corpuscular model experimentally single photon detector Jin De Raedt learning memory
site:arxiv.org "hidden Markov" IID processes word probability products matrices invariant distribution independence observed sequence memory hidden states simulation quantum
site:arxiv.org sequential simulation "detector" efficiency guess one of two measurement settings local hidden states detection loophole shared randomness entangled measurement guessing protocols
~~~
