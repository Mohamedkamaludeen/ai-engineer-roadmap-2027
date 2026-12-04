from exercise import estimate, sensitivity

SPEC = dict(daily_users=50_000, uses_per_user=4, input_tokens=2500, output_tokens=300, price_in=0.4, price_out=1.6,
            duration_s=4, peak_factor=3, cached_share=0.0)


def test_worked_example():
    r = estimate(SPEC)
    assert r == {"requests_day": 200_000, "avg_rps": 2.31, "peak_rps": 6.94, "peak_concurrency": 27.78,
                 "monthly_cost": 8880, "cost_per_request": 0.00148}


def test_caching_reduces_input_cost():
    assert estimate({**SPEC, "cached_share": 1.0})["cost_per_request"] == 0.00058


def test_sensitivity_order():
    assert sensitivity(SPEC) == [("daily_users", 20.0), ("uses_per_user", 20.0), ("input_tokens", 13.5), ("output_tokens", 6.5)]


def test_output_dominates_with_caching():
    names = [n for n, _ in sensitivity({**SPEC, "cached_share": 1.0})]
    assert names.index("output_tokens") < names.index("input_tokens")
