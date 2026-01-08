
from typing import TypedDict, List
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages: List[HumanMessage]  


llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

def process(state: AgentState)-> AgentState:
        response = llm.invoke(state["messages"])

        if isinstance(response.content, list):

            ai_message = response.content[0]['text']
        else:
              ai_message = response.content

        print(f"\nAI: {ai_message}")

graph = StateGraph(AgentState)
graph.add_node("process",process)

graph.add_edge(START,"process")
graph.add_edge("process",END)
agent= graph.compile()

user_input = input("Enter: ")
agent.invoke({"messages":[HumanMessage(content=user_input)]})

