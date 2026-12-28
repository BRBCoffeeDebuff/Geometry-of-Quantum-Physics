# 31D · Check what escaped

[Research record](README.md) · [Prior work and design](escape-protocol.md) · [Proof](escape-proof.md)

Imagine a receiver with two isolated lamps. Each has a pad where we want the energy to stay. Everything else that carries energy away must pass through two collection lines. We can afford to check one line per launch.

**Choose the line at random after the energy has already left the lamps.** If more than .08 of a reference energy unit escaped, one line must carry more than .04. It does not matter how the two outgoing waves interfered. A fair choice has at least an even chance of finding a line above threshold. With an alarm that works at least 90% of the time on those signals, the chance of catching the loss is at least 45%.

![The two outgoing amounts and the .04 threshold. A small loss evades a binary check on the right.](escape.png)

## What the instrument would do

On a separate random selection of launches, run the [input test](../Absorption/unit.md). On the receiver launches record both flags, both times, the randomly chosen line and its alarm. Give silence or a double report one point. For a single mark, give an alarm 2.222… points and a quiet result zero. Use the average of **all** the scores. A low score means that most trials have a single mark and there are few warnings of substantial leakage.

In the [simulated example](escape-sample.csv) the mean is .0680 on 65,536 receiver launches. The proposed cutoff is .100. If both tests pass under the stated calibration and energy assumptions, the following holds on **over 49.8% of receiver launches** in the model. There is one excitation overall, one marked site, and its pad holds at least 90% of that excitation's energy. The input guarantee is statistical. Nobody knows which of these launches contained one excitation from the flag alone.

This requires that each site can use only its own incoming energy, that all other stores start empty, and that every loss is collected. If the lamps can send energy to each other, the other pad could be warm. If a hidden channel opens, both pads could be cold. A [permanently chosen line](escape-data.csv) can miss everything.

## The most informative failure

Let one receiver retain a whole unit on successful capture. Let another send 1.5% away even then, leaving .985 at the pad. Give them identical flag logic and a meter that reacts the same way to all small signals. [Every measured probability agrees](escape-law.csv), including the joint flags, alarm and choice of line. The first receiver deposits an exact unit at the marked site on about 93.5% of launches. The second **never** does.

So an escape alarm can replace a pad reading for this tolerance test, at the cost of stronger assumptions about the boundary. A meter at each exit makes the random choice unnecessary. Standard quantum mechanics and a random whole carrier give the same receiver forecast here. The input test assumes the quantum oscillator. There is still no derivation of indivisible payment.
