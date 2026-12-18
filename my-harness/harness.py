from __future__ import annotations

from typing import Any, Dict, List

from serve import create_service


def run_harness(tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    service = create_service()
    results: List[Dict[str, Any]] = []
    for task in tasks:
        results.append(service.handle_task(task))
    return results


if __name__ == "__main__":
    sample_tasks = [
        {"prompt": "Estrutural: esforço axial de -120 kN em pilar de concreto"},
        {"prompt": "Elétrica: queda de tensão de -12 V em circuito de 220 V com conclusão"},
        {"prompt": "Mecânica: potência de 15 kW e rotação de 1800 rpm com verificação"},
    ]
    for idx, res in enumerate(run_harness(sample_tasks), start=1):
        print(f"=== Tarefa {idx} ===")
        print("OK:", res["ok"], "| Tentativas:", res["attempts"])
        print("Histórico:", res["history"])
        print("Saída:\n", res["output"])
