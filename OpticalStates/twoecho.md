# A bright echo, a dark echo and a whole input plane

[Plan](../RESEARCH_PLAN.md) · [What was known](twoecho-protocol.md) · [Proof](twoecho-proof.md) · [Checks](twoecho-check.md)

Send the same energy in two alternative paths. A reversible capture device stores it. Give the named absorber a phase shift corresponding to half a period at the input frequency, then undo the capture. Look for the original pulse in the original state. Count its absence as a failed return.

1. Prepare the first path by itself. Suppose it **always returns**.
2. Prepare a balanced coherent combination of both paths. Suppose this one **never returns**.

These two observations have a surprisingly strong consequence under a closed energy budget and a calibrated local phase. At the storage instant, one path must put **all** the energy into the named absorber and the other must put **none** there. Every coherent combination gives the corresponding squared path weights for those two energy outcomes. Both assignments of the paths to the absorber fit the evidence.

![A semicircle of energy phases can average to zero only at its two ends. The second panel shows why errors in small probabilities can be amplified.](twoecho.png)

## The drawing

Each possible local energy draws an arrow. Empty points right. Full points left. Every intermediate energy points at least partly up. The return amplitude is their average, weighted by energy probabilities. An average of zero is possible only when both ends contribute equally. This explains the dark return on the balanced preparation.

A perfect return requires all contributing arrows to coincide. The first path overlaps the balanced preparation. Its one arrow must therefore be one of the two ends. The overlap uses up the entire half available at that end. This leaves the other path at the opposite end.

If the first path is known independently to go to the meter, sending a 70/30 combination gives full meter energy on 70% of launches. This is a prediction for measuring the stored energy **instead of undoing the capture**. Measuring the deposit during capture could destroy the echo.

## How it breaks

An unnoticed phase flip during retrieval can give exactly the same two returns with half the energy in each body every time. The clock must advance one body relative to the other. Waiting for the same total energy everywhere adds a common phase and does nothing useful. Even with a perfect reversal, finite errors permit almost-full deposits with no exact atom at full energy.

The argument gives a geometric reason why two tests can constrain both amount and routing. It assumes the probability and superposition rules of quantum mechanics, an energy cap, an energy-to-phase calibration and reversible capture. It leaves unanswered why one particular reading occurs. No experimental outcome is claimed.
