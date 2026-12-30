from dotenv import load_dotenv
from langgraph.graph import END, MessagesState, StateGraph
from nodes import tool_node, run_agent_reasoning
from langchain_core.messages import HumanMessage

AGENT_REASON = "agent_reason"
LAST = -1
ACT = "act"

flow = StateGraph(MessagesState)
flow.add_node(AGENT_REASON, run_agent_reasoning)
flow.set_entry_point(AGENT_REASON)

flow.add_node(ACT, tool_node)

def route(state: MessagesState):
  if not state["messages"][LAST].tool_calls:
    return END
  return ACT

flow.add_conditional_edges(AGENT_REASON, route, {
  ACT: ACT,
  END: END
})

flow.add_edge(ACT, AGENT_REASON)

app = flow.compile()
app.get_graph().draw_mermaid_png(output_file_path="output.png")

load_dotenv()

if __name__ == "__main__":
  print("ok")

  res = app.invoke({"messages": [HumanMessage("What is weather in Ho Chi Minh City, Vietnam? List it and triple it")]})
  print(res.get("messages")[LAST].content)