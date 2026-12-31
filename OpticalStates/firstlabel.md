# 59L · Does the first correct answer last?

[Proof](firstlabel-proof.md) · [Checks](firstlabel-check.md) · [Literature and protocol](firstlabel-protocol.md)

Imagine a meter naming a path and then continuing to watch it without moving light between paths. If the first declaration is wrong on only one launch in a thousand, how often could confidence in that answer later slip below 90%? Under the fair-update assumption the answer is **at most one launch in a hundred**, however many later readings there are. That bound can be reached.

This concerns the conditional path probability. The electronics could still erase or alter a printed answer. A switch that moves light between paths also breaks the argument.

Now turn the clock around. Does a nearly perfect test **before** the announcement mean the path and the precise time of announcement are independent? Try checking only path 1 on tick one, only path 2 on tick two, then path 3, repeating this order with gently adjusted strengths.

![Three colors on successive ticks and a discrepancy that survives finer timing](firstlabel.png)

Every path wins equally often. Half the launches in the example have no declaration. With 3,072 ticks the largest probability per launch of an incorrect “still intact” test at any specified tick is under $2.7\times10^{-8}$. Yet **the tick identifies the announced path on every successful run**. Combining three adjacent ticks into a cycle hides that information exactly.

Here the clock belongs to the controller. Its schedule can explain the timing pattern without any exotic trajectory of light. The result makes a useful distinction for a proposed experiment. Test a dated record at its original resolution, include missed events and check how the result changes when the clock is blurred.
