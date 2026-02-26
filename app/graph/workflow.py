from langgraph.graph import StateGraph
from app.graph.state import ClaimState
from app.graph.nodes import segregator_node, id_node, discharge_node, bill_node, aggregator_node
from app.services.pdf_service import split_pdf_pages

workflow = StateGraph(ClaimState)

workflow.add_node("segregator", segregator_node)
workflow.add_node("id_agent", id_node)
workflow.add_node("discharge_agent", discharge_node)
workflow.add_node("bill_agent", bill_node)
workflow.add_node("aggregator", aggregator_node)

workflow.set_entry_point("segregator")

workflow.add_edge("segregator", "id_agent")
workflow.add_edge("segregator", "discharge_agent")
workflow.add_edge("segregator", "bill_agent")

workflow.add_edge("id_agent", "aggregator")
workflow.add_edge("discharge_agent", "aggregator")
workflow.add_edge("bill_agent", "aggregator")

workflow.set_finish_point("aggregator")

graph = workflow.compile()


async def run_workflow(claim_id, file):
    content = await file.read()
    pages = await split_pdf_pages(content)

    state = {"claim_id": claim_id, "pages": pages}

    result = await graph.ainvoke(state)
    return result["result"]
