# What comes back from a detector?

[One pulse](../ONE_PULSE.md) · [Previous guide](when-the-wave-remembers.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine letting a tiny wave inside a detector decide which way a pulse goes. A [geometric race](../PhaseRouting/README.md) asks which channel would require the smallest adjustment to cancel. With the right random starting wave it reproduces the usual optical probabilities. Can we prepare that wave once and keep using it?

## A splitter with three dial marks

Set the chance of going left to one quarter, one half or three quarters. Try two launches and choose the second setting late. We ask for the usual independent probabilities at all nine combinations. The receiver has an internal dial divided into four equal bins. It answers left for the first one, two or three bins depending on the setting. There is no fresh noise.

| What can change the internal dial after the first pulse? | Fewest possible starting positions |
|---|---:|
| [A fixed motion](howmanyseeds.md) | 16 |
| [Any change driven by the click alone](clickalone.md) | 16 |
| [A reversible rearrangement driven by the setting that preserves the initial distribution](stillwheel.md) | 14 |
| [Any update that knows the setting](feedbackcost.md) | 12 |

The last two designs use unequal probabilities for individual positions. If every position must be equally likely, the rarest left-left event with probability 1/16 already needs at least 16. These are counts of possible starting states for a deterministic device. Each actual experiment still records just two bits.

## Why the setting matters

Take the chance of left at the half mark and subtract the chance of left at the quarter mark. The difference isolates the second bin. Repeat the subtraction while also asking for left on the next launch. If a left click always causes the same physical update at a given initial state, the difference still isolates that bin. If the dial setting itself can affect the wave, even a state that goes left at both settings can contribute differently to the second reading. The subtraction loses its meaning. [The three-launch control](clickalone.md) shows the error directly.

## What this says about a geometry of light

A normalized pair of complex wave components with common phase removed leaves just two real coordinates. For a smooth memory of this kind, three independent launches at **all** real splitter settings are already impossible with click-only feedback. A single ideal real number can nevertheless supply infinitely many independent digits at a fixed menu. Finite precision, finite dimension and continuity impose different limits.

The calculation advances the detector question for a specific receiver. Standard product states and fresh classical ranks both give the independent labels more directly. No spatial shortcut for light, physical holographic memory, irreversible click or universal unit of action follows. A promising small experiment is to program the [four-bin wheel](stillwheel.md), inspect the saved positions before and after each move and reverse it. The final distribution looks fresh even though the previous click can be recovered.
