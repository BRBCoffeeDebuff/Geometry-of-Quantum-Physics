# 56S · What if the surface carries a number saying how bright the pulse is?

[Proof](writtenpower-proof.md) · [Checks](writtenpower-check.md) · [Literature and protocol](writtenpower-protocol.md)

The [previous failure](extralight.md) concerned a surface that simply followed the wave. Now give the source an extra way to write into the interior. It can use any nonlinear function of the pulse. The reader sees that writing through the usual Gaussian fluctuations.

There is a cheap trick. Add a bump of fixed shape. Adjust its height until ordinary noise pushes a pointer over a threshold exactly as often as the desired photon counter should click. The reader can ignore the wave. This works for **every** pulse shape and power for one specified counter with a nonzero background.

At one quarter of the calibrated action unit, 80% efficiency and 1% background, the bump needs a total two-sided surface cost **3.092 times** the harmonic minimum. The best linear writing that works over the full response curve for even one optical mode costs 40 times the minimum. In two real coordinates, if only that one power needs to work, using the edge as well can lower the nonlinear factor to 2.878.

![The best cost at fixed power increases toward a finite limit with more directions. One nonlinear bump attains the limit at all powers.](writtenpower.png)

## Why one number eventually does as well as the whole wave

Hide a weak signal in a randomly chosen coordinate and reverse its sign at random. As the number of possible coordinates grows, the reader has trouble telling which tiny part of the noise cloud contains the pulse. An extra bump at one known spot is then much more useful. The [proof](writtenpower-proof.md) bounds the information available even if the source chooses a different hidden shape on every input.

**This construction fails as an explanation.** It asks the source to know the response of the counter and to write the corresponding threshold shift. Any other specified response above background could be encoded by the same device. The construction gives no reason for the exponential response, the action scale or a permanent record. It also fails at exactly zero background. A more demanding test is to choose the detector setting after the source has finished writing.
