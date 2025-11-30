import os
import re
import json

from google.genai import types
from google.adk.runners import InMemoryRunner
from google.adk.sessions.database_session_service import DatabaseSessionService
from google.adk.runners import Runner

from google.adk.agents import Agent, LlmAgent
from google.adk.apps.app import App, EventsCompactionConfig
from google.adk.models.google_llm import Gemini
from google.adk.sessions import DatabaseSessionService
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.adk.tools.tool_context import ToolContext
from google.genai import types


from app.services.agents.agent_runner_protocol import AgentRunnerProtocol
from app.core.exceptions import ResponseNotFoundException 
from app.services.agents.default_agent import DefaultAgent

USER_ID = "default_user" # we won't have multiple users because this is a local app

class DefaultAgentRunner(AgentRunnerProtocol):

    def __init__(self, google_api_key: str, model: str, retry_config: types.HttpRetryOptions, sqlite_db_path: str):
        os.environ["GEMINI_API_KEY"] = google_api_key
        self.agent = DefaultAgent(
            model=model,
            retry_config=retry_config,
        ).get_agent()

        self.app = App(
            name="agents",
            root_agent=self.agent
        )

        self.session_service = DatabaseSessionService(db_url=sqlite_db_path)
        self.runner = Runner(app=self.app, session_service=self.session_service)


    async def generate(
        self,
        prompt: str,
        session_name: str,
    ):
        app_name = self.runner.app_name

        try:
            session = await self.session_service.create_session(
                app_name=app_name, user_id=USER_ID, session_id=session_name
            )
        except:
            session = await self.session_service.get_session(
                app_name=app_name, user_id=USER_ID, session_id=session_name
            )

        query = types.Content(role="user", parts=[types.Part(text=prompt)])

        async for event in self.runner.run_async(
            user_id=USER_ID, session_id=session.id, new_message=query
        ):
            if hasattr(event, "content") and event.content and event.content.parts:
                # collect only text parts
                text_parts = [part.text for part in event.content.parts if hasattr(part, "text") and part.text]
                if not text_parts:
                    continue
                
                return "\n".join(text_parts)
    
    async def get_all_session_ids(self):
        all_sessions = await self.session_service.get_all_sessions(app_name=self.runner.app_name, user_id=USER_ID)

        session_ids = [session.id for session in all_sessions]

        return session_ids

    def get_runner(self):
        return self.runner
