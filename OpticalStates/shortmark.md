# 55E · When can one lamp certify a whole deposit?

[Proof](shortmark-proof.md) · [Checks](shortmark-check.md) · [Literature and protocol](shortmark-protocol.md)

A meter that reads a number to unlimited precision can [follow a tiny piece](chosenpiece.md) and ignore the rest of the wave. Replace the number on its input by a pointer. A quarter-turn takes it from one state to a state that can be distinguished with certainty. Give it at most that much rotation per full amount of action, with the same limit on every smaller interval.

Choose three of at least four isolated lamps at random. They have a shared memory prepared in advance. Divide one fixed amount among the three. Each selected lamp must see the same distribution of amounts whoever its partners are. Its pointer is its only message about the division.

**In this model, exactly one report on every launch requires the whole amount at the reporting site.** Two nearly identical pointers cannot reliably give different answers on that memory. Hiding which three lamps are active prevents the memory alone from arranging one report. Together these facts force the amount to vary enough to take a pointer the full quarter-turn.

![The count error for a fixed reader and the sensitivity needed for exact answers when the meter can be adjusted.](shortmark.png)

**Try to fool the reader.** Split the wave 80%, 10%, 10% and rotate which lamp gets the large share. Increase the sensitivity by a factor of $10/7$ and start the pointer a little further back. It now points down at 10% and up at 80%, a quarter-turn apart in its state space. The reports look perfect again. No observation of the lamps alone justifies assuming the sensitivity.

This is geometry in the input states of a measuring device. Ordinary quantum mechanics predicts the same records. The calibration has dimensions of angle per action. It sets a scale by hand and leaves the origin of the amount open.
