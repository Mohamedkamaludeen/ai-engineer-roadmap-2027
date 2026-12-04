from exercise import Graph


def build():
    g = Graph()
    g.alias("I.B.M.", "IBM")
    g.add("Alpha", "supplies", "Us", "d1")
    g.add("Holding", "owns", "Alpha", "d2")
    g.add("Holding", "owns", "Rival", "d3")
    g.add("Holding", "owns", "Rival", "d4")
    g.add("IBM", "supplies", "Us", "d5")
    return g


def test_one_hop_backward():
    assert [p["path"] for p in build().paths("us", ["~supplies"])] == [["Us", "Alpha"], ["Us", "IBM"]]


def test_multi_hop_with_sources():
    assert build().paths("Us", ["~supplies", "~owns", "owns"]) == [
        {"path": ["Us", "Alpha", "Holding", "Rival"], "sources": ["d1", "d2", "d3+d4"]}]


def test_aliases_are_merged():
    g = build()
    g.add("i.b.m.", "supplies", "Beta", "d6")
    assert [p["path"][-1] for p in g.paths("IBM", ["supplies"])] == ["Beta", "Us"]


def test_no_cycles_and_unknown_start():
    g = build()
    assert g.paths("Alpha", ["supplies", "~supplies"]) == [{"path": ["Alpha", "Us", "IBM"], "sources": ["d1", "d5"]}]
    assert g.paths("Nobody", ["owns"]) == []
