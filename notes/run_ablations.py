from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HARNESS_DIR = HERE.parent / "my-harness"
if str(HARNESS_DIR) not in sys.path:
    sys.path.insert(0, str(HARNESS_DIR))

from axiom_engine import Axiom, AxiomEngine, PHYSICAL_UNITS_PATTERN
from axiom_runner import AxiomRunner

DEFAULT_DEV_TASKS: list[dict[str, str]] = [
    {"id": "DEV-01", "domain": "Estrutural", "prompt": "Calcule o momento fletor máximo de uma viga biapoiada de vão L = 6 m com carga uniformemente distribuída q = 15 kN/m. Inclua unidade e verificação de equilíbrio."},
    {"id": "DEV-02", "domain": "Estrutural", "prompt": "Determine o esforço cortante máximo em uma viga biapoiada de vão L = 8 m com carga pontual central P = 40 kN. Inclua unidade e verificação."},
    {"id": "DEV-03", "domain": "Estrutural", "prompt": "Verifique a tensão normal máxima em uma seção retangular (b = 20 cm, h = 40 cm) submetida a momento fletor M = 32 kN·m. Informe unidade e conclusão."},
    {"id": "DEV-04", "domain": "Estrutural", "prompt": "Calcule a flecha máxima elástica no centro de uma viga biapoiada de aço (E = 200 GPa, I = 8000 cm4, L = 5 m, q = 10 kN/m). Inclua unidade e verificação."},
    {"id": "DEV-05", "domain": "Estrutural", "prompt": "Determine a carga crítica de flambagem de Euler para uma coluna biarticulada de comprimento L = 3,5 m, E = 200 GPa e I = 1200 cm4. Inclua unidade."},
    {"id": "DEV-06", "domain": "Estrutural", "prompt": "Calcule a área de aço longitudinal necessária em flexão simples para um momento solicitante Md = 90 kN·m, fcd = 14,3 MPa, fyd = 434,8 MPa e d = 45 cm (modelo simplificado). Inclua unidade."},
    {"id": "DEV-07", "domain": "Estrutural", "prompt": "Verifique a tensão de cisalhamento média em um parafuso de diâmetro d = 16 mm submetido a força cortante V = 30 kN em corte simples. Inclua unidade e verificação."},
    {"id": "DEV-08", "domain": "Civil", "prompt": "Calcule o volume de concreto (em m³) para uma sapata isolada de base 1,40 m x 1,40 m e altura média h = 0,45 m, acrescido de 5% de perda. Inclua unidade e conclusão."},
    {"id": "DEV-09", "domain": "Civil", "prompt": "Determine a tensão admissível de contato no solo para uma sapata de 1,50 m x 1,50 m sob carga vertical total de 450 kN. Inclua unidade e verificação."},
    {"id": "DEV-10", "domain": "Civil", "prompt": "Calcule o traço em massa ou volume aproximado e a quantidade de cimento (sacos de 50 kg) para 4,5 m³ de concreto com consumo de 350 kg/m³. Inclua unidade."},
    {"id": "DEV-11", "domain": "Civil", "prompt": "Estime a vazão de dimensionamento de um trecho de rede pluvial pela fórmula racional Q = C · i · A com C = 0,80, i = 120 mm/h e A = 0,50 ha. Inclua unidade e verificação."},
    {"id": "DEV-12", "domain": "Civil", "prompt": "Calcule o empuxo ativo total de Rankine em um muro de arrimo vertical de altura H = 4,0 m com solo granular (γ = 18 kN/m³, φ = 30°). Inclua unidade."},
    {"id": "DEV-13", "domain": "Civil", "prompt": "Determine o volume de escavação geométrico de uma vala de 25 m de comprimento, 0,90 m de largura e 1,60 m de profundidade. Inclua unidade."},
    {"id": "DEV-14", "domain": "Civil", "prompt": "Calcule a perda de carga distribuída em um tubo de 120 m com velocidade v = 1,5 m/s, diâmetro D = 0,15 m e fator de atrito f = 0,02 (Darcy-Weisbach, g = 9,81 m/s²). Inclua unidade."},
    {"id": "DEV-15", "domain": "Elétrica", "prompt": "Calcule a corrente nominal de fase em um circuito trifásico equilibrado de 380 V (linha) com potência ativa P = 19 kW e fator de potência FP = 0,85 indutivo. Inclua unidade."},
    {"id": "DEV-16", "domain": "Elétrica", "prompt": "Determine a potência aparente (em kVA) e a potência reativa (em kvar) de uma carga com potência ativa P = 24 kW e FP = 0,80 indutivo. Inclua unidades."},
    {"id": "DEV-17", "domain": "Elétrica", "prompt": "Calcule a queda de tensão percentual aproximada em um circuito monofásico 220 V com corrente I = 25 A, comprimento L = 40 m e condutor de cobre de 4 mm² (resistividade ρ = 0,0172 Ω·mm²/m). Inclua unidade e verificação."},
    {"id": "DEV-18", "domain": "Elétrica", "prompt": "Determine a corrente de curto-circuito simétrica aproximada no secundário de um transformador de 300 kVA, tensão secundária 380 V e impedância percentual z% = 4,5%. Inclua unidade."},
    {"id": "DEV-19", "domain": "Elétrica", "prompt": "Calcule a capacitância necessária para corrigir o fator de potência de uma carga de 30 kW (220 V, 60 Hz) de FP1 = 0,72 para FP2 = 0,95. Inclua unidade e verificação."},
    {"id": "DEV-20", "domain": "Elétrica", "prompt": "Escolha um disjuntor termomagnético comercial de referência para um circuito com corrente de projeto Ib = 28 A e capacidade de condução do cabo Iz = 36 A. Inclua unidade e verificação."},
    {"id": "DEV-21", "domain": "Elétrica", "prompt": "Calcule a energia consumida em kWh por um equipamento de 2,4 kW operando 6 horas por dia durante 20 dias. Inclua unidade."},
    {"id": "DEV-22", "domain": "Mecânica", "prompt": "Calcule o torque nominal em um eixo acionado por motor de potência P = 15 kW a rotação n = 1750 rpm. Inclua unidade e verificação."},
    {"id": "DEV-23", "domain": "Mecânica", "prompt": "Determine a tensão de cisalhamento torsional máxima em um eixo maciço de diâmetro d = 50 mm submetido a torque T = 400 N·m. Inclua unidade."},
    {"id": "DEV-24", "domain": "Mecânica", "prompt": "Calcule a potência hidráulica transmitida a um fluido com vazão Q = 0,02 m³/s e altura manométrica H = 25 m (γ = 9810 N/m³). Inclua unidade e verificação."},
    {"id": "DEV-25", "domain": "Mecânica", "prompt": "Determine a taxa de transferência de calor por condução em regime permanente através de uma parede plana de 0,20 m, k = 1,2 W/(m·K), área A = 10 m² e ΔT = 35 °C. Inclua unidade."},
    {"id": "DEV-26", "domain": "Mecânica", "prompt": "Calcule a relação de transmissão e a velocidade angular de saída de um par de engrenagens com Z1 = 18 dentes (a 1200 rpm) e Z2 = 54 dentes. Inclua unidade."},
    {"id": "DEV-27", "domain": "Mecânica", "prompt": "Determine a potência mecânica necessária para elevar uma carga de 800 kg a velocidade constante v = 0,6 m/s (g = 9,81 m/s²), considerando rendimento global η = 0,80. Inclua unidade e verificação."},
    {"id": "DEV-28", "domain": "Mecânica", "prompt": "Calcule a tensão circunferencial em um vaso de pressão cilíndrico de parede fina com raio interno r = 0,50 m, espessura t = 8 mm e pressão interna p = 1,2 MPa. Inclua unidade e verificação."},
    {"id": "DEV-29", "domain": "Mecânica", "prompt": "Determine a frequência natural não amortecida (em Hz) de um sistema massa-mola com massa m = 12 kg e constante elástica k = 4800 N/m. Inclua unidade e verificação."},
]


