# 32J · Can splitting a beam change who gets paid?

[Running record](README.md) · [Literature and fixed test](divide-protocol.md) · [Proof and calibration](divide-proof.md)

**Two switch positions and three pads suffice** to rule out a simple geometric rule. Suppose a wave has to gather all its energy on one pad and moves as little as possible. Then it must pick a brightest final pad. The rule can compare the whole apparatus, see the switch and decide any ties as it pleases.

Send one photon into A. Leave the third input to the final splitter empty. Throw a fair coin after preparation to choose between two ways of mixing A with a second path B. The two ways differ only by a sign on B.

![One beam split into two smaller pads and the allowed auxiliary light](divide.png)

In either setting the photon has a five-eighths chance to head for the blue branch. Divide that branch equally between two real pads before either can register. The blue probabilities are now five sixteenths each. Orange gets six sixteenths. The **largest individual pad** is orange. The **most likely side** is blue.

## Why even an unknown wave fails

Allow the incoming wave to carry an arbitrary mixture of signals in A and B. For a blue pad to be brightest, the blue branch before division must hold at least two thirds of the total energy. Half of that is just enough to tie the orange remainder.

Could a clever hidden wave make that happen in both settings? Changing the sign on B reverses the interference term. Average the two blue shares for the same possible wave and it cancels. The result is five eighths of whatever energy came through A plus three eighths of whatever came through B. That is at most five eighths of the total, below two thirds.

So **every wave loses at least one of the two contests**. Independent switch choices cap the blue rate at **50%**. A suitable mixture attains it. The one-photon prediction is **62.5%**. No measurement of the hidden wave or comparison of repeated copies of one launch is needed.

## What the test costs

Keep all three detector bits on every launch. Count a success if exactly one blue detector and no other detector fires. The [predeclared decision](divide-protocol.md) requires at least 2,253 successes out of 4,096 launches under specified calibration. The [simulated photon run](divide-test.csv) gave 2,477, including loss and dark counts. The strongest admitted routing mixture with the same detection model gave 1,981. No physical trial was performed.

This test trades the [previous contrast requirement](rivals.md) for a controlled auxiliary input. With ideal components a coherent leak of just **0.6% of signal energy** on some launches suffices to reproduce *all three* photon probabilities. Even with the input empty, selecting the winning branch **before** the final split and then choosing between the blue pads can imitate this test. [Both failures](divide-control.csv) are preserved.

## What to keep

The sign flip is an elementary interference identity. The argument rules out a decision made by minimizing the amount of energy to be moved **at the final pads**. It makes no claim against general waves, prior branch decisions, an added random threshold or the different [minimum-adjustment comparison](../TemporalPaths/weights.md). One still needs a reason for one localized unit. The ordinary calculation is shorter and predicts which fraction each individual pad receives across launches.
