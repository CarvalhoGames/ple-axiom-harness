from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, List

from axiom_engine import AxiomEngine, apply_deterministic_patch


@dataclass
class RunTrace:
    prompt: str
    attempts: int
    accepted: bool
    final_output: str
    history: List[str]
    patches_applied: int = 0
    estimated_chars: int = 0
    violations_seen: List[str] = field(default_factory=list)


class AxiomRunner:
    """Executa um ciclo de tentativa -> validação por axiomas -> patch/feedback."""

    def __init__(self, engine: AxiomEngine, max_retries: int = 2) -> None:
        self.engine = engine
        self.max_retries = max_retries

    def run(self, prompt: str, generator_fn: Callable[[str, str | None], str]) -> RunTrace:
        feedback: str | None = None
        history: List[str] = []
        violations_seen: List[str] = []
        patches_applied = 0
        total_chars = 0
        current_output = ""

        for attempt in range(1, self.max_retries + 2):
            current_output = generator_fn(prompt, feedback)
            total_chars += len(current_output)
            result = self.engine.validate(current_output)

            if result.passed:
                history.append(f"Tentativa {attempt}: APROVADO")
                return RunTrace(
                    prompt=prompt,
                    attempts=attempt,
                    accepted=True,
                    final_output=current_output,
                    history=history,
                    patches_applied=patches_applied,
                    estimated_chars=total_chars,
                    violations_seen=violations_seen,
                )

            violations_seen.extend(result.violations)
            history.append(f"Tentativa {attempt}: REPROVADO -> {result.feedback}")

            patched_output = apply_deterministic_patch(current_output, result.violations)
            if patched_output != current_output:
                patches_applied += 1
                current_output = patched_output
                total_chars += len(current_output)

            recheck = self.engine.validate(current_output)
            if recheck.passed:
                history.append(f"Tentativa {attempt} (patch): APROVADO")
                return RunTrace(
                    prompt=prompt,
                    attempts=attempt,
                    accepted=True,
                    final_output=current_output,
                    history=history,
                    patches_applied=patches_applied,
                    estimated_chars=total_chars,
                    violations_seen=violations_seen,
                )

            feedback = recheck.feedback

        return RunTrace(
            prompt=prompt,
            attempts=self.max_retries + 1,
            accepted=False,
            final_output=current_output,
            history=history,
            patches_applied=patches_applied,
            estimated_chars=total_chars,
            violations_seen=violations_seen,
        )
