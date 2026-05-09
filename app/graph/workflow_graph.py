from typing import TypedDict
from langgraph.graph import StateGraph, END

from app.agents.planner_agent import planner_agent
from app.agents.code_generator_agent import code_generator_agent
from app.agents.execution_agent import execution_agent
from app.agents.debugging_agent import debugging_agent
from app.agents.validator_agent import validator_agent


class WorkflowState(TypedDict):

    user_requirement: str
    plan: dict
    generated_files: list
    project_path: str
    execution_logs: dict
    debug_logs: list
    validation_report: dict
    execution_success: bool


def planner_node(state):

    plan = planner_agent(state["user_requirement"])

    return {
        "plan": plan
    }


def codegen_node(state):

    result = code_generator_agent(state["plan"])

    return result


def execution_node(state):

    return execution_agent(state["project_path"])


def debugging_node(state):

    return debugging_agent(state["execution_logs"])


def validator_node(state):

    return validator_agent(state["project_path"])


workflow = StateGraph(WorkflowState)

workflow.add_node("planner", planner_node)
workflow.add_node("codegen", codegen_node)
workflow.add_node("executor", execution_node)
workflow.add_node("debugger", debugging_node)
workflow.add_node("validator", validator_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "codegen")
workflow.add_edge("codegen", "executor")

workflow.add_conditional_edges(
    "executor",
    lambda state: "success" if state["execution_success"] else "failed",
    {
        "success": "validator",
        "failed": "debugger"
    }
)

workflow.add_edge("debugger", "validator")

workflow.add_edge("validator", END)

graph = workflow.compile()