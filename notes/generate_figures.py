from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["figure.dpi"] = 180
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

# ==============================================================================
# DADOS DE EXEMPLO (SUBSTITUIR PELOS RESULTADOS REAIS DAS 29 TAREFAS DEV)
# ==============================================================================
# Figura 2: Pontuação (%) vs Custo médio / Orçamento (ex.: tokens médios ou retries)
configs = ["Baseline\n(retries=0)", "+ AX-01\n(retries=1)", "+ AX-02 & Patch\n(retries=2)", "+ AX-03\n(retries=2)"]
scores = [42.0, 56.0, 68.0, 74.0]          # % de aprovação / pontuação dev
avg_cost_k_tokens = [4.2, 5.1, 6.0, 6.5] # milhares de tokens médios por tarefa

# Figura 3: Contagem de falhas por tipo antes vs após guardrails (em 29 tarefas dev)
failure_categories = [
    "Sinal / Unidade\nInválida",
    "Sem Verificação /\nConclusão",
    "Falta Unidade /\nNorma",
    "Encerramento\nPrematuro",
]
before_failures = [11, 9, 8, 6]
after_failures = [2, 2, 3, 2]

out_dir = Path(__file__).resolve().parent
out_dir.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------------------------
# FIGURA 2: Pontuação vs Custo
# ------------------------------------------------------------------------------
fig, ax1 = plt.subplots(figsize=(8, 4.6))

bars = ax1.bar(configs, scores, width=0.48, color="#2563EB", alpha=0.88, label="Pontuação Dev (%)")
ax1.set_ylabel("Pontuação Dev (%)", color="#1E3A8A", fontweight="bold")
ax1.set_ylim(0, 100)
ax1.tick_params(axis="y", labelcolor="#1E3A8A")
ax1.grid(axis="y", linestyle="--", alpha=0.35)

for bar, sc in zip(bars, scores):
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        sc + 2.2,
        f"{sc:.0f}%",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold",
        color="#1E3A8A",
    )

ax2 = ax1.twinx()
ax2.spines["top"].set_visible(False)
line = ax2.plot(
    configs,
    avg_cost_k_tokens,
    color="#EA580C",
    marker="o",
    linewidth=2.2,
    label="Custo Médio (k tokens)",
)
ax2.set_ylabel("Custo Médio (k tokens)", color="#9A3412", fontweight="bold")
ax2.set_ylim(0, max(avg_cost_k_tokens) * 1.45)
ax2.tick_params(axis="y", labelcolor="#9A3412")

for x, c in enumerate(avg_cost_k_tokens):
    ax2.annotate(
        f"{c:.1f}k",
        (x, c),
        textcoords="offset points",
        xytext=(0, 8),
        ha="center",
        fontsize=8.5,
        fontweight="bold",
        color="#9A3412",
    )

plt.title("Figura 2 — Pontuação vs. Custo por Configuração (29 Tarefas Dev)", fontsize=11, fontweight="bold", pad=12)
fig.tight_layout()
fig2_path = out_dir / "fig2_score_vs_cost.png"
plt.savefig(fig2_path)
plt.close(fig)

# ------------------------------------------------------------------------------
# FIGURA 3: Análise de Falhas (Antes vs Depois)
# ------------------------------------------------------------------------------
x = np.arange(len(failure_categories))
width = 0.36

fig, ax = plt.subplots(figsize=(8.2, 4.6))
rects1 = ax.bar(x - width / 2, before_failures, width, label="Antes (Baseline)", color="#DC2626", alpha=0.85)
rects2 = ax.bar(x + width / 2, after_failures, width, label="Depois (Axiom Harness)", color="#16A34A", alpha=0.88)

ax.set_ylabel("Número de Tarefas com Falha", fontweight="bold")
ax.set_xticks(x)
ax.set_xticklabels(failure_categories)
ax.set_ylim(0, max(before_failures) * 1.25)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.legend()

for rect in rects1:
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, h + 0.3, f"{int(h)}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#991B1B")

for rect in rects2:
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, h + 0.3, f"{int(h)}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#166534")

plt.title("Figura 3 — Análise de Falhas por Categoria (29 Tarefas Dev)", fontsize=11, fontweight="bold", pad=12)
fig.tight_layout()
fig3_path = out_dir / "fig3_failure_analysis.png"
plt.savefig(fig3_path)
plt.close(fig)

print("Gerados com sucesso:")
print(" -", fig2_path)
print(" -", fig3_path)