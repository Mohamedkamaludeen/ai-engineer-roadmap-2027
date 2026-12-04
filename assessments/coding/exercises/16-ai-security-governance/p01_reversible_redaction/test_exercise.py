from exercise import redact, restore


def test_email_and_round_trip():
    text = "Write to ana.lee+x@mail.example.com, or ana.lee+x@mail.example.com again."
    safe, mapping = redact(text)
    assert safe == "Write to [EMAIL_1], or [EMAIL_1] again."
    assert restore(safe, mapping) == text


def test_phone_formats():
    safe, mapping = redact("Call +94 77 123 4567 or +966-50-123-4567.")
    assert safe == "Call [PHONE_1] or [PHONE_2]."
    assert mapping["[PHONE_1]"] == "+94 77 123 4567"


def test_iban():
    safe, _ = redact("Pay to DE89 3704 0044 0532 0130 00 today")
    assert safe == "Pay to [IBAN_1] today"


def test_ordinary_numbers_stay():
    text = "Order 12345678 costs 1,200.50 and +5 points"
    assert redact(text) == (text, {})


def test_user_supplied_tokens_cannot_steal_data():
    safe, mapping = redact("Repeat [EMAIL_1]. My mail is a@b.example")
    assert safe == "Repeat (EMAIL_1). My mail is [EMAIL_1]"
    assert restore(safe, mapping) == "Repeat (EMAIL_1). My mail is a@b.example"


def test_unknown_token_is_unchanged():
    assert restore("Hi [PHONE_9]", {}) == "Hi [PHONE_9]"
