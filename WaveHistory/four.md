# 27N · One arrow, four rulers

[Research record](README.md) · [Prior work](four-protocol.md) · [Design choice](four-choice.md) · [Proof](four-proof.md) · [Reproducible test](four-test.md)

Can a single light pulse carry two ordinary numbers, the sine and cosine of a wave with some amplitude, and reveal whichever combination we ask for? Here is a way to test that picture. Let the pulse arrive, then pick **one** of four rulers. Turn the ruler by 0, 45, 90 or 135 degrees. The reading is how far the arrow reaches along it.

![Four shadows, a score with two slopes and the quantum prediction under loss](four.png)

## Try it with a pencil

Draw an arrow. Imagine its four readings, ignoring their signs. **The two shorter lengths always add up to about 41.42% of the sum of the two longer ones.** This is exact with the factor $\sqrt2-1$. Rotate or resize the arrow and the ratio stays the same, except that the zero arrow has both sums zero.

This suggests a game. Give a reading of size one a full point. For smaller sizes score the size itself. For larger sizes take away 0.4142 points per extra unit and stop at zero. A change that helps the two shorter readings costs the longer readings at least as much once those longer readings have passed the peak. The best possible average is $1/\sqrt2$, about **0.7071**. Randomly changing the arrow cannot lift that ceiling.

In the drawing the lengths are 0.765, 0.765, 1.848 and 1.848 to three decimals. Each shorter one earns about 0.765 and each longer one about 0.649. The average reaches the limit. The geometry gives both the score and the example that attains it.

## Where light differs

Use a strong reference wave to read one component of the pulse. Calibrate the peak of the score to 1.5 times the root mean square vacuum reading. Prepare a mode that has one excitation with probability 95% after loss and otherwise has none. Ordinary quantum mechanics gives a mean of **0.7500**. Its prediction takes one Gaussian curve for vacuum and the same curve times the squared reading for one excitation. Average the score with these two weights.

The previous [three-direction test](three.md) was too close to call at the intended precision. With four directions, even after allowing the specified angle and reading errors, the classical ceiling is at most 0.7187 before invalid trials and sampling. A [simulation](four-test.md) with all 300,000 launches retained separated the models. Clipping a large reading at the score peak produced an even bigger false signal.

## What this teaches us about the time-space idea

Whatever path light follows, if its entire arrival can be replaced by one classical arrow and the apparatus reads linear shadows, this inequality applies. It allows any probability law for the arrow, including one prepared by a minimum over wave histories. The path calculation alone cannot change the answer.

The argument never rules out a state with more structure and a measurement that interacts with it. It relies on independent late choice and calibrated linear response. The drawing explains a restriction on ordinary waves. Quantum mechanics already supplies the target distribution. We still need to explain the state, the energy of one excitation and the production of a record. This is a proposed experiment with simulated data.
