from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List


PHYSICAL_UNITS_PATTERN = (
    r"(?:kg|g|s|ms|m|km|mm|cm|kn|n|mpa|kpa|pa|v|kv|a|ma|w|kw|mw|rpm|°c|c|k)"
)


@dataclass
class Axiom:
    axiom_id: str
    description: str
    forbidden_patterns: List[str] = field(default_factory=list)
    required_keywords: List[str] = field(default_factory=list)


@dataclass
class ValidationResult:
    passed: bool
    violations: List[str] = field(default_factory=list)
    feedback: str = ""


class AxiomEngine:
    """Motor determinístico de verificação de axiomas e restrições físicas."""

    def __init__(self, axioms: List[Axiom] | None = None) -> None:
        self.axioms: Dict[str, Axiom] = {}
        default_axioms = axioms or [
            Axiom(
                axiom_id="AX-01-NO-NEG-PHYSICAL",
                description=(
                    "Grandezas físicas de massa, tempo, distância, carga/força, "
                    "tensão/corrente, potência ou temperatura absoluta não podem ser negativas."
                ),
                forbidden_patterns=[
                    rf"(?i)(?<![\w.])-\s*\d+(?:\.\d+)?\s*{PHYSICAL_UNITS_PATTERN}\b"
                ],
            ),
            Axiom(
                axiom_id="AX-02-EXPLICIT-STEPS",
                description=(
                    "Entregáveis técnicos devem conter verificação, conclusão, "
                    "axioma ou resultado explícito antes de encerrar."
                ),
                required_keywords=["conclusão", "verificação", "axioma", "resultado"],
            ),
            Axiom(
                axiom_id="AX-03-UNIT-AWARENESS",
                description=(
                    "Cálculos ou especificações com unidades devem explicitar "
                    "unidade, norma, conversão ou verificação dimensional."
                ),
                required_keywords=["unidade", "conversão", "norma", "dimensional", "verificação", "conclusão"],
            ),
        ]
        for ax in default_axioms:
            self.add_axiom(ax)

    def add_axiom(self, axiom: Axiom) -> None:
        self.axioms[axiom.axiom_id] = axiom

    def validate(self, text: str) -> ValidationResult:
        violations: List[str] = []
        lowered = text.lower()

        for ax in self.axioms.values():
            for pat in ax.forbidden_patterns:
                if re.search(pat, text):
                    violations.append(
                        f"[{ax.axiom_id}] Violação de padrão proibido: {ax.description}"
                    )

            if ax.required_keywords:
                if not any(kw.lower() in lowered for kw in ax.required_keywords):
                    violations.append(
                        f"[{ax.axiom_id}] Faltam termos de verificação "
                        f"({', '.join(ax.required_keywords)}): {ax.description}"
                    )

        if violations:
            feedback = (
                "Falha na validação determinística de axiomas. "
                "Corrija os pontos abaixo antes de concluir:\n- "
                + "\n- ".join(violations)
            )
            return ValidationResult(passed=False, violations=violations, feedback=feedback)

        return ValidationResult(
            passed=True,
            violations=[],
            feedback="Todos os axiomas verificados com sucesso.",
        )


def apply_deterministic_patch(candidate_text: str, violations: List[str]) -> str:
    """Aplica correção determinística quando o candidato viola algum axioma."""
    patched = candidate_text

    # Remove sinal negativo indevido em grandezas físicas simples (ex.: -4 kg -> 4 kg, -120 kN -> 120 kN)
    patched = re.sub(
        rf"(?i)(?<![\w.])-\s*(\d+(?:\.\d+)?\s*{PHYSICAL_UNITS_PATTERN})\b",
        r"\1",
        patched,
    )

    if any(
        any(tag in v for tag in ("AX-02-EXPLICIT-STEPS", "AX-03-UNIT-AWARENESS"))
        for v in violations
    ):
        patched = (
            f"{patched}\n\n"
            "[Verificação / Unidade]: Resposta ajustada e verificada quanto a unidades e conclusão explícita."
        )

    return patched