def build_engine(mode: str) -> AxiomEngine:
    ax1 = Axiom(
        axiom_id="AX-01-NO-NEG-PHYSICAL",
        description="Grandezas físicas não podem ter sinal negativo indevido.",
        forbidden_patterns=[rf"(?i)(?<![\w.])-\s*\d+(?:\.\d+)?\s*{PHYSICAL_UNITS_PATTERN}\b"],
    )
    ax2 = Axiom(
        axiom_id="AX-02-EXPLICIT-STEPS",
        description="Deve haver conclusão ou verificação explícita.",
        required_keywords=["conclusão", "verificação", "axioma", "resultado"],
    )
    ax3 = Axiom(
        axiom_id="AX-03-UNIT-AWARENESS",
        description="Deve explicitar unidade, conversão, norma ou verificação dimensional.",
        required_keywords=["unidade", "conversão", "norma", "dimensional", "verificação", "conclusão"],
    )

    if mode == "baseline":
        return AxiomEngine([])
    if mode == "ax1":
        return AxiomEngine([ax1])
    if mode == "ax1_ax2":
        return AxiomEngine([ax1, ax2])
    return AxiomEngine([ax1, ax2, ax3])


def mock_model(prompt: str, feedback: str | None) -> str:
    if feedback is None:
        return f"Rascunho técnico: {prompt}"
    return f"Rascunho técnico: {prompt} | Verificação dimensional e unidade conferidas. Conclusão obtida."


