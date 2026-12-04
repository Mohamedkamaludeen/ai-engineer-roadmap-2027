from exercise import route, validate

SUPPLIERS = {"Acme": "DE00 1111 2222"}
BASE = {"supplier": "Acme", "iban": "de0011112222", "number": "7", "date": "2027-03-01",
        "lines": [{"qty": "3", "price": "33.33"}, {"qty": "1", "price": "0.01"}],
        "tax_rate": "0.19", "net": "100.00", "tax": "19.00", "total": "119.00"}


def run(seen=(), **change):
    invoice = {**BASE, **change}
    issues = validate(invoice, SUPPLIERS, set(seen), "2027-03-10")
    return issues, route(invoice, issues)


def test_clean_invoice():
    assert run() == ([], "auto")


def test_bank_change_and_duplicates_are_blocked():
    assert run(iban="DE99") == (["iban changed"], "block")
    assert run(seen=[("Acme", "7")]) == (["duplicate"], "block")


def test_review_cases():
    assert run(supplier="New", iban="X")[0] == ["unknown supplier"]
    assert run(date="2027-04-01") == (["date in future"], "review")
    assert run(net="101.00", tax="19.19", total="120.19") == (["net mismatch"], "review")
    assert run(tax="20.00", total="120.00") == (["tax mismatch"], "review")
    assert run(total="191.00") == (["total mismatch"], "review")


def test_large_amounts_need_review_even_if_clean():
    assert run(lines=[{"qty": "1", "price": "10000"}], net="10000.00", tax="1900.00", total="11900.00") == ([], "review")


def test_rounding_tolerance():
    assert run(tax="19.01", total="119.01") == ([], "auto")
