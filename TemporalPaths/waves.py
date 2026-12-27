"""Two-arm controls. Times in units of the intensity SD of a single Gaussian."""
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import simpson
from scipy.special import ndtr

ROOT = Path(__file__).resolve().parent
HALF = np.sqrt(8*np.log(2))
PI = np.pi
SIGNS = [1, -1]


@dataclass(frozen=True)
class Trial:
    pulse: str
    delay: float = 0
    phase: float = 0
    common: float = 0
    mode: str = "normal"

    def pieces(self):
        if self.pulse == "g":
            return np.array([0.]), np.array([1.])
        assert self.pulse == "pair"
        return np.array([0., 3.]), np.array([1., .4+.7j])

    def input(self, t):
        centers, coeff = self.pieces()
        # The launch amplitude is fixed before imposing a finite gate.
        norm2 = 1 if self.pulse == "g" else 1+.4**2+.7**2+.8*np.exp(-9/8)
        return sum(c*np.exp(-.25*(t-u)**2) for u, c in zip(centers, coeff)) / (
            (2*PI)**.25 * np.sqrt(norm2))

    def analytic(self):
        """Exact integrals using products of real Gaussians over half lines."""
        x, v = self.pieces()
        def gram(a, b, half=None):
            c, d = x[:, None]+a, x[None, :]+b
            prod = np.exp(-(c-d)**2/8)
            if half is not None:
                prod *= ndtr(half*(c+d)/2)
            return np.vdot(v, prod @ v)
        z = gram(0, 0).real
        a, b = self.common, self.common + self.delay
        out = []
        for s in (-1, 1):
            aa = gram(a, a, s).real
            bb = 0. if self.mode == "block" else gram(b, b, s).real
            ab = 0j if self.mode in ("block", "crossed") else gram(a, b, s)
            if self.mode == "step" and s == 1:
                ab = -ab
            term = 2 * (np.exp(1j*self.phase)*ab).real
            out.extend((aa + bb + port*term)/(4*z) for port in SIGNS)
        return np.array(out)

    def propagate(self, radius, rate, spectral=False, blind=False):
        """Compute amplitude in each of two polarization coordinates. No overlap input."""
        mid = radius * rate
        t = np.arange(-mid, mid+1) / rate
        if spectral:
            # Periodic window. Append duplicate right endpoint for half-interval integration.
            spec = np.fft.fft(self.input(t[:-1]))
            omega = 2*PI*np.fft.fftfreq(2*mid, d=1/rate)
            def shift(u):
                y = np.fft.ifft(spec*np.exp(-1j*omega*u))
                return np.r_[y, y[0]]
        else:
            def shift(u):
                return self.input(t-u)
        left = shift(self.common)
        right = shift(self.common + self.delay) * np.exp(1j*(0 if blind else self.phase))
        if self.mode == "block":
            right *= 0
        out = []
        for late, loc in enumerate([slice(0, mid+1), slice(mid, None)]):
            a = np.array([left[loc], np.zeros(mid+1)])
            b = np.array([right[loc], np.zeros(mid+1)])
            if self.mode == "crossed":
                b = b[::-1]
            if late and self.mode == "step":
                b = -b
            for port in SIGNS:
                energy = (abs((a + port*b)/2)**2).sum(axis=0)
                out.append(simpson(energy, dx=1/rate))
        return np.array(out)


def cases():
    for pulse in ("g", "pair"):
        for d in (0., HALF, 14.):
            for phi in (0., PI/3, PI/2, PI):
                yield Trial(pulse, d, phi)
        yield Trial(pulse, HALF, PI/3, 2.75)
        for mode in ("block", "crossed", "step"):
            yield Trial(pulse, mode=mode)
    for x in range(2):
        for y in range(2):
            yield Trial("g", phase=(y-x)*PI, mode="step")


def totals(a):
    return a.reshape(2, 2).sum(axis=0)


def deviation(a, b):
    return max(abs(a-b).max(), abs(totals(a)-totals(b)).max())


