# 57C · One splitter and one lamp

[Proof](oneattenuator-proof.md) · [Checks](oneattenuator-check.md) · [Literature and protocol](oneattenuator-protocol.md)

We can simplify the [sixteen-copy comparison](averagepulse.md). Send a single pulse with mean photon number two. Choose an angle independently after preparation and turn the phase of the whole wave by that angle. Pass one eighth of the intensity through a splitter. Keep the other input in vacuum and place an ordinary on/off counter on the transmitted output. Interleave blanks.

~~~text
pulse or blank ── random phase ── splitter ── one lamp
                                     ↑
                                  vacuum
~~~

The output has mean signal photon number one quarter. For a counter with 80% efficiency and a 1% chance of firing on a blank, ordinary coherent counting gives

$$
 1-0.99\,e^{-0.8/4}=18.95\%.
$$

What if the detector sees only a classical pair of sine and cosine coefficients? Give the **input pulse any probability distribution**, including occasional large spikes. Require only an upper bound on its mean squared length. Use the same passive splitter rule with independent Gaussian blank fluctuations.

| What happens before the splitter | Upper bound on the pulse click probability |
|---|---:|
| A hidden fair choice between the two signs | 13.43% |
| A hidden uniform phase over the full circle | **11.09%** |
| Uniform phase with the specified calibration allowances | **13.31%** |

These are ceilings, so a better calculation might lower them. They are not measured rates.

![Less transmission makes the blank in the unused input more important. More accessible modes can weaken the comparison.](oneattenuator.png)

**Why turning the phase helps.** A fixed wave would push the observation in one direction. Turning the wave spreads that push around a circle. The reader can look for an unusually large radius. The splitter has also added noise from its empty input. These two facts limit how much a rare flash on blank can become a frequent flash on pulse trials.

We assumed that the phase turn reaches every informative coordinate, that the counter cannot learn the chosen angle elsewhere, and that the blank input is an independent classical Gaussian. A single unmonitored route around the splitter can invalidate that argument. In the quantum description the two quadratures are different measurement choices. A photon counter need not read a preexisting pair of numbers.

The shorter calculation of ordinary coherent counting wins on simplicity. A classical meter supplied directly with the signal intensity and an assumed Poisson emission rule also predicts the usual rate. A violation would exclude this particular noisy-wave interpretation. It would not establish a new law of light.
