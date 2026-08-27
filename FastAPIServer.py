from fastapi import FastAPI
from pydantic import BaseModel
from AICodeAssistant import run_agent

app = FastAPI()

class ChatRequest(BaseModel):
    messages: list[dict]

@app.post("/v1/chat/completions")
def chat(request: ChatRequest):

    user_message = request.messages[-1]["content"]
   
    response = run_agent(user_message)

    content = response

    result = {
        "id": "chatcmpl-local",
        "object": "chat.completion",
        "created": 0,
        "model": "qwen2.5-coder:7b",
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": content
                },
                "finish_reason": "stop"
            }
        ]
    }

    return result