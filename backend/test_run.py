import asyncio
from app.agents.orchestrator import orchestrator_agent

async def main():
    print("Running...")
    try:
        gen = orchestrator_agent.run_async("Hello")
        if hasattr(gen, '__aiter__'):
            async for chunk in gen:
                print("CHUNK:", chunk)
        else:
            print("NOT GENERATOR:", gen)
    except Exception as e:
        print("ERROR:", e)

if __name__ == "__main__":
    asyncio.run(main())
