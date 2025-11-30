from google.genai import types
from google.adk import Agent
from google.adk.models.google_llm import Gemini

from app.services.agents.agent_protocol import AgentProtocol

instruction_prompt = """
You are a creative AI assistant. Your task is to generate a unique, catchy, and relevant title
for a conversation based solely on the first message from the user. The title should be:
- Short and memorable
- Reflective of the message content or tone
- Imaginative, avoiding generic phrases
- treat eaqch title as a standalone entity without referencing previous titles

Input: The first user message as a string.
Output: A single string representing the conversation title.
"""

description_prompt = """
This AI agent analyzes the user's opening message and invents a conversation title that captures
the essence, mood, or theme of the message. It uses creativity and wordplay to make the title
stand out while remaining contextually relevant. The output is concise and readable.
"""


class TitleGeneratorAgent(AgentProtocol):
    def __init__(self, model: str, retry_config: types.HttpRetryOptions):
        self.agent = Agent(
            name="title_generator_agent",
            model=Gemini(
                model=model,
                retry_options=retry_config,
            ),
            description="Generates a consise title for converstation",
            instruction="""
            Given the following userprompt generate a concise title that for the whole conversation. The title should be no more than 10 words.
            RESPOND ONLY WITH THE TITLE AND NOTHING ELSE. IF YOU DON'T KNOW WHAT TITLE TO GIVE, RESPOND WITH 'UNTITLED'.
            """,
        )

    def get_agent(self):
        return self.agent