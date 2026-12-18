from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["figure.dpi"] = 180

fig, ax = plt.subplots(figsize=(9.5, 4.2))
ax.set_xlim(0, 10)
ax.set_ylim(0, 4.5)
ax.axis("off")


def draw_box(x, y, w, h, title, subtitle, fc="#EFF6FF", ec="#1D4ED8"):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.08,rounding_size=0.15",
        facecolor=fc, edgecolor=ec, linewidth=1.6,
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center", fontsize=9.5, fontweight="bold", color="#0F172A")
    ax.text(x + w / 2, y + h * 0.30, subtitle, ha="center", va="center", fontsize=7.8, color="#334155")


def draw_arrow(x1, y1, x2, y2, label="", rad=0.0, color="#475569"):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>", mutation_scale=12,
        linewidth=1.5, color=color,
    )
    ax.add_patch(arr)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + (0.28 if rad >= 0 else -0.28)
        ax.text(mx, my, label, ha="center", va="center", fontsize=7.5, fontweight="bold", color=color)


draw_box(0.3, 2.3, 1.9, 1.2, "1. Tarefa PLE", "Estrutural, Civil,\nElétrica, Mecânica", "#F8FAFC", "#475569")
draw_box(2.7, 2.3, 2.0, 1.2, "2. Modelo Base", "gemini-3.8-flash\n(via harness/serve)", "#EFF6FF", "#2563EB")
draw_box(5.2, 2.3, 2.1, 1.2, "3. AxiomEngine", "AX-01, AX-02, AX-03\nValidação Determinística", "#ECFDF5", "#059669")
draw_box(7.8, 2.3, 1.9, 1.2, "4. Saída Final", "Artefato Validado\n+ RunTrace", "#F0FDF4", "#16A34A")
draw_box(5.2, 0.45, 2.1, 1.0, "Patch & Feedback", "Correção determinística\n+ retry (max_retries)", "#FFF7ED", "#EA580C")

draw_arrow(2.28, 2.9, 2.62, 2.9, "prompt")
draw_arrow(4.78, 2.9, 5.12, 2.9, "rascunho")
draw_arrow(7.38, 2.9, 7.72, 2.9, "APROVADO", color="#16A34A")
draw_arrow(6.25, 2.22, 6.25, 1.53, "VIOLAÇÃO", rad=0.0, color="#DC2626")
draw_arrow(5.12, 0.95, 3.7, 2.22, "feedback / retry", rad=-0.22, color="#EA580C")

ax.text(5.0, 4.15, "Figura 1 — Arquitetura do PLE Axiom Harness", ha="center", va="center", fontsize=11, fontweight="bold", color="#0F172A")
fig.tight_layout()

out_dir = Path(__file__).resolve().parent
out_dir.mkdir(parents=True, exist_ok=True)
out_png = out_dir / "fig1_architecture.png"
plt.savefig(out_png)
plt.close(fig)
print("Gerado:", out_png)