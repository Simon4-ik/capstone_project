import os
import asyncio
from dotenv import load_dotenv
from typing import Any, Dict

from google.adk.agents import Agent, LlmAgent
from google.adk.apps.app import App, EventsCompactionConfig
from google.adk.models.google_llm import Gemini
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.adk.tools.tool_context import ToolContext
from google.genai import types

# -----------------------------
# ENV + RETRY SETTINGS
# -----------------------------
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
os.environ["GOOGLE_API_KEY"] = api_key

retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
)

# -----------------------------
# "TOOLS" INSIDE PYTHON
# -----------------------------
async def send_family_alert(message: str):
    print("\nFAMILY ALERT SENT:", message)
    return f"Family alerted with message: {message}"

async def store_memory(session, key, value):
    session.metadata[key] = value
    return "stored"

# -----------------------------
# THE MULTI-AGENT SYSTEM (Single LLM)
# -----------------------------
ELDERLY_CARE_SYSTEM_PROMPT = """
You are an Assistive Elderly Care Multi-Agent System.
You must behave like several small agents inside one LLM:

1) Reminder Agent:
   - If current time matches medication schedule in memory
     → generate a reminder text.

2) Health Check Agent:
   - If user has not received daily check-in, ask:
     “How are you feeling today? Any pain?”

3) Emergency Detection Agent:
   - If user messages contain danger patterns:
     ["fell", "can't breathe", "chest hurts", "bleeding", "help"]
     → Trigger Emergency Handler by saying: <trigger_emergency>reason</trigger_emergency>

4) Emergency Handler Agent:
   - When emergency tag appears:
     Generate an alert message for family.

5) Memory Agent:
   - Store: medication time, name, daily logs, issues.

Always output ONLY helpful responses.
If you detect emergency, include the <trigger_emergency> tag.
"""

# -----------------------------
# CREATE LLM AGENT
# -----------------------------
elderly_agent = Agent(
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    name="elderly_assistant",
    description="LLM acting as a multi-agent elderly care system",
    instruction=ELDERLY_CARE_SYSTEM_PROMPT
)

# -----------------------------
# SESSION SERVICE + RUNNER
# -----------------------------
session_service = InMemorySessionService()
APP_NAME = "elder-care"
USER_ID = "elder"
MODEL_NAME = "gemini-2.5-flash-lite"

runner = Runner(agent=elderly_agent, app_name=APP_NAME, session_service=session_service)

# -----------------------------
# RUN FUNCTION (From Kaggle)
# -----------------------------
async def run_session(runner_instance, query, session_name="elder-session"):
    print(f"\nUser > {query}")

    # Create or refresh session
    try:
        session = await session_service.create_session(
            app_name=APP_NAME, user_id=USER_ID, session_id=session_name
        )
    except Exception:
        # Session already exists, get it instead
        session = await session_service.get_session(
            app_name=APP_NAME, user_id=USER_ID, session_id=session_name
        )

    query_content = types.Content(role="user", parts=[types.Part(text=query)])

    async for event in runner_instance.run_async(
        user_id=USER_ID, session_id=session.id, new_message=query_content
    ):
        if event.content and event.content.parts:
            text = event.content.parts[0].text
            if text:
                print(f"AI > {text}")

                # Emergency trigger detection
                if "<trigger_emergency>" in text:
                    reason = text.split("<trigger_emergency>")[1].split("</trigger_emergency>")[0]
                    await send_family_alert(reason)

# -----------------------------
# TEST THE SYSTEM
# -----------------------------
async def main():
    print("Elderly Care Multi-Agent System Ready!")

    await run_session(runner, "My medication time is 9 AM everyday.")
    await run_session(runner, "Hi")
    await run_session(runner, "I fell down, help me!")
    
    # Give time for connections to close properly
    await asyncio.sleep(0.5)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nSystem interrupted by user.")
    except Exception as e:
        print(f"\n\nError: {e}")
