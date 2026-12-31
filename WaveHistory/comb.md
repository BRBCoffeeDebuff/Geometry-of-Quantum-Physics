# 27W · Can a surface tell when the first light arrived?

[Research record](README.md) · [Comparison fixed in advance](comb-protocol.md) · [Proof](comb-proof.md) · [Device and readout](comb-test.md)

Imagine listening to a room by sounding four steady notes, one at a time. A microphone registers how strongly each note comes back and how far the wave is through its cycle. Gently vary each note and measure how fast both readings change. Everything agrees with one echo after 40 picoseconds. Would the first part of a clap have to arrive then?

**It could arrive earlier.** Here is a version with light. Both exits are monitored. The two devices agree on all four tones, including the way each output wave changes with frequency. Yet one device sends an eighth of the energy out 40 picoseconds before the other. They can be distinguished with one extra tone.

![Two traces agree at four measured tones. A short pulse shows an earlier arrival. Between the first two tones the fields can have opposite signs.](comb.png)

## Try to reconstruct the pulse

Count time from the end of a common flight through the apparatus. Zero means the shortest allowed route. No signal arrives before it enters. A direct guide adds 40 ps. The other divides and rejoins the wave. Here are the signed wave amplitudes for a short input in the second device. Each entry is in quarters. The two exits are orthogonal, so square each amplitude before adding their energies.

| Extra time | Exit 1 | Exit 2 | Fraction of pulse energy |
|---:|---:|---:|---:|
| 0 ps | 1/4 | 1/4 | 1/8 |
| 40 ps | 1/4 | −1/4 | 1/8 |
| 80 ps | 3/4 | −1/4 | 5/8 |
| 120 ps | −1/4 | 1/4 | 1/8 |

For steady light the four arrivals overlap. At the chosen tones every extra 40 ps is a whole number of cycles after a calibrated reference phase is removed. Add down the columns. The first exit gives 1 and the second gives 0. Now multiply each row by its extra time before adding. The answers are 40 ps and 0. **Even the phase slope in the bright exit and the field slope in the dark one agree with a single 40 ps delay.** There is no phase to measure in a perfectly dark exit.

The energy-weighted mean arrival of a sharp pulse is **70 ps**. First arrival, local phase delay inferred from the slope and mean pulse time give three different answers. The network has no moving parts during the test.

## What would make a reconstruction convincing?

Suppose each section can add whole units of 10 ps. Independently certify that nothing can emerge more than 110 ps after the common flight. Then the same four complex measurements and slopes **force** the response of the direct guide in this model. At 120 ps the table above becomes possible. A [general counting rule](comb-proof.md) explains the boundary. With small calibration errors we can instead bound the *amount* that might arrive early. At 110 ps, one part in a thousand RMS error in each of two specified field measurements allows less than 0.0078% of the energy early. A sufficiently faint precursor could still exist.

An easier experiment identifies these two devices. Measure halfway between two original tones. Their first exits are equally bright but the waves now point opposite ways. Mix with the direct reference and the bright and dim detectors interchange. At a quarter step one device puts half its energy into exit 2, which stays dark in the other. [Predicted complete records](comb-counts.csv) include silent gates and simultaneous detections. These are calculations.

## What did the geometry buy?

The boundary records a sum of arrows. A complete time record under these assumptions determines the impulse response. A small collection of slices through the frequency response may miss its leading edge. The maximum allowed delay is extra physical information. Even a complete impulse response need not give the internal layout, since different paths of equal duration add before detection.

The shortest standard calculation is to add each delayed wave with its phase factor. Quantum optics uses exactly those amplitudes for a single excitation, or for the coherent light in the proposed measurement. This is the same calculation in different language. The geometric gain is a way to say precisely which missing measurements matter. It does not explain why one detector fires or pick a universal action scale. It limits a claim about inferring a minimum from a boundary recording. It says nothing about spacetime having another time direction.
