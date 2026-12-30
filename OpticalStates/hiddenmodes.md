# 55B · The photon a meter misses

[Proof](hiddenmodes-proof.md) · [Checks](hiddenmodes-check.md) · [Literature and protocol](hiddenmodes-protocol.md)

Send two photons into the splitter, one horizontally polarized and one vertically polarized. Let each meter see only horizontal light. The lamps report exactly one every time. They even go dark when the source is off.

Rotate the polarization by a private random amount, sampling all polarization transformations. With one common rotation before splitting, there is a one-third chance each of zero, one or two visible photons. A single visible photon always produces one report. Two produce one report only when they land at the same site, with probability one third. So the single-report rate falls to **4/9**. With separate random rotations at the three sites it falls to **5/9**.

![One visible polarization hides multiple photons. Common and separate rotations lead to different distributions of silent, single and double reports.](hiddenmodes.png)

Either arrangement restores the [55A guarantee](blindtriple.md) when used with the specified phase randomization. It works even if the light and the apparatus started with shared information. The crucial protection is that, after mixing, the apparatus can use the local number but cannot identify a particular photon by its old label.

For two polarizations, if at most two photons enter, a menu of 54 local transformations per selected site is sufficient. Each site draws one setting per launch. This menu has no such exact averaging guarantee on arbitrarily bright pulses. Any uncontrolled polarization, timing mode or other bypass still matters. All this certifies a number in a quantum model of a specified optical input. It leaves the origin of the number law open.
