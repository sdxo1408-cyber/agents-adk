from google.adk.agents import Agent
from .tools import open_website      # ← import from tools.py

root_agent = Agent(
    name="browser_agent",
    model="gemini-2.5-flash",
    description="An agent that can open websites and read their content.",
    instruction=(
        "You are a helpful agent. When asked to open or visit a website, "
        "use the open_website tool. Always pass the full URL including https://"
    ),
    tools=[open_website],
)