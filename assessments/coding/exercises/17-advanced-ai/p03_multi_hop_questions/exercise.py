"""Multi-hop questions on a knowledge graph (task 17.p03)

The problem is described in assessments/coding/17-advanced-ai.md
"""
class Graph:
    def __init__(self):
        raise NotImplementedError

    def alias(self, name, canonical):
        raise NotImplementedError

    def add(self, subject, relation, object, source):
        raise NotImplementedError

    def paths(self, start, relations):
        raise NotImplementedError


if __name__ == "__main__":
    graph = Graph()
    graph.alias("Orion Holding Ltd", "Orion")
    graph.add("Delta Parts", "supplies", "Our Plant", "contract-12")
    graph.add("Orion Holding Ltd", "owns", "Delta Parts", "register-3")
    graph.add("Orion", "owns", "Competitor X", "news-8")
    graph.add("Blue Steel", "supplies", "Our Plant", "contract-19")
    print("Which suppliers share an owner with another company?")
    for result in graph.paths("Our Plant", ["~supplies", "~owns", "owns"]):
        print(" -> ".join(result["path"]), "| evidence:", result["sources"])
