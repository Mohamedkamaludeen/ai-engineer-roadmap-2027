"""Sessionise events and compute a funnel (task 19.p02)

The problem is described in assessments/coding/19-interview-preparation.md
"""
def sessions(events, gap):
    raise NotImplementedError


def funnel(session_list, steps):
    raise NotImplementedError


if __name__ == "__main__":
    events = [("ana", 0, "ask"), ("ana", 20, "answer"), ("ana", 45, "copy"), ("bob", 10, "ask"), ("bob", 30, "answer"),
              ("ana", 9000, "ask"), ("cem", 50, "ask")]
    table = sessions(events, gap=1800)
    for row in table:
        print(row)
    print(dict(zip(["ask", "answer", "copy"], funnel(table, ["ask", "answer", "copy"]))))
