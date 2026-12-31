# 29N · Two witnesses can share the same mistake

[Record](README.md) · [Proof](witness-proof.md) · [Comparison fixed in advance](witness-protocol.md) · [Code](witness.py)

Imagine two people reading a clock through separate windows. They may be reading two instruments. They may also be looking at two displays connected to the same unreliable clock. Can we tell from the light that comes back, or by checking either person's answers against the actual arrival time?

**Both checks together can miss the difference.** Here are two devices with eight equally likely arrivals. They return the same light for every input and give each observer exactly the same error distribution. Even combining the returned light with one person's report cannot distinguish them. Compare the reports with one another and the difference becomes large.

![Two heat maps of timing errors. Independent guesses spread over many squares. Copied answers occupy only the diagonal.](witness.png)

## How the two devices work

Start with the [fuzzy mark on the clock](arrival.md). Calibrate a single marker for a 1% mean error when recombining neighbors. Its best time guess is correct 25.69% of the time. Now apply two such markings. The wave overlap is multiplied twice, giving 1.98% mean error. In the first device send one recorded answer to each observer. In the second, send both people the first answer and leave the second one unread. After the two labels have become classical this is just a different way of connecting the displays.

| What the instrument reports | Independent readings | Same answer sent twice |
|---|---:|---:|
| Mean neighboring error in the returned wave | 1.98% | 1.98% |
| Observer A correct | 25.69% | 25.69% |
| Observer B correct | 25.69% | 25.69% |
| Identical answers | 15.26% | 100% |

The unread marker is important to this comparison. Without it the copied device can retain the original 1% error. Indeed **any number of people can simultaneously attain the single-observer limit** if they receive copies of one noisy result. At the exact limit for an intermediate error, two people attaining it must agree. Their reports cannot then be independent conditional on each named arrival. This conclusion permits arbitrary nonuniform errors.

## A sharper question than counting copies

If the observers disagree on half the arrivals, how accurate can both be? At eight slots and 1% neighboring error, the largest possible mean accuracy is **24.33%**. At zero disagreement it is **25.69%**. The [sharp curve](witness-data.csv) holds even if the device sometimes loses or reroutes the signal, with all attempts scored. To achieve the limit, the device makes any disagreements between neighboring guesses. Naming two widely separated times would require changes to the record that the returning light could reveal.

The bound concerns average success, with one point for each correct report. A construction attains it with equal individual rates. It does not give the exact optimum among independently generated reports with unrestricted error profiles. [That remaining optimization](witness-proof.md) is narrower.

## One way to test the reports without fitting their errors

Make **611 pairs of launches**, preparing the same secretly chosen slot twice in each pair. Use independent preparations and apparatus resets. Choose the slot uniformly afresh for each pair. Record both guesses before revealing the slot. After recording, toss a fair coin independently in every pair.

1. Heads scores a point if A and B agree on the first launch.
2. Tails scores a point if A on the first launch and B on the second **disagree**.

If the reports are independent at fixed slot and their response is stable across repeats, the chance of a point is exactly half. If the apparatus sometimes sends the same noisy answer to both, agreement on a single launch can exceed agreement across repeats. In a simulated mixture that does this 20% of the time, the point probability is 58.47%.

With a .002 absolute allowance in each probability, **336 or more points** rejects the specified independence model at size at most .00990. [Exact binomial tails](witness-cost.csv) give at least .9537 power for that mixture. There are 1,222 launches plus calibration. [10,000 synthetic batches per device](witness-samples.csv) gave .79% and 95.99% rejection at the two nominal probabilities. These are simulations and design calculations.

Check independent reset, drift, timing cues, stray communications, efficiency and shared electronics. Enter an independent random slot for each missing answer under the declared rule and retain the missing flags. With 8% independent missing answers the point probability under the mixture drops to 57.17%. The original power guarantee then needs recalibration. Unknown missingness or common noise can create correlations. Keep failed launches, coincidences and all time tags. Test analyzer switching separately for the fringe experiment.

**Do not shuffle different slots together.** That alone can produce excess agreement even for independent observers. A common timing offset also mimics a copied response. In the other direction, some correlations only move weight between wrong pairs and leave this score unchanged. See [failures](witness-bias.csv). A null result addresses the specified excess, with no guarantee of full independence. Joint agreement cannot establish when anyone first selected an answer.

## What the geometry adds

Taking the square root of each possible pair probability gives one direction for each arrival. Small distances between neighboring directions permit strong interference. This picture gives the exact least disturbance compatible with a **whole table** of readings. Classical probability already suffices for the simpler repeated-launch comparison. The proof assumes quantum interference and a rule for reading the registers. No new source of a unique outcome, fixed action or hidden time direction has been derived.

[Devices](witness-modes.csv) · [Independent numerical optimization](witness-opt.csv) · [Mixed channels](witness-random.csv) · [Products](witness-controls.csv) · [Missing answers](witness-trials.csv) · [Figure](witness_plot.py)
