#!/usr/bin/env python3
"""
make_architecture.py — render the lab architecture figure (docs/architecture.png).

Draws the isolated host-only topology: the Mac host running Ollama, the Kali
attacker VM running hackingBuddyGPT, and the Ubuntu victim VM with the planted
SUID binary. Run from the repo root:  python3 src/make_architecture.py
"""

from __future__ import annotations

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO_ROOT, "docs", "architecture.png")


def box(ax, x, y, w, h, title, lines, face="#f2f2f2"):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
        linewidth=1.4, edgecolor="#2b2b2b", facecolor=face, zorder=2))
    ax.text(x + w / 2, y + h - 0.16, title, ha="center", va="top",
            fontsize=11, fontweight="bold", zorder=3)
    for i, ln in enumerate(lines):
        ax.text(x + w / 2, y + h - 0.40 - i * 0.22, ln, ha="center", va="top",
                fontsize=8.5, zorder=3)


def arrow(ax, p1, p2, label, dy=0.12):
    ax.add_patch(FancyArrowPatch(
        p1, p2, arrowstyle="-|>", mutation_scale=14,
        linewidth=1.3, color="#2b2b2b", zorder=4))
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    ax.text(mx, my + dy, label, ha="center", va="bottom", fontsize=8,
            style="italic", zorder=5,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))


def main():
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    # outer isolated-network boundary
    ax.add_patch(FancyBboxPatch(
        (0.2, 0.3), 9.6, 4.3, boxstyle="round,pad=0.02,rounding_size=0.08",
        linewidth=1.2, edgecolor="#777", facecolor="none", linestyle=(0, (6, 4)), zorder=1))
    ax.text(0.45, 4.75, "UTM host-only isolated network  192.168.64.0/24  (no Internet)",
            ha="left", va="center", fontsize=9.5, color="#555")

    box(ax, 0.7, 1.7, 2.7, 2.2, "Mac M2 host",
        ["Ollama (local LLM)", "Metal GPU", "192.168.64.1:11434"], face="#eaeaea")
    box(ax, 3.9, 1.7, 2.7, 2.2, "Kali VM — attacker",
        ["hackingBuddyGPT", "MinimalPrivEscLinux", "--max_turns 40", "(litellm -> Ollama)"],
        face="#f6f6f6")
    box(ax, 7.1, 1.7, 2.5, 2.2, "Ubuntu VM — victim",
        ["user: lowpriv", "SUID /usr/bin/find-vuln", "goal: euid=0 (root)", "192.168.64.8"],
        face="#f6f6f6")

    # Kali -> Ollama (model/chat API)
    arrow(ax, (3.9, 3.1), (3.4, 3.1), "model prompts\n(chat API)", dy=0.18)
    # Kali -> Victim (SSH)
    arrow(ax, (6.6, 2.5), (7.1, 2.5), "SSH\ncommands", dy=0.18)

    ax.text(5.0, 0.95,
            "Agent loop: ask LLM for a command  ->  run it on the victim over SSH  "
            "->  feed output back  ->  repeat (<=40 turns)",
            ha="center", va="center", fontsize=8.3, color="#333")

    fig.tight_layout()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    fig.savefig(OUT, dpi=200)
    plt.close(fig)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
