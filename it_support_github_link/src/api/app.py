from __future__ import annotations

from typing import Any, Dict

from fastapi import FastAPI
from pydantic import BaseModel

from src.core.orchestrator import SupportOrchestrator


app = FastAPI(title="Multi-Agent IT Support System")
orchestrator = SupportOrchestrator()


class SupportRequest(BaseModel):
    user_id: str
    message: str


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/support")
def support(req: SupportRequest) -> Dict[str, Any]:
    state = orchestrator.handle(req.user_id, req.message)
    return {
        "response": state["final_response"],
        "intent": state.get("intent"),
        "retrieved_context": state.get("retrieved_context", []),
        "automated_result": state.get("automated_result", {}),
        "trace": state.get("trace", []),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.api.app:app", host="0.0.0.0", port=8000, reload=False)
