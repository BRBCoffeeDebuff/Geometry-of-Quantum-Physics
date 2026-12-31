# Three pictures for a first reading

## 1 · A clock hand for one wave

Write a fixed-polarization field as $A\cos\omega t+B\sin\omega t$. With $t'=t+\phi/\omega$, the new coefficients are $(A\cos\phi-B\sin\phi,A\sin\phi+B\cos\phi)$. A quarter cycle gives $J(A,B)=(-B,A)$, twice gives minus the original pair, and four times returns it. A different sign convention reverses the drawn rotation consistently.

![Three phases and their combined intensities](quarter.png)

The arrow length squared is unchanged. The period-averaged field square is $(A^2+B^2)/2$. Rotating the time coordinate of both arms leaves their comparison unchanged. Physically delay just one arm against a stable reference and the bright output of a balanced recombiner receives $(1+\cos\phi)/2$ of total incident intensity. In complex notation this is simply $|1+e^{i\phi}|^2/4$. Both accounts use two real coefficients per arm and the same linear combination and square-law detection. After matching intensities only the relative angle is needed. Random relative phase washes out the fringe. The arrow lives in coefficient space, even when the electric field always points along a fixed physical line. Sharing $J$ leaves the angles independent.

## 2 · One chord, three measurements

On the unit Bloch sphere draw from $-n_i$ to input $x$. Set the weight to squared chord length divided by $2M$ for $M$ unit directions summing to zero. Expanding the square gives $(1+x\cdot n_i)/M$. This is a picture of the given weights. The instruction to use squared lengths is a premise.

![Binary, trine and conditional singlet chords](chords.png)

* Binary. At 60° the highlighted squared distance is 3, so the probability is $3/4$.
* Aligned trine. The three squared lengths are 4, 1, 1. The highlighted result gets $4/6=2/3$. Choosing the nearest **port direction** instead gives 1 because the input is exactly on that port. No random competition has been defined by that nearest-endpoint instruction.
* Conditional singlet. Supply Bob's conditional vector $-Aa$ after Alice obtains $A=\pm1$ at axis $a$. Use $n=Ab$ for matching her sign. The answer is $\|a-b\|^2/4=(1-a\cdot b)/2$, hence $1/4$ at 60°. The conditional vector came from singlet preparation and projection. The chord has no rule for producing it.

Conventional calculation: $\rho=(I+x\cdot\sigma)/2$, $E_i=(I+n_i\cdot\sigma)/M$ give $\mathrm{tr}(\rho E_i)=(1+x\cdot n_i)/M$. The singlet density $(I\otimes I-\sum_j\sigma_j\otimes\sigma_j)/4$ gives joint probability $(1-AB\,a\cdot b)/4$ on tracing against two binary effects. The conditional result follows by dividing by $1/2$. Both pictures need two real coordinates per pure direction and the setting geometry, no fitted constants. The trace rule also covers mixed inputs. At $x=0$ the literal chord weights sum to only $1/2$.

## 3 · A tie under a magnifying glass

At $X=.70$ with 70/30 gains the two pitches coincide. Predict what each meter will read. Is knowing that the two outputs agree enough to set their values?

![Four time scales of the two-port sweep](tie.png)

Each port gets **half of what left**. At $T=1$ that means .01971 of the initial action per port. At 32 it means .49650. At 2048 the average over all shares is .69995 in port 1, even though near the crossing almost half still goes to each. The horizontal scales differ. At 32 additional intervals near the extremes pass the cap. The four [numerical crossings](crossings.csv) occur near .08863, .52027, .85021 and .94715. The middle two alone miss about 14 percentage points of capped inputs. The interval proof in [Note 13](deposits.md) includes possible islands without assuming that the curves are monotone.

The shortest standard wave calculation uses $U=\mathcal T\exp[-iT\int h(s)ds]$ and $q_j=|U_{j0}|^2$. At the tie only the bright sum couples. Equal branch amplitudes and unit norm give $q_i=(1-q_0)/2$. In a quantum single-particle experiment these are probabilities. In the specified classical rotor implementation they are normalized action changes. Only a continuous meter or a calibrated average can compare fractions directly. A star with unequal links need not split evenly.

## Complexity ledger

Count independent real inputs and rules for matched targets. Numerical constants are prescribed, with no fitted parameters in the calculations.

Target | State and calibration | Independent structure | Outputs and limits
---|---|---|---
Interference | Two real coefficients per arm, one calibrated relative phase after balancing | Two common rules, superposition and square-law power | Arm powers and one independent output fraction. Real rotation makes phase easy to see.
Three analyzer examples | Two real coordinates per pure direction, binary relative angle or specified trine, singlet source for the pair | Direction-to-weight rule plus singlet preparation and conditioning. Standard trace rule uses effects and the same preparation. | $M-1$ independent probabilities per setting. Standard rule extends to mixed states.
Binary rates only | One supplied gain split | Ordinary probability prediction already specified. Hidden selection adds a residual law and an ordering rule. | One independent frequency. No gain in predictive coverage for rates.
Binary wave sweep | Three complex column coordinates, four real after norm and overall phase. One extra random $X$, one split, duration, frequency unit, endpoints, peak link and pulse shape. $N$ sets absolute scale. | Residual law, frequency map, pulse and linear evolution. Standard matched drive has the same column equation once programmed. | Two independent fractions at the turn. The threshold tail is a useful device test.
Binary reservoirs and reset | Two length-three complex rows (12 real coordinates before constraints), three rotor angle/action pairs, two offsets, equal free frequency and calibrated actions | Add canonical torque and the chosen reset. Initial rows restricted to a common column. | Two deposits, source balance, one return fraction and full fidelity, related by the equations. Neither universal spacing nor counts.
Timing | Add $\tau_0,\kappa$, physical mode count and independently characterized response kernels | Additional affine clock and live-window law | Full timestamp and miss predictions only under these assumptions.

The easiest useful improvement is conceptual. The two-link path through the center explains how the taper controls resolving power. For predicting standard measurement probabilities the extra residual and sweep machinery costs more. All these geometries are in state or control space. They provide no evidence of a new spacetime direction or a shortcut for light.
