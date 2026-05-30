from state import InterviewState
from tools.search import search_company


def research_node(state: InterviewState) -> dict:
    print(f"\n🔍 Researching {state['company_name']}...")
    research = search_company(state["company_name"])
    return {"company_research": research}
