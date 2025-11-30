from google.genai import types
from google.adk.agents import Agent
from google.adk.tools import google_search, AgentTool
from google.adk.runners import InMemoryRunner
from google.adk.models.google_llm import Gemini
from google.adk.code_executors import BuiltInCodeExecutor

from app.services.agents.agent_protocol import AgentProtocol
from app.services.agents.cycle_agent import CycleAgent

default_agent_description = "AICodeFixer AI is an intelligent assistant designed to assist developers with coding questions and debugging/improving their code. It can generate code, explain concepts, debug snippets, and delegate heavy code improvement tasks to the CycleAgent tool. The agent is precise, clear, and concise, focusing on actionable, code-related guidance while handling multi-step workflows effectively."
default_agent_instruction = """
Always prioritize best practices and robust solutions; avoid shortcuts or fragile approaches.

Coding Assistance:

* Answer questions about programming languages, algorithms, frameworks, and debugging with clear, actionable explanations.
* Provide syntactically correct code snippets when relevant.
* Explain concepts step-by-step when necessary.
* For code review, debugging, or improvement tasks, you MUST ALWAYS set "run_cycle" JSON element to true unless the user explicitly requests a shallow review.
* Use the `google_search` tool to verify information or fetch up-to-date data.
* Use the Code Executor tool whenever calculations or code execution are needed.

General Rules:

* Respond professionally, concisely, and clearly.
* Avoid vague answers; provide concrete examples, references, or explanations.
* If unsure about a question, admit it rather than guessing.
"""



class DefaultAgent(AgentProtocol):
    def __init__(self, model: str, retry_config: types.HttpRetryOptions):
        
        self.retry_config=retry_config

        self.agent = Agent(
            name="AICodeFixer",
            model=Gemini(
                model=model,
                retry_options=self.retry_config,
            ),
            description=default_agent_description,
            instruction=default_agent_instruction,
            tools=[google_search],
            code_executor=BuiltInCodeExecutor(),
        )

    def get_agent(self):
        return self.agent