# LangGraph的State和6维画像定义

from typing import TypedDict, Annotated, List, Optional
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class StudentProfile(TypedDict, total=False):
    knowledge_base: str       # 知识基础
    cognitive_style: str      # 认知风格
    learning_goal: str        # 学习目标
    weak_points: str          # 易错点
    learning_pace: str        # 学习节奏
    academic_background: str  # 专业背景

class EduMindState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]
    profile: StudentProfile
    next_action: str          # 路由标记: 'update_profile' 或 'answer_question'
    current_quiz: Optional[dict]