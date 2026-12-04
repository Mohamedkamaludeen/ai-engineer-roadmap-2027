"""LLM cost and capacity calculator (task 07.p02)

The problem is described in assessments/coding/07-generative-ai-llms.md
"""
def monthly_cost(requests, input_tokens, output_tokens, price_in, price_out,
                 cached_fraction=0.0, cached_discount=0.9, retry_rate=0.0):
    raise NotImplementedError


def kv_cache_gb(layers, kv_heads, head_dim, tokens, batch, bytes_per_value=2):
    raise NotImplementedError


def weights_gb(billions, bits):
    raise NotImplementedError


if __name__ == "__main__":
    base = dict(requests=500_000, input_tokens=3000, output_tokens=250, price_in=0.5, price_out=2.0)
    print("no caching      ", monthly_cost(**base))
    print("80% cached input", monthly_cost(**base, cached_fraction=0.8))
    print("half the output ", monthly_cost(**{**base, "output_tokens": 125}))
    print("8B weights      ", weights_gb(8, 16), "GB at 16-bit,", weights_gb(8, 4), "GB at 4-bit")
    print("KV cache        ", kv_cache_gb(32, 8, 128, 4000, 50), "GB for 50 sequences of 4000 tokens")
