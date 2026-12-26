"""Draw the comparison figure from results.csv using Matplotlib 3.10.8."""
from pathlib import Path
import csv
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, LogFormatterMathtext

here = Path(__file__).parent
with (here / 'results.csv').open() as data:
    rows = list(csv.DictReader(data))
ink, light, orange, blue = '#142e46', '#46617a', '#ad420e', '#066c83'
mpl.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                     'text.color': ink, 'xtick.color': light, 'ytick.color': light})
fig, axes = plt.subplots(1, 2, figsize=(11.8, 5.25))
fig.subplots_adjust(top=.705, bottom=.19, left=.084, right=.97, wspace=.255)
fig.text(.039, .913, 'When does a better return predict a more uniform transfer?',
         fontsize=19, fontweight='bold')
fig.text(.04, .84, 'Equal integrated coupling in both sequences. Each point summarizes 4,096 starting phases.',
         color=light, fontsize=12)
for ax, key, title, ticks in zip(
    axes, ['max_leakage', 'max_abs_q_minus_winding'],
    ['Largest fraction outside the starting ray', 'Largest deviation from $ΔI_B / N = 1$'],
    [[1, 1e-3, 1e-6, 1e-9, 1e-12], [1, 1e-1, 1e-2, 1e-3, 1e-4]], strict=True
):
    ax.set_title(title, loc='left', pad=11, fontsize=12.5, weight='bold')
    ax.set_yscale('log')
    ax.set_xscale('log', base=4)
    ax.set_ylim((1e-14, 1) if key == 'max_leakage' else (1e-4, 1))
    ax.yaxis.set_major_locator(FixedLocator(ticks))
    ax.yaxis.set_major_formatter(LogFormatterMathtext())
    ax.set_xticks([1, 4, 16, 64, 256, 1024], ['1','4','16','64','256','1,024'])
    ax.set_xlabel('Number of repetitions', color=light, labelpad=7)
    ax.spines[:].set_visible(False)
    ax.tick_params(which='both', length=0, pad=6)
    ax.grid(axis='y', color='#d9e4e9', lw=1)
    ax.set_axisbelow(True)
    for case, label, color, style in [
        ('alternating', 'Alternating direction', orange, 'o-'),
        ('fixed_budget', 'Fixed direction', blue, 's--')
    ]:
        points = [r for r in rows if r['case'] == case]
        ax.plot([int(r['n']) for r in points], [float(r[key]) for r in points],
                style, color=color, lw=2.2, markersize=6, label=label)
fig.legend(*axes[0].get_legend_handles_labels(), loc='lower center', ncol=2,
           fontsize=11, frameon=False, borderaxespad=.3, columnspacing=3.3)
fig.savefig(here / 'return.png', dpi=155, facecolor='white')
