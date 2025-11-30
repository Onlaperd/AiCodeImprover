import os

from google.genai import types
from google.adk.runners import InMemoryRunner

from app.services.agents.agent_runner_protocol import AgentRunnerProtocol
from app.core.exceptions import ResponseNotFoundException 
from app.services.agents.titlegenerator_agent import TitleGeneratorAgent

class TitleGeneratorAgentRunner(AgentRunnerProtocol):

    def __init__(self, google_api_key: str, model: str, retry_config: types.HttpRetryOptions):
        os.environ["GEMINI_API_KEY"] = google_api_key
        self.agent = TitleGeneratorAgent(
            model=model,
            retry_config=retry_config,
        ).get_agent()
        self.runner = InMemoryRunner(agent=self.agent, app_name="agents")
    
    async def generate(self, prompt):
        response = await self.runner.run_debug(prompt, quiet=False)

        for event in response:
            if hasattr(event, "content") and event.content and event.content.parts:
                # collect only text parts
                text_parts = [part.text for part in event.content.parts if hasattr(part, "text") and part.text]
                if not text_parts:
                    continue
                
                return "\n".join(text_parts)

        raise ResponseNotFoundException("no text response was found in the response list")


    def get_runner(self):
        return self.runner
