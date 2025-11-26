from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
import asyncio

from stock_analysis_agency.agent import root_agent

APP_NAME = "stock_analysis_agency"
USER_ID = "default"


session_service = InMemorySessionService()

runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)

async def run_session(
    runner_instance: Runner,
    user_queries: list[str] | str = None,
    session_name: str = "default",
):
    print(f"\n ### Session: {session_name}")

    # Get app name from the Runner
    app_name = runner_instance.app_name

    # Attempt to create a new session or retrieve an existing one
    try:
        session = await session_service.create_session(
            app_name=app_name, user_id=USER_ID, session_id=session_name
        )
    except:
        session = await session_service.get_session(
            app_name=app_name, user_id=USER_ID, session_id=session_name
        )

    # Process queries if provided
    if user_queries:
        # Convert single query to list for uniform processing
        if type(user_queries) == str:
            user_queries = [user_queries]

        # Process each query in the list sequentially
        for query in user_queries:
            print(f"\nUser > {query}")

            # Convert the query string to the ADK Content format
            query = types.Content(role="user", parts=[types.Part(text=query)])

            # Stream the agent's response asynchronously
            async for event in runner_instance.run_async(
                user_id=USER_ID, session_id=session.id, new_message=query
            ):
                # Check if the event contains valid content
                if event.content and event.content.parts:
                    # Filter out empty or "None" responses before printing
                    if (
                        event.content.parts[0].text != "None"
                        and event.content.parts[0].text
                    ):
                        print(f"Agent > ", event.content.parts[0].text)
    else:
        print("No queries!")

if __name__ == "__main__":
    asyncio.run(
        run_session(
            runner,
            [
                "How did the alphabet stock close on the 25th of November 2025?",
                "Please summerize the latest news of Alphabet.",
                "What is the price trend for the last month?",
            ],
            "stateful-agentic-session",
        )
    )