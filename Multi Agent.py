import os
import asyncio
from google.adk.agents import Agent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
import google.generativeai as genai

# Assigning the api key for the model
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Configure the retry to handle unexpected hurdles
retry_con = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[420, 500, 503, 504]
)

# Research Agent
research_agent = Agent(
    name="ResearchAgent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_con
    ),
    instruction="""You are a specialized research agent. Your only job is to use the
    google_search tool to find 2-3 pieces of relevant information on the given topic 
    and present the findings with citations.""",
    tools=[google_search],
    output_key="research_findings",
)

# Summarizer Agent
summarizer_agent = Agent(
    name="SummarizerAgent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_con
    ),
    instruction="""Read the provided research findings: {research_findings}
Create a concise summary as a bulleted list with 3-5 key points.""",
    output_key="final_summary",
)

# Root Coordinator Agent
root_agent = Agent(
    name="ResearchCoordinator",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_con
    ),
    instruction="""You are a research coordinator. Your goal is to answer the user's query by orchestrating a workflow.
                1. First, you MUST call the `ResearchAgent` tool to find relevant information on the topic provided by the user.
                2. Next, after receiving the research findings, you MUST call the `SummarizerAgent` tool to create a concise summary.
                3. Finally, present the final summary clearly to the user as your response.""",
    tools=[AgentTool(research_agent), AgentTool(summarizer_agent)],
)

runner = InMemoryRunner(agent=root_agent)

async def main():
    while True:
        user_input = input("User: ")
        if user_input.strip().lower() == "exit":
            break
        response = await runner.run_debug(user_input)

if __name__ == "__main__":
    asyncio.run(main())
