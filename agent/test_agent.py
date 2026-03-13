import asyncio
from agent import rag_agent
from state import RAGState
from pydantic_ai.ag_ui import StateDeps

async def main():
    try:
        result = await rag_agent.run(
            "What can you tell me about generators?",
            deps=StateDeps(RAGState())
        )
        print("AGENT RUN SUCCESS")
        print(result.data if hasattr(result, "data") else dir(result))
    except Exception as e:
        print("AGENT RUN FAILED")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
