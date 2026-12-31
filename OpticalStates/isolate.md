# 36Y · Why waiting a quarter period gives the wrong wave

[Guide](route.md) · [Mathematical argument](isolate-proof.md) · [Apparatus and checks](isolate-check.md) · [Prior work](isolate-protocol.md)

Imagine two knobs on one pure tone. One sets the cosine, the other the sine. We want a device that doubles the first knob, halves the second and leaves every other tone alone. This is the stretch that the [optical reconstruction](echo.md) uses.

Try varying the speed at which a recording plays. Even a pure tone picks up other frequencies. There is a simple obstruction. The two components of a tone played on a different clock still draw a circle when plotted against each other. The target draws an ellipse. No number of successive clock changes gets around this.

**There is a way to approach the ellipse.** Change the speed twice per period. Give every frequency a quarter turn in phase, reverse the clock deformation, then undo the turn. Split the forward change equally around the other operations. At leading order the unwanted mixing between frequencies cancels. The two changes stretch the fundamental in the same direction. Repeat with smaller steps. The [proof](isolate-proof.md) bounds the error on arbitrary waveforms, even those containing very high frequencies.

Why insist on a separate phase control? A quarter of one period is three quarters of the period of the third harmonic. Waiting turns that harmonic the wrong way.

![At eight cycles the common turn brings the fundamental to 1.999 and the third harmonic close to zero. The delay leaves the third harmonic near minus 0.706. Symmetric repetition reduces the overall error much faster.](isolate.png)

In a simulation of eight cycles the cosine reaches **1.99935**, the sine **0.50016** in a separate run. Waiting instead leaves the cosine at **1.26660**. A [proposed test](isolate-check.md) reads the returned tone against a reference. No laboratory result is claimed.

Ordinary wave analysis gives the same result by resolving a change of speed into frequency components. In standard quantum optics an ideal single-mode squeezer already has the desired two gains. The clock argument explains how a smooth operation on a time history together with a common phase turn can generate that particular waveform transformation. It adds an externally powered control, two phase operations per cycle and an ideal limit. A physical filter must deal with bandwidth, memory and noise. The smoothest filling of a wave history [sets a distance](clock.md). It cannot guarantee that a device acting on the history preserves the fluctuations or the measured statistics of unknown signals.
