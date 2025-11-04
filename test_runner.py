# test_runner.py
import asyncio

from korelit.tir.orchestrator import TIRWorkflowOrchestrator, due_diligence_orchestration

print("Attempting to instantiate TIRWorkflowOrchestrator...")
try:
    orchestrator = TIRWorkflowOrchestrator()
    print("Successfully instantiated TIRWorkflowOrchestrator.")
except Exception as e:
    print(f"Error instantiating TIRWorkflowOrchestrator: {e}")

class MockDealData:
    id = "deal-123"

async def main():
    print("\\nAttempting to run due_diligence_orchestration...")
    try:
        result = await due_diligence_orchestration(MockDealData())
        print(f"Successfully ran due_diligence_orchestration. Result: {result}")
    except Exception as e:
        print(f"Error running due_diligence_orchestration: {e}")

if __name__ == "__main__":
    asyncio.run(main())
