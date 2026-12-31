# 56M · One fixed splitter is enough in the ideal experiment

[Proof](fixedthree-proof.md) · [Checks](fixedthree-check.md) · [Literature and protocol](fixedthree-protocol.md)

Put an unknown pulse into a device that divides light equally among three identical readers. As before, charge one for silence, one for two lights, four for three and zero for one. A low average $e$ now gives a simple conclusion inside the single-mode quantum model.

**The fraction with one photon is at least $1-6e$.** At $e=0.01$ that is 94%. A continuously divided classical field giving all three readers the same input has a best possible error of $5/8$ under independent local sampling. The [random mixer](onecurve.md) had a weaker guarantee and needed a fresh optical setting.

Why should equality help? If the input contains many photons, each reader sees a noisy count centered on the same number. A reader might try to light whenever it gets more than its fair share. Often two do. No common local rule can eliminate that problem. The proof treats **every** occupation and every probability between zero and one for each reader response.

![An unequal split can let bright impostors pass. Omitting the phase average weakens the transfer guarantee.](fixedthree.png)

## Two ways the instrument can mislead

Divide a 100-photon input into a half and two quarters. Each reader lights above 37.5 photons. The error is only 0.00933, despite the complete absence of single photons. Even a tiny advantage at one output can eventually have this effect with enough light. At equal division the same input and threshold give 0.470. Exact balance costs something in a laboratory.

For a second test we [split, bypass the device and recombine](onecurve.md). The three-way source test still works if different photon numbers are coherent. The transfer test gets less precise, because a small unwanted component can interfere with the intended signal. The right plot shows a conservative bound without phase randomization. A trusted number mixture gives the stronger blue curve.

We can perform the ideal comparison with only two fixed optical arrangements, the same local number response and two mean scores. The quantum number ladder, isolated reference arm and the physical balance of the splitter still enter as assumptions. The proof simplifies the apparatus more than it simplifies quantum theory.
