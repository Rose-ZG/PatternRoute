#智能体节点逻辑（包含了调度器、画像更新、答疑三个核心节点的Prompt和解析逻辑）
import json
import re
from langchain_core.messages import HumanMessage, AIMessage
from app.core.spark__llm import get_spark_llm
from app.models.state import EduMindState
from app.services.rag_service import search_knowledge

llm = get_spark_llm()

#工具函数：从LLM输出中提取JSON
def extract_json(text: str) -> dict:
    match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except:
            pass
    return {}

def orchestrator_node(state: EduMindState):
    """调度器：判断用户意图"""
    last_message = state["messages"][-1].content
    prompt = f"""
    你是一个学习平台的智能路由系统。请分析用户输入："{last_message}"

    分类规则：
    - 如果用户提到了个人专业、背景、学习时间、学习目标、基础情况，或者只是简单的打招呼，请选择 [A]。
    - 如果用户提出了具体的学术问题（如：什么是数组、怎么左旋、帮我讲讲二叉树），请选择 [B]。

    回复要求：只需回复字母 A 或 B。
    """
    response = llm.invoke([HumanMessage(content=prompt)]).content.strip()
    # 增加鲁棒性处理：提取第一个字母
    match = re.search(r'[A-B]', response)
    decision = match.group(0) if match else "A"

    next_action = "update_profile" if decision == "A" else "answer_question"
    return {"next_action": next_action}

def profile_node(state: EduMindState):
    """画像智能体：更新学生画像"""
    last_message = state["messages"][-1].content
    current_profile = state.get("profile", {})

    prompt = f"""
    你是一个学生画像分析助手。请从用户输入中提取有助于建立学习画像的信息。
    现有画像：{json.dumps(current_profile, ensure_ascii=False)}
    用户输入："{last_message}"

    请提取并更新画像，严格输出 JSON 格式。包含以下字段（若无新信息则保持现有值，若未提及则留空）：
    knowledge_base, cognitive_style, learning_goal, weak_points, learning_pace, academic_background
    """
    response_text = llm.invoke([HumanMessage(content=prompt)]).content
    updated_profile = extract_json(response_text)

    if not updated_profile:  # 如果提取失败，保持原样
        updated_profile = current_profile

    return {"profile": updated_profile,
            "messages": [AIMessage(content="我已经记录了您的学习情况，请问有什么具体的技术问题我可以帮您？")]}


def tutor_node(state: EduMindState):
    """答疑智能体：结合画像与 RAG"""
    last_message = state["messages"][-1].content
    profile = state.get("profile", {})
    context = search_knowledge(last_message)

    prompt = f"""
    你是一个《数据结构与算法》辅导老师。学生画像：{json.dumps(profile, ensure_ascii=False)}
    参考资料：{context}

    任务：
    1. 解答问题："{last_message}"
    2. 解答后，必须出一条【随堂小测】题目来巩固。

    请严格按照此格式回复：
    解答内容...

    ```json
    {{
      "type": "choice",
      "question": "题目内容",
      "options": ["A. xx", "B. xx", "C. xx", "D. xx"],
      "answer": "正确选项",
      "explanation": "解析内容"
    }}
    ```
    """
    full_response = llm.invoke([HumanMessage(content=prompt)]).content

    # 提取 JSON 并更新到 state
    quiz_data = extract_json(full_response)
    clean_text = re.sub(r"```json.*?```", "", full_response, flags=re.DOTALL)

    # 关键：返回消息的同时，显式返回 current_quiz
    return {
        "messages": [AIMessage(content=clean_text)],
        "current_quiz": quiz_data  # 确保这个值进了 state
    }