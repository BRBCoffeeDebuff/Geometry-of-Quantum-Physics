# Three moving dials and seven instructions

[49M · Plan](../RESEARCH_PLAN.md) · [Proof](darkcube-proof.md) · [Checks](darkcube-check.md)

All three readers can now turn. Around the dark configuration $60^\circ,-60^\circ,0^\circ$ we found one local rule that gives every sign probability exactly, with no added noise. Each reader can move about **0.0076 degrees in either direction**. The small size is a conservative guarantee. There is no evidence of a physical boundary at that particular angle.

The most useful part is a short trick. Imagine three private coins with adjustable minus probabilities. Use them together on one instruction. On six others, disable one coin and sometimes reverse another. Give the instructions equal weight. The [seven rows](darkcube-proof.md) keep every single minus rate at $3/7$ and every double minus rate at $1/7$. Yet the three-minus rate is the product of the original biases divided by seven. For three fair coins that is $1/56$. Make the first always say plus and it becomes zero, with every pair unchanged.

![Seven instructions keep singles and pairs constant. Moving the third dial changes the small triple probability near the zero.](darkcube.png)

That trick lets us build a rare pattern without spoiling the lower-order statistics. We use a list of smaller and smaller neighborhoods around the dark point. The source chooses a shared instruction before the dials turn. Readers know only their own settings and the shared instruction. An infinite list is necessary, but its average information is finite. The complete construction also supplies the correct singles and pairs for the actual experiment.

The quantum prescription is still simpler. Three rotations and one joint state cover the entire scan. Our local rule is much longer and so far covers one small region. What it establishes is that the smooth zero, even with all three settings variable, cannot alone disprove an independent-reader explanation with unlimited shared support. Whether distant regions admit one common law remains an important separate question.
