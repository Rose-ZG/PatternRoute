#有向图编排模块
from langgraph.graph import StateGraph, END
from app.models.state import EduMindState
from app.agents.nodes import orchestrator_node, profile_node, tutor_node

def build_graph():
    workflow=StateGraph(EduMindState)

    workflow.add_node("orchestrator", orchestrator_node)
    workflow.add_node("profile_agent", profile_node)
    workflow.add_node("tutor_agent", tutor_node)

    workflow.set_entry_point("orchestrator")

    def router(state: EduMindState):
        if state.get("next_action")=="update_profile":
            return "profile_agent"
        else:
            return "tutor_agent"

    workflow.add_conditional_edges(
        "orchestrator",
        router,
        {
            "profile_agent": "profile_agent",
            "tutor_agent": "tutor_agent"
        }
    )

    workflow.add_edge("profile_agent", END)
    workflow.add_edge("tutor_agent", END)

    return workflow.compile()

edumind_app=build_graph()