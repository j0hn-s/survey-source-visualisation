"""Deployment-logic model (paper Figure 1) - a conceptual flowchart.

Unlike the semantic map and timeline, this figure is *not* data-driven: it
draws the survey's own deployment-logic argument (exposure problems -> PET
selection and composition -> coherence test -> inspectable evidence and
deployment maturity, with a governance feedback loop). It is kept here so it
regenerates with the same toolchain and house style as the data figures:

    python -m src.logic_model_figure     # writes figures/deployment-logic-model.png

Style parity with visualise.py: matplotlib, DejaVu Sans, dpi 200, and a
colour-blind-safe palette (Paul Tol muted). The two PET rows reuse the paper's
table convention - orange = algorithmic, blue = architectural - as light tints
with dark text, so the encoding is legible in greyscale and never relies on
hue alone (every box and row is labelled).
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "figures"

# Colour-blind-safe (Paul Tol muted) headers with light-tint bodies; dark body
# text throughout. Orange/blue match the Table 2 algorithmic/architectural rows.
C = {
    "exposure_h": "#44AA99", "exposure_b": "#E3F2EE",
    "select_h":   "#4B5563", "select_b":   "#F4F5F7",
    "algo_b":     "#F7D9BD", "algo_t":     "#7A3B00",   # orange = algorithmic
    "arch_b":     "#CFE0EF", "arch_t":     "#10375E",   # blue  = architectural
    "coh_h":      "#117733", "coh_b":      "#E2EFE4",
    "evid_h":     "#332288", "evid_b":     "#E6E4F1",
    "mat_h":      "#8A6D00", "mat_b":      "#F3ECD3",
    "ink":        "#222222", "arrow":      "#333333", "loop": "#8A8A8A",
}


def _box(ax, x, y, w, h, header, body, hcol, bcol, htext="white",
         body_fs=8.4, head_fs=10.0, body_pad=1.1, hh=3.4, linespacing=1.3):
    """A rounded card: a coloured header strip over a light-tint body."""
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=1.4",
        linewidth=1.1, edgecolor=hcol, facecolor=bcol, zorder=2))
    ax.add_patch(FancyBboxPatch(
        (x, y + h - hh), w, hh, boxstyle="round,pad=0,rounding_size=1.4",
        linewidth=0, facecolor=hcol, zorder=3))
    ax.text(x + w / 2, y + h - hh / 2, header, ha="center", va="center",
            fontsize=head_fs, fontweight="bold", color=htext, zorder=4)
    if body is not None:
        ax.text(x + body_pad, y + h - hh - 0.9, body, ha="left", va="top",
                fontsize=body_fs, color=C["ink"], zorder=4, linespacing=linespacing)
    return x, y, w, h


def _chip(ax, x, y, w, h, label, body, bcol, tcol, label_fs=8.2, body_fs=8.0):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=1.0",
        linewidth=0, facecolor=bcol, zorder=3))
    ax.text(x + 0.9, y + h - 0.7, label, ha="left", va="top",
            fontsize=label_fs, fontweight="bold", color=tcol, zorder=4)
    ax.text(x + 0.9, y + h - 2.5, body, ha="left", va="top",
            fontsize=body_fs, color=C["ink"], zorder=4, linespacing=1.3)


def _arrow(ax, xy_from, xy_to, color, rad=0.0, lw=1.6, ls="-"):
    ax.add_patch(FancyArrowPatch(
        xy_from, xy_to, arrowstyle="-|>", mutation_scale=13,
        connectionstyle=f"arc3,rad={rad}", linewidth=lw, linestyle=ls,
        color=color, zorder=1, shrinkA=1, shrinkB=1))


def build() -> Path:
    plt.rcParams.update({"font.family": "sans-serif",
                         "font.sans-serif": ["DejaVu Sans"]})
    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    ax.set_xlim(0, 74)
    ax.set_ylim(0, 36)
    ax.set_axis_off()

    top, bot = 33.0, 12.0          # main-box top and bottom
    h = top - bot                  # 21
    ymid = (top + bot) / 2

    # 1 - Exposure problems
    x1, w1 = 1.5, 16.5
    _box(ax, x1, bot, w1, h, "Exposure problems",
         "(i) joint computation,\n     no raw pooling\n"
         "(ii) raw data kept in\n      place in training\n"
         "(iii) bound output /\n       model disclosure\n"
         "(iv) data in use on\n      untrusted infra.\n"
         "(v) cross-party\n     record linkage\n"
         "(vi) prove correctness\n      or eligibility",
         C["exposure_h"], C["exposure_b"], body_fs=7.2, linespacing=1.24)

    # 2 - PET selection and composition (orange = algorithmic, blue = architectural)
    x2, w2 = 21.5, 16.5
    _box(ax, x2, bot, w2, h, "PET selection\n& composition", None,
         C["select_h"], C["select_b"], head_fs=9.2)
    _chip(ax, x2 + 1.0, bot + 11.2, w2 - 2.0, 6.4, "Algorithmic",
          "SMPC · HE · DP ·\nsynthetic data · ZKPs",
          C["algo_b"], C["algo_t"])
    _chip(ax, x2 + 1.0, bot + 3.9, w2 - 2.0, 6.4, "Architectural",
          "FL / FA · PPRL ·\nTEEs / TREs",
          C["arch_b"], C["arch_t"])
    ax.text(x2 + w2 / 2, bot + 2.0, "combined per exposure set",
            ha="center", va="center", fontsize=7.0, style="italic",
            color=C["ink"], zorder=4)

    # 3 - Coherence of the privacy claim
    x3, w3 = 41.5, 14.5
    _box(ax, x3, bot, w3, h, "Coherence of\nthe privacy claim",
         "• trust assumptions\n  consistent across\n  every interface\n\n"
         "• leakage within a\n  mechanism's threat\n  model\n\n"
         "• no guarantee\n  silently voided by\n  another layer",
         C["coh_h"], C["coh_b"], head_fs=9.2, body_fs=7.4)

    # 4 - Inspectable evidence (top) and Deployment maturity (bottom)
    x4, w4 = 58.0, 15.5
    ev_bot, ev_h = 22.5, top - 22.5          # evidence card (22.5..33)
    _box(ax, x4, ev_bot, w4, ev_h, "Inspectable\nevidence",
         "privacy budgets ·\nparameter manifests ·\nattestation reports ·\n"
         "circuit checks ·\noutput-clearance logs",
         C["evid_h"], C["evid_b"], head_fs=8.6, body_fs=7.1, linespacing=1.22)
    mat_bot, mat_h = bot, 9.0                 # maturity card (12..21)
    _box(ax, x4, mat_bot, w4, mat_h, "Deployment\nmaturity",
         "L1  demonstration\nL2  pilot\nL3  selective production\nL4  standardised prod.",
         C["mat_h"], C["mat_b"], head_fs=8.6, body_fs=7.3, linespacing=1.22)

    # Forward arrows
    _arrow(ax, (x1 + w1, ymid), (x2, ymid), C["arrow"])
    _arrow(ax, (x2 + w2, ymid), (x3, ymid), C["arrow"])
    _arrow(ax, (x3 + w3, ymid + 3.2), (x4, ev_bot + ev_h / 2), C["arrow"])
    _arrow(ax, (x3 + w3, ymid - 3.2), (x4, mat_bot + mat_h / 2), C["arrow"])

    # Governance feedback loop: maturity -> back to selection, looping below
    _arrow(ax, (x4 + w4 / 2, bot), (x2 + w2 / 2, bot), C["loop"],
           rad=-0.42, lw=1.4, ls=(0, (5, 3)))
    ax.text((x2 + w2 / 2 + x4 + w4 / 2) / 2, 1.4,
            "operational viability, governance and monitoring feed back into "
            "selection and parameterisation",
            ha="center", va="center", fontsize=6.9, style="italic",
            color=C["loop"], zorder=4)

    FIGURES.mkdir(parents=True, exist_ok=True)
    out = FIGURES / "deployment-logic-model.png"
    fig.subplots_adjust(left=0.005, right=0.995, top=0.995, bottom=0.005)
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


if __name__ == "__main__":
    p = build()
    print(f"wrote {p}")
