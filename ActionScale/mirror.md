# 33C · The missing information is which end belongs to which beginning

[Research record](README.md) · [Prior work and fixed tests](mirror-protocol.md) · [Proof](mirror-proof.md)

Suppose you can see two floors of a building, with two doors on each. You know how often people leave each floor. Can you tell which doors are connected? Change the temperature and the pattern of traffic changes. If you still see only the totals, you can miss a crossing of the routes entirely.

**Even perfect upward and downward rate curves at every temperature can miss the energy transferred on every event.** This is an inverse problem. Ordinary isolated quantum mechanics supplies additional information through the Hamiltonian that both generates time evolution and measures energy. The question here is whether one thermal line alone could have supplied that link.

![Straight arrows transfer one unit each. Crossed arrows transfer half or one and a half units. Interference exposes the crossing.](mirror.png)

## Four states, two maps

Let two states share the same low clock reading and two share the high reading. The low energies are 0 and .5. The high energies are 1 and 1.5. A probe connects each low state to one high state with equal strength, and the reverse probe goes back along each link.

* The straight connections carry **one** unit every time.
* The crossed connections carry **.5 or 1.5** units. No event carries one.

A thermal population weights energy $E$ by $e^{-\beta E}$. Moving the entire list of lower energies up by one gives the list of upper energies. Their total populations are therefore always in the ratio $e^{-\beta}$. Switching the two destinations changes neither total. It changes all the individual transfers.

At inverse temperature $\log 4$, the [two rates](mirror-check.csv) are .8 and .2 in both devices. On the crossed upward transitions the lower starting state is twice as likely. The mean transfer is $(2\times1.5+.5)/3=7/6$. That one extra mean already distinguishes the devices.

## A second copy makes a geometry of the difference

There is a state used in holography called the **thermofield double**. It is a coherent superposition of matching pairs of states. Each side by itself looks thermal. Bring together two possible ways to change it, raising a state on the left or reversing the corresponding link on the right with the required phase convention. Adjust the two incoming amplitudes once for a one-unit transition.

For matching transfers the two final waves coincide and one exit is dark. Wrong gaps make the waves point in different directions. The amount left at the dark exit is a squared distance. In the crossed example it is **.9151% per attempt**, with 68% of attempts leaving by the failure channel and the rest by the bright channel. This use of the two-copy geometry needs no black hole or new spacetime coordinate.

The [simulated instrument](mirror-test.csv) saw 559 dark reports in 65,536 crossed attempts and zero for straight connections. Under the frozen .001 absolute error allowance the decision starts at 263. A phase error of .3 radians alone gave 497 reports even with straight connections. Lost contrast also gave a false signal. Verify the source, gates, phase, and contrast before using this result. The [technical note](mirror-proof.md) describes the full record and the error calculation.

## Which test should we keep?

For an instrument that can measure energy, use the simpler test. At a known temperature compare the two reciprocal rates and independently measure the **mean** mechanical change on upward events. Ordinary averaging of exponentials proves that agreement with the proposed step in both measurements forces every active gap to equal that step. Even this argument needs a common thermal preparation and truly reciprocal coupling. A detector calibrated to report one by design cannot supply the independent measurement.

The geometry earns a place because it makes the missing pairing visible and gives an alternative null measurement when a suitable processor is available. It adds a coherent purification, a second copy, a transposed gate and an interferometer. That is a worse bargain for a simple calorimeter.

The crossed map is a possible controlled four-level experiment with a separate clock label. An external control can exchange the missing energy. It would **not** be an isolated sharp line of the same mechanical Hamiltonian in conventional quantum mechanics. We have found a measurement ambiguity, with no evidence for a violation of the Planck relation.

[Replay](README.md#replay) · [Code](mirror.py) · [Temperature curves](mirror-data.csv) · [Figure code](mirror_plot.py)
