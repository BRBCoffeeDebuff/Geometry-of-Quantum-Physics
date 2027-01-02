# When can one station know?

[One pulse](../ONE_PULSE.md) · [Previous guide](which-wave-reached-the-detector.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine sending light through sixteen paths, arranged so one new path reaches your desk each second. You can keep the light that arrived earlier. There are two possible patterns. In one they all agree in phase. In the other the last eight are reversed.

You have eight seconds. **Can any instrument on your desk tell the two patterns apart?**

![The first eight ports carry evidence for light but none for the late sign change. Throwing away trials without an arrival exaggerates the evidence.](oneplace.png)

No. Every part that has reached you is identical in the two cases. After nine seconds you can begin to see a relative phase. At sixteen the two complete input patterns are perpendicular. Loss and background can still prevent a certain answer. The [calculation](oneplace.md) uses the lengths and overlap of the two patterns restricted to the ports already available. It applies to calibrated optical channels. It assumes no other message gives away the preparation.

## A decision changes what remains

Suppose your first task is easier. At eight seconds report whether there was light or only the warm background. At sixteen seconds try to do better on the same pulse. Or ask which phase pattern was sent.

The table gives the largest possible difference in alarm probability between the two preparations being compared. Transmission is 60% and each returned mode carries .25 background photons on average. Each column is optimized separately.

| What the station did halfway through | Early light contrast | Final light contrast | Final phase contrast |
|---|---:|---:|---:|
| Waited without extracting information | 0 | .38400 | .40000 |
| Kept the best early yes or no answer, with ideal memory | .19200 | .30829 | .10956 |
| Counted exactly how many photons were in the early matched mode | .19200 | .30720 | 0 |

The early answer says whether a particular wave component was empty. After the answer is recorded the two alternatives can no longer interfere in later statistics. Keeping only that one bit can preserve some interference **within** the occupied alternative. The [proof and finite tests](earlyink.md) also bound the cost when the early answer is slightly below the best possible. With no background an early count can preserve the best final light test, but it still destroys the final phase test.

## What if the receivers stay apart?

They can compare signed local readings later if they share calibrated reference beams. In the [simplest working receiver](threemessages.md), each site mixes its signal with a little reference light and sends one of three messages. Send plus or minus for a lone photon on the corresponding output and zero otherwise. Add the signs, square their sum and compare it with how many signs there were. Agreement among signs is evidence for a coherent wave. Every trial contributes, even if all messages are zero.

For a known uniform wave versus a random site with equal intensities, the mean reference supply needed to retain a nonvanishing contrast scales like **one plus the expected total background count** at bounded noise per mode. The [lower bound on the required supply](occupiedrefs.md) even allows entangled references. Ordinary finite coherent beams achieve this order. The cost is in available photons. How much is consumed or can be reused is a different question.

## What if neighboring light paths can meet?

On a line, four parallel layers of neighboring beam splitters can gather at most eight sites into one output. [Gathering consecutive groups](depthrows.md) gives the best complete count record at that depth. A later observer can statistically simulate any other permitted design's count record by randomly permuting it. [Continuous coupling](reachcost.md) gives a related bound using the mean squared distance of wave propagation. More time to mix means fewer independent groups, so less reference light may suffice. Sending the reports to one desk still takes time.

## What this says about the larger idea

A long wave can contain one pattern. The angle between **available** patterns tells us what one observer can distinguish. This is a useful role for geometry. The [earlier boundary construction](../ActionScale/README.md) also turns a distance between time histories into a problem on a surface. Neither construction supplies a physical shortcut or evidence for an extra time direction.

The argument uses quantum states, propagation speeds, thermal noise and a rule for detectors. Counting photons already supplies a quantum of action. We have explained several limits on reading a supplied photon. We still need an independent origin for a fixed action unit and one lasting outcome. No departure from conventional quantum optics was found. The next narrower question concerns the best compromise if the first answer need only be partly informative.
