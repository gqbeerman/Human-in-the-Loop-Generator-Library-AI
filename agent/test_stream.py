import asyncio
import os
from agent import rag_agent
from state import RAGState
from pydantic_ai.ag_ui import StateDeps

async def main():
    try:
        async with rag_agent.run_stream(
            "What can you tell me about generators?",
            deps=StateDeps(RAGState())
        ) as result:
            print("Stream started")
            async for chunk in result.stream():
                print(chunk, end='', flush=True)
            print()
            print("Stream finished successfully")
    except Exception as e:
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
