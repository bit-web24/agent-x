# Core
from __future__ import annotations
import asyncio
from typing import cast

# Remote
from langchain_core.messages import AIMessage

# Local
from agent.schemas import AgentState
from agent.agent import build_agent, add_user_message


print("\nAgent ready. Try prompts like:\n"
    "- 'Count emails from alice@example.com'\n"
    "- 'Draft an email to bob@example.com about meeting at 5pm'\n"
    "- 'Get current temperature in Ranchi'\n"
    "- 'Rain forecast for Delhi next 12 hours'\n"
    "- 'Altitude of Shimla'\n"
    "- 'Generate a report and export to PDF'\n")


async def main():
    # Fresh thread (you can pass thread_id to persist/restore)
    state: AgentState = AgentState(messages=[])

    agent_x = await build_agent()

    while True:
        try:
            user = input("\nyou> ").strip()
            if not user:
                continue
            if user.lower() in {"exit", "quit"}:
                print("\nbye!")
                break


            state = add_user_message(state, user)
            # run the graph once through model->(tools)* until stop
            state = cast(AgentState, await agent_x.ainvoke(
                state,
                config={"configurable": {"thread_id": "local-cli"}}
            ))

            last = state["messages"][-1]
            if isinstance(last, AIMessage):
                print("\nagent>", last.content)
            else:
                print("\nagent>", str(last))
        except KeyboardInterrupt:
            print("\nInterrupted. Type 'quit' to exit.")
        except Exception as e:
            print("\nError:", e)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print("Fatal error:", e.args)
