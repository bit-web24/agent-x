from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langchain_mcp_adapters.client import MultiServerMCPClient

from agent.schemas import AgentState
from settings import settings
from agent.prompts import system_prompt
from agent.memory import checkpoint_connection


def should_continue(state: AgentState) -> str:
    last = state["messages"][-1]
    print(">>>> LAST: ", last)
    if isinstance(last, AIMessage) and getattr(last, "tool_calls", None):
        return "tools"
    return END

def add_user_message(state: AgentState, user_text: str) -> AgentState:
    state["messages"].append(HumanMessage(content=user_text))
    return state


async def build_agent():
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "streamable_http",
                "url": "http://127.0.0.1:8000/mcp/",
            }
        }
    )

    tools = await client.get_tools()

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        api_key=settings.GEMINI_API_KEY,
        temperature=0.2,
    ).bind_tools(tools)

    # async graph nodes
    async def call_model(state: AgentState) -> AgentState:
        messages = state["messages"]
        response = await llm.ainvoke([SystemMessage(content=system_prompt)] + messages)
        print(">>>> RESPONSE: ", response)
        state["messages"].append(response)
        return state

    graph = StateGraph(AgentState)
    graph.add_node("call_model", call_model)
    graph.add_node("tools", ToolNode(tools))
    
    graph.add_edge(START, "call_model")
    graph.add_conditional_edges(
        "call_model",
        tools_condition,
    )
    graph.add_edge("tools", "call_model")

    memory = AsyncSqliteSaver(await checkpoint_connection())
    return graph.compile(checkpointer=memory)