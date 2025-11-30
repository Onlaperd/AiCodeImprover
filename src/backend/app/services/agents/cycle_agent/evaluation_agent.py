from google.genai import types
from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini

from app.services.agents.agent_protocol import AgentProtocol
from app.services.agents.cycle_agent.prompts import evaluation_agent_description, evaluation_agent_instruction



class EvaluationAgent(AgentProtocol):
    def __init__(self, initial_prompt: str, model: Gemini):
        self.agent = Agent(
            name="evaluation_agent",
            model=model,
            description=evaluation_agent_description,
            instruction=evaluation_agent_instruction % initial_prompt,
            output_key="evaluation",
        )

    def get_agent(self):
        return self.agent