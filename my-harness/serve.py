from __future__ import annotations

import os
from typing import Any, Dict

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from axiom_engine import AxiomEngine
from axiom_runner import AxiomRunner, RunTrace

DEFAULT_MODEL = os.getenv("MODEL_API", "google-cloud/gemini-3.8-flash")


class AgentService:
    """Camada de serviço exposta para o harness."""

    def __init__(self, model_api: str = DEFAULT_MODEL) -> None:
        self.model_api = model_api
        self.engine = AxiomEngine()
        self.runner = AxiomRunner(self.engine, max_retries=2)

    def health_status(self) -> Dict[str, Any]:
        return {
            "status": "ok",
            "service": "AgentService",
            "model_api": self.model_api,
        }

    def _draft_response(self, prompt: str, feedback: str | None) -> str:
        # Gerador base determinístico para testes locais; em produção pode integrar com o modelo configurado.
        if feedback is None:
            return f"Processando solicitação: {prompt}"
        return f"{prompt}\n\n[Feedback aplicado]: {feedback}\nResultado validado por axioma."

    def handle_task(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        prompt = str(payload.get("prompt", "")).strip()
        if not prompt:
            return {"ok": False, "error": "Campo 'prompt' vazio."}

        trace: RunTrace = self.runner.run(prompt=prompt, generator_fn=self._draft_response)
        return {
            "ok": trace.accepted,
            "model_api": self.model_api,
            "attempts": trace.attempts,
            "output": trace.final_output,
            "history": trace.history,
        }


def create_service() -> AgentService:
    return AgentService()


service = create_service()
app = FastAPI(title="PLE Axiom Harness Server", version="0.1.0")


@app.get("/health")
def health() -> Dict[str, Any]:
    return service.health_status()


@app.post("/run")
async def run_endpoint(payload: Dict[str, Any]) -> JSONResponse:
    result = service.handle_task(payload)
    status_code = 400 if result.get("ok") is False and "error" in result else 200
    return JSONResponse(status_code=status_code, content=result)