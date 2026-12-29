# 39L · A deadline changes the least action of light

[Short guide](one-signal.md) · [Screen and existing theorems](ending-protocol.md) · [Derivation](ending-proof.md) · [Waveforms and measurements](ending-check.md)

**A pulse that has to finish sooner must carry more action, even if we are free to design its ending.** This holds for the real, zero-area waveforms in the original time geometry. It does not require the [extra dial](turns.md).

Imagine a transmitter that has just sent one positive rectangular signal. The remaining waveform must cancel that signed area. If we want to spend the least **energy** in the next second, hold the same negative level for that second. If we want the least **action**, the preferred return has two sharp edges. It benefits from putting more energy at high frequencies, which count less when energy is divided by angular frequency.

![The pulse and two possible returns, with the trade between action and ordinary energy when more adjustable waveform steps are used.](ending.png)

For a unit pulse with one pulse width of time left, here are the costs of the **whole** signal in normalized units.

| Return | Energy | Action |
|---|---:|---:|
| Steady negative | 2.000 | 0.88254 |
| [64 adjustable steps](ending-pulse.csv) | 3.963 | 0.75149 |
| 1,024 adjustable steps | 5.510 | 0.74853 |
| Limiting shape | Infinite | 0.74833 |

There is no least-action pulse of finite energy for this example. The last row is an **infimum**, a number that can be approached arbitrarily closely. The practical return in the second row saves about 14.85% of the action but almost doubles the energy compared with the first row. That is a serious objection to using the smallest action as a law that chooses an actual pulse.

## A geometric shortcut

[Fill the boundary of the time sheet](clock.md) using the smoothest possible interior. Our remaining freedom sits on one short stretch of the boundary. Redraw the sheet so that the very last permitted instant is infinitely far away. This change preserves the total squared slopes of the best filling. We can now use the [known calculation for an unlimited future](../ActionScale/credit.md) on a rescaled copy of the measured past.

The drawing also explains a trap. A waveform that behaves well at every finite time on the new clock may still need infinite power near the old deadline. [Two separate conditions](ending-proof.md) on the past determine whether both ends are affordable. Some signed histories meet them. A single positive box does not.

This is a useful boundary calculation in the holography program. No signal is sent through the auxiliary interior. Ordinary electromagnetic propagation, followed by the same frequency weighting, gives the same action. Conventional quantum optics supplies a detection probability **if** we separately assume a coherent state, a calibrated action scale and an ideal detector. The calculation neither selects a unique physical route through spacetime nor creates that unit of action.
