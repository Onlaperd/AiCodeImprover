import os

from google.genai import types
from google.adk.runners import InMemoryRunner
from google.adk.models.google_llm import Gemini

from app.services.agents.agent_runner_protocol import AgentRunnerProtocol
from app.core.exceptions import ResponseNotFoundException 
from app.services.agents.cycle_agent import CycleAgent

class CycleAgentRunner(AgentRunnerProtocol):

    def __init__(self, google_api_key: str, model: str, retry_config: types.HttpRetryOptions):
        self.model = Gemini(
            model_name=model,
            retry_options=retry_config,
        )
        os.environ["GEMINI_API_KEY"] = google_api_key
        self.agent = CycleAgent(
            model=self.model,
            initial_prompt="prompt_will_be_set_later",
        ).get_agent()
        
        self.runner = InMemoryRunner(agent=self.agent, app_name="agents")
    
    async def generate(self, prompt):
        self.runner.agent = CycleAgent(
            model=self.model,
            initial_prompt=prompt,
        ).get_agent()

        response = await self.runner.run_debug(prompt, quiet=False)

        for event in response:
            if hasattr(event, "content") and event.content and event.content.parts:
                # collect only text parts
                text_parts = [part.text for part in event.content.parts if hasattr(part, "text") and part.text]
                if not text_parts:
                    continue

                text_response = "\n".join(text_parts)
                return text_response

        raise ResponseNotFoundException("no text response was found in the response list")


    def get_runner(self):
        return self.runner
