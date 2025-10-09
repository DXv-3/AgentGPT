import asyncio
from textwrap import dedent
from typing import Any, List

from fastapi.responses import StreamingResponse as FastAPIStreamingResponse

from reworkd_platform.web.api.agent.agent_service.agent_service import (
    AgentService,
    Analysis,
)
from reworkd_platform.web.api.agent.stream_mock import stream_string


class MockAgentService(AgentService):
    async def start_goal_agent(self, **kwargs: Any) -> List[str]:
        await asyncio.sleep(1)
        return ["Task X", "Task Y", "Task Z"]

    async def create_tasks_agent(self, **kwargs: Any) -> List[str]:
        await asyncio.sleep(1)
        return ["Some random task that doesn't exist"]

    async def analyze_task_agent(self, **kwargs: Any) -> Analysis:
        await asyncio.sleep(1.5)
        return Analysis(
            action="reason",
            arg="Mock analysis",
            reasoning="Mock to avoid wasting money calling the OpenAI API.",
        )

    async def execute_task_agent(self, **kwargs: Any) -> FastAPIStreamingResponse:
        await asyncio.sleep(0.5)
        task_description = kwargs.get("task", "task")
        execution_report = dedent(
            f"""
            Simulating execution of task: "{task_description}".
            This mock response is streamed so that the UI behaves the same as when a real LLM is contacted.
            First, the agent validates any inputs and required configuration for the task.
            Next, it fabricates a plausible narrative about the work being completed so you can test downstream logic.
            Finally, it notes that this is synthetic output and encourages you to plug in a live provider when ready.
            """
        ).strip()
        return stream_string(execution_report, True)

    async def summarize_task_agent(
        self,
        *,
        goal: str,
        results: List[str],
    ) -> FastAPIStreamingResponse:
        await asyncio.sleep(0.5)
        formatted_results = " ".join(
            f"Result {index + 1}: {value}." for index, value in enumerate(results)
        )
        if not formatted_results:
            formatted_results = "No intermediate results were supplied to the mock summarizer."
        summary_text = dedent(
            f"""
            Summary for goal "{goal}".
            The mock agent aggregates intermediate updates and reports them in natural language so that the frontend summary panels can be validated.
            {formatted_results}
            Replace this mock with a production summarizer once you connect a real model or external workflow.
            """
        ).strip()
        return stream_string(summary_text, True)

    async def chat(
        self,
        *,
        message: str,
        results: List[str],
    ) -> FastAPIStreamingResponse:
        await asyncio.sleep(0.5)
        reply = dedent(
            f"""
            Mock chat response acknowledging: "{message}".
            This placeholder service simply echoes the latest user prompt and confirms that the conversational pipeline is wired correctly.
            Connect your preferred provider to replace this deterministic message with contextual reasoning.
            """
        ).strip()
        return stream_string(reply, True)
