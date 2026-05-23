import asyncio
from google.adk import Runner
from app.agents.orchestrator import orchestrator_agent

async def main():
    print("Testing orchestrator...")
    async for event in Runner().run(orchestrator_agent, "What is the status?"):
        print(getattr(event, 'content', str(event)))

if __name__ == "__main__":
    asyncio.run(main())
