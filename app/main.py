from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from app.agents.graph import edumind_app

app = FastAPI(title="EduMind API", description="AI 个性化学习智能体平台")


class ChatRequest(BaseModel):
    user_id: str
    message: str
    # 实际应用中需传入历史画像，这里简化


@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    # 1. 构造初始输入状态
    initial_state = {
        "messages": [HumanMessage(content=request.message)],
        # 如果数据库中有画像，这里读取并注入
        "profile": {},
    }

    # 2. 运行 LangGraph (使用 invoke 进行一次完整图执行)
    # 对于生产环境，为了打字机效果，应该使用 edumind_app.astream()
    final_state = edumind_app.invoke(initial_state, {"configurable": {"thread_id": request.user_id}})

    # 3. 提取 AI 的最后一条回复和更新后的画像
    last_message = final_state["messages"][-1].content
    current_profile = final_state.get("profile", {})

    return {
        "response": last_message,
        "updated_profile": current_profile
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)