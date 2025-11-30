from fastapi import APIRouter, Depends

from app.schemas.generate_schema import GenerateSchema
from app.api.dependencies.providers.agent_router_provider import get_default_agent, get_cycle_agent, get_title_generator_agent
from app.services.agents.agent_runner_protocol import AgentRunnerProtocol
from app.schemas.default_generate_schema import DefaultGenerateSchema

agent_router = APIRouter(prefix="/agent", tags=["agent"])


@agent_router.post("/generate")
async def generate(
        generate_schema: DefaultGenerateSchema,
        ai_agent: AgentRunnerProtocol = Depends(get_default_agent)
    ):
    response = await ai_agent.generate(generate_schema.prompt, generate_schema.session_id)

    return {"response": response}

@agent_router.post("/run-cycle")
async def run_cycle(
        generate_schema: GenerateSchema,
        ai_agent: AgentRunnerProtocol = Depends(get_cycle_agent)
    ):
    response = await ai_agent.generate(generate_schema.prompt)
    return {"response": response}

@agent_router.post("/generate-title")
async def generate_title(
        generate_schema: GenerateSchema,
        ai_agent: AgentRunnerProtocol = Depends(get_title_generator_agent)
    ):
    response = await ai_agent.generate(generate_schema.prompt)
    return {"response": response}