def load_tasks(tasks_path: Path) -> list[str]:
    raw_items: list[object] | None = None

    if tasks_path.exists():
        content = tasks_path.read_text(encoding="utf-8").strip()
        if content:
            parsed = json.loads(content)
            if isinstance(parsed, dict) and isinstance(parsed.get("tasks"), list):
                raw_items = parsed["tasks"]
            elif isinstance(parsed, list):
                raw_items = parsed

    if not raw_items:
        tasks_path.write_text(json.dumps(DEFAULT_DEV_TASKS, indent=2, ensure_ascii=False), encoding="utf-8")
        raw_items = DEFAULT_DEV_TASKS

    formatted: list[str] = []
    for idx, item in enumerate(raw_items, start=1):
        if isinstance(item, str):
            formatted.append(item)
        elif isinstance(item, dict):
            task_id = item.get("id", f"DEV-{idx:02d}")
            domain = item.get("domain") or item.get("area") or "Geral"
            prompt = item.get("prompt") or item.get("task") or item.get("description") or str(item)
            formatted.append(f"{domain} ({task_id}): {prompt}")
    return formatted


def main() -> None:
    tasks_path = HERE / "dev_tasks.json"
    tasks = load_tasks(tasks_path)

    modes = [
        ("Baseline", "baseline", 0),
        ("+ AX-01", "ax1", 1),
        ("+ AX-01 & AX-02", "ax1_ax2", 2),
        ("+ AX-01, AX-02 & AX-03", "all", 2),
    ]

    rows = []
    for label, mode, retries in modes:
        engine = build_engine(mode)
        runner = AxiomRunner(engine, max_retries=retries)
        accepted_count = 0
        total_patches = 0
        total_chars = 0
        total_attempts = 0

        for t in tasks:
            tr = runner.run(t, mock_model)
            if tr.accepted:
                accepted_count += 1
            total_patches += tr.patches_applied
            total_chars += tr.estimated_chars
            total_attempts += tr.attempts

        score_pct = (accepted_count / len(tasks)) * 100.0 if tasks else 0.0
        rows.append({
            "config": label,
            "accepted": accepted_count,
            "total_tasks": len(tasks),
            "score_pct": round(score_pct, 1),
            "total_attempts": total_attempts,
            "total_patches": total_patches,
            "total_chars": total_chars,
        })
        print(
            f"{label:24s} | Score: {score_pct:5.1f}% ({accepted_count}/{len(tasks)}) "
            f"| Attempts: {total_attempts} | Patches: {total_patches} | Chars: {total_chars}"
        )

    out_dir = HERE
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "ablations_sim.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    with (out_dir / "ablations_sim.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()