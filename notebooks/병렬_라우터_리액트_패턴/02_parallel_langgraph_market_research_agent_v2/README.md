# Parallel LangGraph Market Research Agent v2

## 핵심 변경
이번 버전은 손으로 그린 matplotlib 다이어그램을 제거하고,
LangGraph를 실제로 조립/compile한 뒤 아래 코드로 Graph를 시각화합니다.

```python
from IPython.display import Image, display

graph_view = research_graph.get_graph()
display(Image(graph_view.draw_mermaid_png()))
```

즉 화면에 보이는 그래프는 실제 `research_graph`의 Node/Edge 구조에서 생성됩니다.

## 파일
- `02_parallel_langgraph_market_research_agent.ipynb`

## 준비
```bash
pip install -U langgraph openai python-dotenv httpx pandas matplotlib
```

`.env`
```env
OPENAI_API_KEY=...
# 선택사항
TAVILY_API_KEY=tvly-...
```

Tavily API Key가 없으면 Notebook 내부 Demo Search Data로 전체 병렬 실습을 진행할 수 있습니다.
