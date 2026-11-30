## testing out the Claude code sdk
import asyncio
from claude_agent_sdk import (
    query, ClaudeAgentOptions, AssistantMessage, TextBlock, ResultMessage
)

async def main():
    options = ClaudeAgentOptions(
        tools=["Read", "Glob", "Grep"],          # tools it has
        allowed_tools=["Read", "Glob", "Grep"],  # run without asking
    )

    async for message in query(
        prompt="Look through this folder and summarize what's in it.",
        options=options,
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)
        elif isinstance(message, ResultMessage):
            print(f"Done: {message.subtype}")

asyncio.run(main())