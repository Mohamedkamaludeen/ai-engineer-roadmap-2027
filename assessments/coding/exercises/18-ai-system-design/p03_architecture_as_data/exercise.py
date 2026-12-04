"""Architecture as data: find single points of failure (task 18.p03)

The problem is described in assessments/coding/18-ai-system-design.md
"""
def analyse(components, flows):
    raise NotImplementedError


if __name__ == "__main__":
    components = {
        "gateway": {"availability": 0.995, "replicas": 3}, "database": {"availability": 0.999, "replicas": 1},
        "search": {"availability": 0.995, "replicas": 2}, "reranker": {"availability": 0.98, "replicas": 1},
        "primary model": {"availability": 0.995, "replicas": 1}, "backup model": {"availability": 0.99, "replicas": 1},
    }
    before = {"ask": ["gateway", "database", "search", "reranker", "primary model"]}
    after = {"ask": ["gateway", "database", "search", ("optional", "reranker"), ("any", ["primary model", "backup model"])]}
    for name, flows in (("before", before), ("after", after)):
        result = analyse(components, flows)["ask"]
        hours = (1 - result["availability"]) * 730
        print(f"{name:7} {result['availability']:.4%}  about {hours:.1f} h down per month  single points: {result['single_points']}")
