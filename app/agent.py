import json
import os
from typing import Any, Dict, List
from openai import OpenAI
from app.tools import TOOL_REGISTRY, TOOLS_SCHEMA

SYSTEM_PROMPT = """You are a helpful and rigorous AI research assistant.
When performing calculations, data transformations, or fact retrievals, always use your available tools instead of guessing.
Provide clear and concise final answers.
"""


class Agent:

    def __init__(
        self,
        model: str = "gpt-4o-mini",
        max_iterations: int = 10,
        system_prompt: str = SYSTEM_PROMPT,
    ):
        gemini_key = os.getenv("GEMINI_API_KEY")
        api_key = os.getenv("OPENAI_API_KEY") or gemini_key
        base_url = os.getenv("OPENAI_BASE_URL")

        if gemini_key and not base_url and not os.getenv("OPENAI_API_KEY"):
            base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
            model = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")

        self.client = OpenAI(api_key=api_key, base_url=base_url) if base_url else OpenAI(api_key=api_key)
        self.model = os.getenv("GEMINI_MODEL", model)
        self.max_iterations = max_iterations
        self.system_prompt = system_prompt

    def run(self, user_query: str) -> str:
        messages: List[Dict[str, Any]] = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_query},
        ]

        iteration = 0
        while iteration < self.max_iterations:
            iteration += 1

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOLS_SCHEMA,
                tool_choice="auto",
            )

            choice = response.choices[0]
            message = choice.message

            if not message.tool_calls:
                return message.content or ""

            messages.append(message.to_dict())

            for tool_call in message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = json.loads(tool_call.function.arguments)
                call_id = tool_call.id

                print(f"[Tool Call] Invoking '{tool_name}' with args: {tool_args}")

                if tool_name in TOOL_REGISTRY:
                    tool_func = TOOL_REGISTRY[tool_name]
                    tool_output = tool_func(**tool_args)
                else:
                    tool_output = f"Error: Tool '{tool_name}' not found."

                print(f"[Tool Result] {tool_output}")

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": call_id,
                        "name": tool_name,
                        "content": str(tool_output),
                    }
                )

        return "Error: Agent reached maximum iterations without completing."
