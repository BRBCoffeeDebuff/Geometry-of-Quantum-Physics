# 55G · Three fringes and one lamp

[Proof](sparefringe-proof.md) · [Checks](sparefringe-check.md) · [Literature and protocol](sparefringe-protocol.md)

Send three known, different amounts to three randomly chosen meters. Suppose one lamp always lights. Test a fourth, spare meter on separate runs. Interfere the two ways it responds to the second and third amounts. How clear can the resulting stripes be?

**Their contrast can be at most the chance that the first amount gets the report.** For example, if that chance is 20%, the response to the other two amounts can have at most 20% contrast. Repeat with the other pairs. The three contrasts together can add up to at most one.

The reason is easiest to see on launches on which the second amount gets the report. The spare would have to light in place of the second meter and stay dark in place of the third. Its two final states can be perfectly distinguished. They cannot interfere. The same reasoning applies when the third amount gets the report. Only the first part of the sample can carry a fringe for this pair.

![The limit on the sum of the three contrasts, and a memory that saturates all three separate contrasts.](sparefringe.png)

This works even with entangled meters. In fact, for a single specified triple every compatible set of contrasts and fringe phases has an explanation using just shared random instructions and local two-level controls. If a hidden instruction picks an amount, all the lamps can recognize that amount. The other two controls always give dark. Changing their relative phase changes the interference without changing any of the three reports.

The test replaces a hard calibration with a direct measurement **for this consistency question**. There is a price. The same fringe values can go with different amounts. To weigh the action we need a law connecting how the detector turns to how much it receives.
