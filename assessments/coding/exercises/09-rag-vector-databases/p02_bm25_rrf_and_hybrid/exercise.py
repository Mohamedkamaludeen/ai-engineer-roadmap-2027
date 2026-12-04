"""BM25, RRF and hybrid search (task 09.p02)

The problem is described in assessments/coding/09-rag-vector-databases.md
"""
class BM25:
    def __init__(self, documents, k1=1.5, b=0.75):
        raise NotImplementedError

    def rank(self, query):
        raise NotImplementedError


def rrf(rankings, k=60):
    raise NotImplementedError


if __name__ == "__main__":
    docs = ["Reset the router to factory settings", "Error NET_77 means the cable is unplugged",
            "Restarting your modem fixes most connection problems", "Router NET_77 firmware notes"]
    keyword = BM25(docs).rank("router NET_77")
    vector = [2, 0, 1]
    print("keyword:", keyword)
    print("vector: ", vector)
    print("hybrid: ", rrf([keyword, vector]))
