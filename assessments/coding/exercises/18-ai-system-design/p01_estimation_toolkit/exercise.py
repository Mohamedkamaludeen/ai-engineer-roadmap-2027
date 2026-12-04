"""Estimation toolkit (task 18.p01)

The problem is described in assessments/coding/18-ai-system-design.md
"""
def estimate(spec):
    raise NotImplementedError


def sensitivity(spec, change=0.2):
    raise NotImplementedError


if __name__ == "__main__":
    spec = dict(daily_users=12_000, uses_per_user=5, input_tokens=6000, output_tokens=350, price_in=0.5, price_out=2.0,
                duration_s=6, peak_factor=4, cached_share=0.0)
    for key, value in estimate(spec).items():
        print(f"{key:17} {value}")
    print("with 70% cached input:", estimate({**spec, "cached_share": 0.7})["monthly_cost"])
    print("most sensitive:", sensitivity(spec)[:3])
