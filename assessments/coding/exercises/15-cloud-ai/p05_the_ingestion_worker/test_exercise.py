from exercise import Worker

E = lambda key, version, body="X", **kw: {"key": key, "version": version, "body": body, **kw}


def test_updates_are_applied():
    w = Worker({})
    w.handle([E("a", 1, "One"), E("a", 2, "Two")])
    assert w.index == {"a": "two"}


def test_out_of_order_and_duplicates():
    w = Worker({})
    w.handle([E("a", 2, "New"), E("a", 1, "Old"), E("a", 2, "New")])
    assert w.index == {"a": "new"}


def test_delete_is_not_undone_by_a_late_update():
    w = Worker({"a": "x"})
    w.handle([E("a", 3, deleted=True), E("a", 2, "late")])
    assert w.index == {}


def test_failures_are_retried_then_parked():
    w = Worker({}, max_attempts=2)
    again = w.handle([E("a", 1, None), E("b", 1, "ok")])
    assert len(again) == 1 and w.index == {"b": "ok"}
    assert w.handle(again) == [] and w.dead == [("a", 1, "AttributeError")]
