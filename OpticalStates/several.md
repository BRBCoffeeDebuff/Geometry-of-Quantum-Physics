# 41E · A nearly certain count can hide an uncertain wave

Imagine two counters. On every trial one of them fires, at random. Alone, either looks like a poor source. Together, they see a perfect one. That is why the [single-mode result](resolved.md) left a real question.

**No finite collection of these wave counters reaches certainty in the smooth free-stream model. Yet the error can be as small as we please if we buy enough channels.** Here is an example that makes the distinction visible.

![An increasing total chance of one and decreasing chance per mode. On a ring the input energy rises as the bank grows.](several.png)

## The two missing places

Take $m$ parallel streams. At two neighboring energy levels leave one vacancy in each level, spread equally over all the streams. Fill everything below and leave everything above empty. A sequence of opposite shifts and a mixer prepares exactly this configuration. Other streams balance the charge.

Listen at the frequency corresponding to one level of energy. A downward move can fill the lower vacancy only once. A second move is blocked. For each level the missing place has $m$ equally likely addresses. If both addresses match, there is no downward move along a stream. This happens with probability $1/m$. If the addresses differ, one quantum can be read. A receiver collecting the independent differences between the streams captures it.

| Mixed streams | Accepted modes | Chance of one in total | Chance in a specified difference mode |
|---|---|---|---|
| 3 | 2 | 2/3 | 1/3 |
| 8 | 7 | 7/8 | 1/8 |
| 100 | 99 | 99% | 1% |

The missing-place picture gives the total correctly because the number measurement preserves the individual channel charges and the indicated moves within a channel have orthogonal final occupations for different addresses. The phase relations still matter for a particular combination of channels. The [calculation](several-check.md) retains those phases.

## What is paid for the improvement?

On this ring the 99% design can use 198 input streams and 99 units of energy, each $\hbar\Omega$, to produce less than one unit on average at the selected outputs. The single-event wave is spread statistically over 99 independent modes. Discarding its address hides that fact. The geometry explains why exact preparation fails at finite size. It gives no free energy and no derivation of $\hbar$.

The shortest standard calculation is the variance of the missing address. The general proof needs a different idea. A perfect result would make all accepted wave shapes share one vacancy or one particle. In a disk representation of time that shared direction costs one more independent boundary function than the modes can supply. The disk is a tool for organizing the frequency data. It has no independently measured interior.

[Proof](several-proof.md) · [Example, trial design and checks](several-check.md) · [Prior work](several-protocol.md) · [Index](README.md)
