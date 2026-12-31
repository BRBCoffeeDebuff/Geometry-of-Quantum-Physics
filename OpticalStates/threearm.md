# 43T · Three paths can test an unlimited set of harmonics

[Proof](threearm-proof.md) · [Data and proposed test](threearm-check.md) · [Prior work](threearm-protocol.md)

The [two-basis test](twomix.md) seemed to demand a receiver that could identify arbitrarily large integer shifts. Here is a simpler question for the instrument. Did anything appear at a port designed to stay dark?

Make three coherent preparations. Choose two phase increments at random, one per input component. From a random initial phase, take zero steps in the first path, one step in the second, and two in the third. Recombine them so either of the two expected phase patterns cancels. Measure one output and repeat with fresh settings.

**For two components the average monitored probability is exactly a quarter of the total unwanted weight.** A large unwanted shift counts just as much as a small one. With the two fixed input bases of 43S this means the squared error of the best linear description is at most sixteen times the monitored probability. We can test a large family of possibilities without identifying the individual shifts.

![A fixed choice of increments misses certain high harmonics while fresh random phases expose them.](threearm.png)

Consider 4,097 steps on one dial and −4,096 on the other. On a clock divided into 64 marks these look exactly like one step and zero. With random increments, the ideal monitored probability is 25%. The numerical average was 24.9994%.

There is a cost. The comparison uses three phase-locked branches and a tunable combiner. It needs continuously varied settings for a guarantee covering arbitrary frequencies. A finite list of digital settings can hide large shifts. The instrument also uses more trials because it collects only a fraction of the possible signal. With many input components, splitting the dials randomly into two groups still exposes at least one sixteenth of the unwanted weight.

An ordinary interferometer gives the same fractions of output power. A dark port can test a model of the preparation. It cannot tell us why a single irreversible quantum record occurs.
