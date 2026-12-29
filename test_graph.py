from graph.workflow import build_graph

app = build_graph()

print(app.get_graph().draw_mermaid())