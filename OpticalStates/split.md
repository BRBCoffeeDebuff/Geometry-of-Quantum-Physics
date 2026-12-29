# 37K · One meter or two?

[Follow the light](chain.md) · [Proof](split-proof.md) · [Proposed comparison](split-check.md) · [Prior results](split-protocol.md)

Send an ordinary wave to an energy meter. Then repeat with a half-silvered mirror and put a copy of the meter on each output. Add the two readings. Is there a way to tell, just from the totals, which experiment was done?

Check one feature of the totals. Give each total $Y$ a score $e^{-Y}$, with the energy unit set in advance. A blank scores one. Large readings score close to zero. Average the scores for each arrangement. Repeat for different phases and brightnesses.

**If the means of these scores agree throughout a neighborhood of weak waves, and the meter measures a sharp energy of that single oscillator, its energies must be equally spaced.** A single calibration sets the spacing. This is a mathematical statement about exact probabilities. The device must report zero on blank. Its independent copy must work the same way.

## Why dividing helps

An exponential turns a sum into a product. Cutting the intensity in half therefore turns one score average into the square of a weaker one. Repeat that reasoning, and only the first response to a very weak wave matters. The optical measurement rules and the quiet blank make that first response independent of the wave's phase. The whole curve is now fixed. Its successive terms give successive powers of the same score. Taking the logarithm turns those powers into equal energy steps.

![The alternative sharp meter changes under splitting. Several noisy meters keep exactly the same score before and after the split.](split.png)

The [previous counterexample](forms.md) got the right average energy on every ordinary wave. At unit amplitude and phase zero the new average falls from .74516 to .71922 after splitting. At other phases the change can reverse sign.

## A meter that beats the test

For each excitation, flip a coin. Pay two units on heads and zero on tails. The mean payment is one. The same coin rule works whichever output receives the excitation. Even the **entire distribution** of totals agrees before and after splitting. A continuous random payment can do exactly as well.

This is why the sharpness assumption matters. A perfectly sharp reading of a larger apparatus can give a noisy report about the incident wave. Ordinary quantum optics predicts all these examples. The geometry of dividing the wave helps explain the form of the energy law under stated conditions. It leaves open which physical device deserves the name energy meter and why different colors share a unit of action.
