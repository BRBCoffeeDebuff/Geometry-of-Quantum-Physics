# 34M · Does it matter which question we ask first?

[Research record](README.md) · [What was known](order-protocol.md) · [Proof](order-proof.md)

Send equal amplitudes along two labeled paths. Put a tap on path 1. It divides the power on that path equally between a through port and a diverted port. Path 2 passes unchanged. The apparatus keeps two records on every launch. Which path was it? Did it pass the tap?

Ask for the path first and then the tap result. By the symmetry of the initial preparation, path 1 gets half the trials. If the path record leaves that label intact, symmetry of the balanced tap divides those trials equally. The complete table is therefore

| | Through | Diverted |
|---|---:|---:|
| Path 1 | 1/4 | 1/4 |
| Path 2 | 1/2 | 0 |

Now ask the tap first. The two surviving amplitudes are in the ratio $1/\sqrt2$ to 1. If the joint records agree in the two orders, path 1 must account for **one third** of the through trials. The familiar intensity rule has emerged for an unequal pair. It was not supplied as the through-branch probability.

## What made this work?

The tap must change each amplitude as intended, and the resulting ray must describe all later path statistics. A path read first must leave its label readable. Every trial has a result in the ideal model. An absent label cannot be recorded. Finally the two orders must actually agree on their **joint** records. Commutation of the drawings on paper is insufficient to establish that last premise in the laboratory.

The [general argument](order-proof.md) uses the same idea to fix squared amplitudes in any finite number of paths. It works even with two. It does not need a different probability function to be fitted for each tap. The response at a certain path is initially unknown except for symmetry of the balanced tap. With all settings available the order comparison fixes it too. [Earlier work](order-protocol.md) has already used consistency of measurement orders to recover quantum probabilities.

## One tap can be fooled

A half-power tap always halves the intensity ratio. A small ripple that repeats every time the ratio doubles is invisible to that particular comparison, on **every** input. It can even leave the response monotone. A second tap transmitting one third breaks the exact repetition, because powers of two and three never coincide except at one.

![A smooth variation of the binary rule makes the half-power test give zero order difference. Much finer variations can also make the one-third comparison arbitrarily small while a probability remains wrong by two percentage points.](order.png)

Two exact tap comparisons over all inputs suffice with continuity. Two comparisons at finite precision are very different. Faster ripples can keep the probability wrong by about two percentage points while making **both order differences** arbitrarily small. A useful laboratory shortcut is to tune one independently calibrated tap to the particular amplitude ratio we want to test. This gives a direct local error bound and avoids extrapolating from the fixed pair.

## A test with actual records

Use a path qubit and separate memories for the tap flag and the sharp label. Implement a controlled flag rotation and a label copy on separate initially blank targets. The label measurement must preserve the path for the other operation. A destructive counter placed first would change the experiment. Randomize the ordering in balanced blocks. Check flag transmission on known labels, path repeatability, equal-state symmetry, the prepared through ray, and the absence of leaks between memories with each operation in place. Retain missed, double and invalid records as unresolved.

The primary event is **through and path 1**, divided by all attempts in that order. Ordinary quantum theory predicts 0.25 either way. An alternative using fourth powers of amplitudes for the path decision, keeping the through fraction 0.75, predicts 0.25 with the path first and 0.15 with the tap first. The difference is 0.10. With [2,879 independent launches per order](order-test.csv) and combined absolute difference bias at most .01, reject the equal-order prediction above .05 and the specified alternative below .05, each at one-sided risk below .01. Reject only when the entire range compatible with unresolved records lies on that side. Memory disturbance and branch-dependent loss are major confounds. An order effect would challenge the chosen devices and postulates together.

## Did we derive the measurement rule?

For these sharp tests and filters, the result is conditional. It replaces a numerical probability rule with path symmetry, a geometric law for conditional states, exhaustive records and consistency across arrangements. The usual quantum derivation simply squares the joint amplitudes of two commuting operations. A classical wave gives the same intensity table continuously. It still needs a model for why exactly one path label is reported.

The construction makes one part of the filter assumption in [34L](quiet.md) easier to understand for a finite energy basis. Identifying that basis, producing the required amplitude filters and keeping an individual durable record are separate tasks. Testing one laboratory in two orders says nothing by itself about spacelike causation.
