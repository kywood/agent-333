# Router LangGraph Customer Support Agent

- `03_router_langgraph_customer_support_agent.ipynb`
- `router_test_cases.json`

핵심:
- LangGraph `add_conditional_edges()`
- 실제 compiled graph 시각화: `support_graph.get_graph().draw_mermaid_png()`
- Refund / Shipping / Payment / Technical 중 하나만 실행
- 12개 정답 데이터로 Routing Accuracy 평가
