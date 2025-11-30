from google.genai import types
from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini

from app.services.agents.agent_protocol import AgentProtocol
from app.services.agents.cycle_agent.prompts import prompt_parser_description, prompt_parser_instruction

class PromptParserAgent(AgentProtocol):
    def __init__(self, model: Gemini):
        self.agent = Agent(
            name="prompt_parser_agent",
            model=model,
            description=prompt_parser_description,
            instruction=prompt_parser_instruction,
            output_key="code",
        )
        

    def get_agent(self):
        return self.agent
