# 37R · One more wave shape can expose a false match

[Short argument](chain.md) · [Proof](orthogonal-proof.md) · [Instrument and numbers](orthogonal-check.md) · [Prior work](orthogonal-protocol.md)

We have a test for the light coming out of a device that announces a pulse. [Compare it with an ordinary wave at four phases and with silence](herald.md). The test relies on a strong assumption. All these comparisons must describe one and the same preparation in our proposed geometry.

**A meter can pass that test at every brightness and still be measuring the wrong thing.**

Imagine the pulse arrives along two paths with 70% of its action in one and 30% in the other. First use the correct combination of paths as the comparison wave. Now reverse one sign and exchange the strengths. This makes a second wave shape with zero overlap with the original. A known mixer can separate the shapes into two ports.

At our chosen brightness, a properly prepared pulse in the original shape passes the first comparison about 35.86% of the time after a flag. It can never pass a comparison with the second wave in this ideal example. A meter that responds only to the total and ignores the shape gives **35.86% for both**. It even gets the vacuum result right.

![The second mode exposes the unresolved comparison, with a finite test that can also miss the fault](orthogonal.png)

## Why this tests the geometry

In a drawing, an arrow of length at most one cannot have components of .9 along each of two perpendicular axes. Their squares already add to 1.62. The same idea works here. We can use the four phases on each shape and one shared blank to calculate the shortest arrow compatible with the nine responses.

For the meter that ignores shape, the minimum squared length is **1.376**. The allowed maximum is one. The calculation exposes an inconsistency even without knowing which actual state a source was supposed to deliver. It can be fooled in the other direction. Turn the probe strength up to 1.5 and the same faulty comparison now needs a squared length of only .967 on those nine probes.

The meter is an ordinary possible quantum measurement on the **comparison waves**. It does not describe a source of the claimed kind. An apparent violation is first a reason to check the receiver, the interpretation of the test and the isolation of the two devices.

## What is simplest to try?

For just these two alternatives, use the second shape at one phase. The planned comparison needs about 8,923 launches including failed attempts under its stated calibration assumptions. Testing a general geometric constraint is much more costly. A successful finite check cannot establish the rule for every waveform. No measurements have been made.
