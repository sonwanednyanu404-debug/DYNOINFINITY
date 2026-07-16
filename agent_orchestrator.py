from typing import List, Dict, Any
from app.ai.model_client import MultiModelAIClient

class Agent:
    def __init__(self, name: str, role: str, system_prompt: str, client: MultiModelAIClient):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt
        self.client = client

    async def execute_task(self, task_description: str, context_history: List[Dict[str, str]]) -> str:
        messages = [
            {"role": "system", "content": self.system_prompt},
            *context_history,
            {"role": "user", "content": task_description}
        ]
        # Multi-agents default to the premium Granite or GPT client routes
        response_stream = self.client.generate_chat_stream(messages, model="gpt-4o")
        full_response = ""
        async for chunk in response_stream:
            full_response += chunk
        return full_response

class MultiAgentSystem:
    """
    Premium Multi-Agent collaboration coordinator executing complex, multi-agent workflows.
    """
    def __init__(self):
        self.client = MultiModelAIClient()
        self.agents = {
            "cto": Agent(
                name="CTO Agent",
                role="Chief Technology Officer",
                system_prompt="You are an elite CTO AI. Architect secure, production-ready, highly-scalable software designs.",
                client=self.client
            ),
            "coder": Agent(
                name="Principal Software Engineer",
                role="Developer Agent",
                system_prompt="You are a principal software engineer. Write beautiful, production-ready, zero-placeholder code.",
                client=self.client
            ),
            "designer": Agent(
                name="UI/UX Designer",
                role="Design System Expert",
                system_prompt="You are a design system expert specializing in Glassmorphism, futuristic dark designs, and clean micro-interactions.",
                client=self.client
            )
        }

    async def run_collaboration(self, prompt: str) -> Dict[str, Any]:
        # Step 1: CTO reviews the objective
        cto_input = f"Review and architect a high-level solution for: {prompt}"
        cto_feedback = await self.agents["cto"].execute_task(cto_input, [])
        
        # Step 2: Coder implements based on CTO architectural review
        coder_input = f"Implement production-grade code based on the following architectural blueprint:
{cto_feedback}"
        implemented_code = await self.agents["coder"].execute_task(coder_input, [])
        
        # Step 3: Designer optimizes layouts
        designer_input = f"Apply our Cyber-Glass branding / CSS adjustments to: {implemented_code}"
        ui_spec = await self.agents["designer"].execute_task(designer_input, [])
        
        return {
            "architectural_blueprint": cto_feedback,
            "implemented_code": implemented_code,
            "ui_layout_spec": ui_spec
        }