def calculate():
    with (ROOT/"pulses.csv").open("w") as f, (ROOT/"refine.csv").open("w") as g:
        results = csv.writer(f, lineterminator="\n")
        refinement = csv.writer(g, lineterminator="\n")
        results.writerow(["trial", "pulse", "delay", "phase_over_pi", "common", "mode",
                          "early_plus", "early_minus", "late_plus", "late_minus", "loss",
                          "plus", "minus", "direct_error", "fft_error", "blind_plus"])
        refinement.writerow(["radius", "steps_per_sigma", "direct", "fft", "direct_vs_fft",
                             "normalization", "pass"])
        for radius, rate in [(16,128), (20,128), (24,128), (32,4), (32,8), (32,16),
                             (32,32), (32,64), (32,128)]:
            worst = np.zeros(4)
            for i, ex in enumerate(cases()):
                exact = ex.analytic()
                direct = ex.propagate(radius, rate)
                fft = ex.propagate(radius, rate, spectral=True)
                loss = .5 if ex.mode == "block" else 0.
                assert abs(sum(exact)+loss-1) < 1e-14
                errs = [deviation(exact, direct), deviation(exact, fft), deviation(direct, fft),
                        max(abs(sum(a)+loss-1) for a in (direct, fft))]
                worst = np.maximum(worst, errs)
                if (radius, rate) == (32, 128):
                    blind = totals(ex.propagate(radius, rate, blind=True))[0]
                    results.writerow([i, ex.pulse, ex.delay, ex.phase/PI, ex.common, ex.mode,
                                      *direct, loss, *totals(direct), *errs[:2], blind])
                    if ex == Trial("g", 0., PI):
                        assert blind - totals(direct)[0] > .9
                    if ex.common:
                        ref = Trial(ex.pulse, ex.delay, ex.phase).propagate(radius, rate)
                        assert abs(totals(direct)-totals(ref)).max() < 1e-8
                        assert abs(direct-ref).max() > .05
            refinement.writerow([radius, rate, *(f"{z:.6e}" for z in worst), int(worst.max()<1e-8)])
        assert worst.max() < 1e-8
    print((ROOT/"refine.csv").read_text(), end="")


def plot():
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.9))
    blue, red, gray = "#086577", "#b34321", "#364055"
    for ax in axes:
        ax.spines[['right', 'top']].set_visible(False)
        ax.tick_params(colors=gray)
        ax.grid(axis="y", alpha=.18)
        ax.set_axisbelow(True)
    ax = axes[0]
    phases = np.linspace(0, 2*PI, 129)
    for delay, color, label in [(0,blue,"Together"), (HALF,red,"Half overlap"), (14,gray,"Separated")]:
        ax.plot(phases/PI, [totals(Trial("g", delay, p).propagate(32,32))[0] for p in phases],
                color=color, label=label, lw=2)
    ax.set(xlabel="Phase difference  /  π", ylabel="Plus probability", ylim=(-.05,1.05))
    ax.legend(frameon=False, loc="upper center", fontsize=9)
    ax.set_title("Changing the delay", loc="left", fontweight="bold", pad=14)
    ax = axes[1]
    t = np.linspace(-4, 4, 401)
    y = abs(Trial("g").input(t))**2
    for select, color, label in [(t<=0,blue,"Plus"), (t>=0,red,"Minus")]:
        ax.fill_between(t[select], 0, y[select], alpha=.85, color=color, label=label)
    ax.set(xlabel="Arrival time  /  σ", ylabel="Probability density × σ", ylim=(0,.45))
    ax.set_title("One phase flip at time zero", loc="left", fontweight="bold", pad=14)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    ax = axes[2]
    ax.barh([2,1,0], [.5,.75,1], color=[gray,red,blue], height=.56)
    ax.set_yticks([])
    for j,(label,v) in enumerate([("Both waves",1.), ("Winning arm",.75), ("Fixed arm",.50)]):
        ax.text(.025,j,label,ha='left',va='center',color="white",fontweight="bold",fontsize=9)
        ax.text(v+.02,j,f"{v:.0%}",ha='left',va='center',color=gray,fontsize=9)
    ax.set(xlabel="Best success with four settings", xlim=(0,1.22), xticks=[0,.25,.5,.75,1])
    ax.set_title("Can the switches be read?", loc="left", fontweight="bold", pad=14)
    fig.tight_layout(w_pad=2)
    fig.savefig(ROOT/"interference.png",dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    calculate()
    plot()
