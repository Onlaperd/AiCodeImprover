from google.adk.agents import Agent, SequentialAgent
from google.adk.models.google_llm import Gemini
from google.adk.code_executors import BuiltInCodeExecutor
from google.genai import types

from app.services.agents.agent_protocol import AgentProtocol
from app.services.agents.cycle_agent.evaluation_agent import EvaluationAgent
from app.services.agents.cycle_agent.prompt_parser_agent import PromptParserAgent
from app.services.agents.cycle_agent.prompts import *

class CycleAgent(AgentProtocol):
    def __init__(self, initial_prompt: str, model: Gemini, max_iterations: int = 7):
        self.intial_prompt = initial_prompt

        self.prompt_parser_agent = PromptParserAgent(model=model).get_agent()
        self.evaluation_agent = EvaluationAgent(initial_prompt=initial_prompt, model=model).get_agent()
        self.vulnerabilities_finder_agent = Agent(
            name="vulnerabilities_finder_agent",
            model=model,
            description=vulnerabilities_finder_agent_description,
            instruction=vulnerabilities_finder_agent_instruction,
            output_key="vulnerabilities_report",
            code_executor=BuiltInCodeExecutor(),
        )

        self.code_fixer_agent = Agent(
            name="code_fixer_agent",
            model=model,
            description=code_fixer_agent_description,
            instruction=code_fixer_agent_instruction,
            output_key="fixed_code",
        )

        self.code_polisher_agent = Agent(
            name="code_polisher_agent",
            model=model,
            description=code_polisher_agent_description,
            instruction=code_polisher_agent_instruction,
            output_key="code",
        )
        
        
        self.agent_pipeline = SequentialAgent(
            name="CycleAgent",
            sub_agents=[self.prompt_parser_agent, self.vulnerabilities_finder_agent, self.code_fixer_agent, self.code_polisher_agent, self.evaluation_agent],
        )

    def get_agent(self):
        return self.agent_pipeline
