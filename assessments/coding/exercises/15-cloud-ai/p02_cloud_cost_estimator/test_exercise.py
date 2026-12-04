from exercise import recommend, token_cost, units_needed

FLAT = [1000] * 24
PEAKY = [24000] + [0] * 23
ARGS = dict(input_tokens=2000, output_tokens=400, price_in=2.0, price_out=8.0, unit_tokens_per_minute=50_000, hourly_price=5.0)


def test_token_cost():
    assert token_cost(1000, 2000, 400, 2.0, 8.0) == 7.2


def test_units_cover_the_peak():
    assert units_needed(FLAT, 2400, 50_000) == 1
    assert units_needed(PEAKY, 2400, 50_000) == 20
    assert units_needed([0], 10, 10) == 1


def test_flat_traffic_favours_provisioned():
    r = recommend(FLAT, **ARGS)
    assert r == {"on_demand": 5184.0, "provisioned": 3650.0, "units": 1, "utilisation": 0.8, "choice": "provisioned"}


def test_same_volume_with_peak_favours_on_demand():
    r = recommend(PEAKY, **ARGS)
    assert r["on_demand"] == 5184.0 and r["units"] == 20 and r["choice"] == "on_demand"
    assert r["utilisation"] == 0.04
