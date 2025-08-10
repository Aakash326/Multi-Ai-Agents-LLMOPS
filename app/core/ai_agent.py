from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage
import os

# Load OpenAI API key from environment variable
# Make sure you set: export OPENAI_API_KEY="your-key"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("❌ Please set your OpenAI API key in the environment variable OPENAI_API_KEY")

def get_response_from_ai_agents(llm_id, query, allow_search, system_prompt):
    # llm_id example: "gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"
    llm = ChatOpenAI(
        model=llm_id,
        temperature=0.1,
        api_key=OPENAI_API_KEY
    )

    tools = [TavilySearchResults(max_results=2)] if allow_search else []

    agent = create_react_agent(
        model=llm,
        tools=tools,
        state_modifier=system_prompt
    )

    state = {"messages": query}

    response = agent.invoke(state)
    messages = response.get("messages")
    ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]

    return ai_messages[-1] if ai_messages else "No AI response"