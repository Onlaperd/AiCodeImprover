from typing import Protocol

from google.adk.runners import Runner

class AgentRunnerProtocol(Protocol):

    async def generate(self, prompt: str): ...
    def get_runner(self) -> Runner: ...