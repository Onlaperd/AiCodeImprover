from google.genai import types

from app.services.agents.default_agent_runner import DefaultAgentRunner
from app.services.agents.cycle_agent_runner import CycleAgentRunner
from app.services.agents.titlegenerator_agent_runner import TitleGeneratorAgentRunner
from app.core.config import settings

retry_config=types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

default_agent = DefaultAgentRunner(
        google_api_key = settings.google_api_key,
        model = settings.default_gemini_model,
        sqlite_db_path = settings.sqlite_db_path,
        retry_config = retry_config,
    )

cycle_agent = CycleAgentRunner(
        google_api_key = settings.google_api_key,
        model = settings.cycle_gemini_model,
        retry_config = retry_config,
    )

title_generator_agent = TitleGeneratorAgentRunner(
        google_api_key = settings.google_api_key,
        model = settings.default_gemini_model,
        retry_config = retry_config,
    )


def get_default_agent():
    return default_agent

def get_cycle_agent():
    return cycle_agent

def get_title_generator_agent():
    return title_generator_agent