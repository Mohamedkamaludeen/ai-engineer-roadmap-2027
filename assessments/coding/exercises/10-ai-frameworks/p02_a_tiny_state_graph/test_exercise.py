import pytest
from exercise import Graph


def build():
    sent = []
    graph = Graph()
    graph.add("draft", lambda s: {"log": ["draft"], "text": f"v{s.get('tries', 0) + 1}", "tries": s.get("tries", 0) + 1})
    graph.add("review", lambda s: {"log": ["review"]})
    graph.add("send", lambda s: sent.append(s["text"]) or {"log": ["send"]})
    graph.edge("draft", "review")
    graph.branch("review", lambda s: "send" if s["tries"] >= 2 else "draft")
    graph.edge("send", "END")
    return graph, sent


def test_loop_and_list_append():
    graph, sent = build()
    status, state = graph.run({"log": []}, "draft", "t", {})
    assert status == "done" and state["log"] == ["draft", "review", "draft", "review", "send"] and sent == ["v2"]


def test_interrupt_and_resume_with_edit():
    graph, sent = build()
    store = {}
    status, _ = graph.run({"log": []}, "draft", "t", store, interrupt=("send",))
    assert status == "interrupted" and sent == []
    status, state = graph.resume("t", store, {"text": "approved text"})
    assert status == "done" and sent == ["approved text"]


def test_resume_after_crash_does_not_repeat_finished_steps():
    graph, sent = build()
    original = graph.nodes["send"]
    graph.nodes["send"] = lambda s: 1 / 0
    store = {}
    with pytest.raises(ZeroDivisionError):
        graph.run({"log": []}, "draft", "t", store)
    graph.nodes["send"] = original
    _, state = graph.resume("t", store)
    assert state["log"].count("draft") == 2


def test_threads_are_separate_and_input_is_untouched():
    graph, _ = build()
    store, start = {}, {"log": []}
    graph.run(start, "draft", "a", store, interrupt=("send",))
    graph.run(start, "draft", "b", store)
    assert store["a"][0] == "send" and store["b"][0] == "END" and start == {"log": []}


def test_endless_loop_is_stopped():
    graph = Graph()
    graph.add("a", lambda s: {})
    graph.edge("a", "a")
    with pytest.raises(RuntimeError):
        graph.run({}, "a", "t", {})
