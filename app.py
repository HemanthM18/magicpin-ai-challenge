import time
from datetime import datetime
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

START_TIME = time.time()

contexts = {}


@app.get("/v1/healthz")
def healthz():
    return {
        "status": "ok",
        "uptime_seconds": int(time.time() - START_TIME)
    }


@app.get("/v1/metadata")
def metadata():
    return {
        "team_name": "Merchant Engagement Assistant",
        "version": "1.0",
        "approach": "Rule Based Messaging"
    }


class ContextRequest(BaseModel):
    scope: str
    context_id: str
    version: int
    payload: dict[str, Any]
    delivered_at: str


@app.post("/v1/context")
def store_context(data: ContextRequest):
    key = (data.scope, data.context_id)

    contexts[key] = {
        "version": data.version,
        "payload": data.payload
    }

    return {
        "accepted": True,
        "stored_at": datetime.utcnow().isoformat()
    }


class TickRequest(BaseModel):
    now: str
    available_triggers: list[str] = []


@app.post("/v1/tick")
def tick(data: TickRequest):

    actions = []

    for trigger_id in data.available_triggers:

        actions.append({
            "conversation_id": f"conv_{trigger_id}",
            "merchant_id": "merchant_demo",
            "trigger_id": trigger_id,
            "send_as": "assistant",
            "body": "I found an opportunity to improve customer engagement.",
            "cta": "YES/STOP",
            "suppression_key": trigger_id,
            "rationale": "Generated from trigger context."
        })

    return {"actions": actions}


class ReplyRequest(BaseModel):
    conversation_id: str
    message: str
    turn_number: int


@app.post("/v1/reply")
def reply(data: ReplyRequest):

    text = data.message.lower()

    if "yes" in text:
        return {
            "action": "send",
            "body": "Great! I will prepare recommendations for you.",
            "cta": "open_ended",
            "rationale": "Positive intent detected."
        }

    if "stop" in text:
        return {
            "action": "end",
            "rationale": "User opted out."
        }

    return {
        "action": "send",
        "body": "Thank you for your response.",
        "cta": "open_ended",
        "rationale": "Continuing conversation."
    }