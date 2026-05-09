from fastapi import APIRouter
from pydantic import BaseModel

from app.graph.workflow_graph import graph

router = APIRouter()


class RequirementRequest(BaseModel):
    requirement: str


@router.post("/run-workflow")
def run_workflow(request: RequirementRequest):

    result = graph.invoke({
        "user_requirement": request.requirement
    })

    return result