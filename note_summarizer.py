import os
from dotenv import load_dotenv
from typing import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph

load_dotenv()
API = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    google_api_key=API,
    temperature=0
)

class AgentState(TypedDict):
    pape_content:str
    lvl: str
    summary: str

def notes_summarizer(state: AgentState) -> AgentState:
    """Summarize notes based on user-selected diffuculty level"""
    prompt = f"""
    you are an AI tutor. Summarize the following notes at a {state['lvl']} level:

    Notes:
    {state['page_content']}

    Requirements:
    -Beginner:Use simple words, short sentences, everyday examples. Like you are explaining it to a little kid.
    -Intermidiate: use moderate technical terms, explain main ideas, avoid jargon.
    -Expert: Assume the reader had background knowledge, focus on depth and detail.
    """
    response = llm.invoke(prompt)
    return {"page_content":state["page_content"], "lvl":
    state["lvl"], "summary": response.content}


workflow = StateGraph(AgentState)
workflow.add_node("summarizer", notes_summarizer)
workflow.set_entry_point("summarizer")
workflow.set_finish_point

notes_summary = workflow.compile()