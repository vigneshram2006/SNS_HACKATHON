from typing import Dict, Any, Optional
from agents.orchestrator import orchestrator

class AgentService:
    def __init__(self):
        self.orchestrator = orchestrator

    async def run_agent(self, agent_name: str, input_data: Any) -> Dict[str, Any]:
        """
        Run a specific agent by name.
        """
        return await self.orchestrator.run_agent_task(agent_name, input_data)

    async def process_transaction(self, description: str, amount: float, date: str) -> Dict[str, Any]:
        """
        High-level wrapper for transaction processing workflow.
        """
        return await self.orchestrator.process_transaction(description, amount, date)

    def get_agent_status(self) -> Dict[str, Any]:
        """
        Get status/metadata of all agents.
        """
        return {name: agent.get_metadata() for name, agent in self.orchestrator.agents.items()}

# Global instance
agent_service = AgentService()
