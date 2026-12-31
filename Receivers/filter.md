# 32V · More single reports after losing power

Send the same electron into an ideal wire each time, [two energy steps above the charged ground state](orbital.md). Half the launches make one fast wave quantum. Half make two slower ones. Give the fast wave a clear path to the instrument. Now let each slow quantum reach the instrument with probability one half.

| Input preparation unchanged | No count | One count | Two counts |
|---|---:|---:|---:|
| Collect everything | 0% | 50% | 50% |
| Collect half the slow power | 12.5% | 75% | 12.5% |

The split pair is registered as a single. It accounts for the extra 25 percentage points. A counter that only answers yes or no would instead report a fall from 100% to 87.5%. The extra singles do not mean a better source of single quanta.

![Partial collection and the chance of a single report](filter.png)

## Does this undermine the large-ring result?

[The earlier limit](longring.md) of about 82.85% assumes perfect detection above a sharp frequency floor. A partially transparent edge can help at finite spacing. If each collected quantum costs more than one third of the incoming excess energy, at most two can fit. In this regime we can prove that, for a fixed mean count, collecting the highest frequencies first minimizes pairs. Only one frequency ever needs partial transmission. The improvement over the best sharp threshold vanishes as the ring grows.

Opening the lower frequencies as well allows three or more quanta. The same proof no longer works. The [numerical searches](filter-opt.csv) found no improvement over the upper range, including the two held-out grades. A [general bound](filter-proof.md) excludes certainty for any such independent passive filter in the large-grade limit. The exact unrestricted maximum remains open.

## Reading a real instrument

Use a grade-two preparation and randomly select full or half collection of the fundamental, keeping complete collection at twice that frequency. Count each independent preparation once with a number-resolving instrument after a full swap into the radiation modes. Keep losses, double reports and saturation flags. Characterize the splitter with power measurements, then independently test two-quantum resolution at one frequency, conversion, dark events, window length and reset time. Two arrivals seen as one can imitate the effect. For 1,024 independent launches per arm and at most .025 absolute contrast error, reject equal one-count rates above a .12 excess in the attenuated arm. The two-sample Hoeffding bounds are .000097 for false rejection and .000013 for missing the specified .25 change. The [synthetic sample](filter-test.csv) gave .500 and .782.

The conventional quantum calculation is a splitter acting on each occupation state. A classical wave with independent Poisson counts has single probability at most $1/e$ even with fluctuating intensity. Detector saturation and other counter laws can violate that classical bound. Neither comparison derives how a wave creates an indivisible record. The useful conclusion is about calibrating apparent single events.

[Prior work and test](filter-protocol.md) · [Proof](filter-proof.md) · [Simulation](filter.py) · [Curve](filter-data.csv) · [Replay](README.md#replay)
