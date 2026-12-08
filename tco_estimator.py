"""
Zero-dependency CLI estimator comparing Dedicated GPU vs. Serverless API TCO.
Useful for evaluating vLLM (Qwen4-35B-A3B-FP8) and Hopper+NVMe (MFlashKV) vs. APIs.
"""

import argparse


def estimate_monthly_api(
    million_tokens_per_month: float,
    input_ratio: float = 0.8,
    cache_hit_rate: float = 0.5,
    input_price: float = 0.80,
    cached_price: float = 0.05,
    output_price: float = 3.10,
) -> float:
    inp = million_tokens_per_month * input_ratio
    out = million_tokens_per_month * (1.0 - input_ratio)
    return (
        inp * (1.0 - cache_hit_rate) * input_price
        + inp * cache_hit_rate * cached_price
        + out * output_price
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Dedicated GPU vs. Serverless API TCO Estimator")
    parser.add_argument("--tokens", type=float, default=50.0, help="Monthly volume in millions (default: 50)")
    parser.add_argument("--cache", type=float, default=0.5, help="Prompt cache hit rate 0..1 (default: 0.5)")
    parser.add_argument("--gpu-monthly", type=float, default=1728.0, help="Dedicated 80GB GPU monthly rental ($)")
    args = parser.parse_args()

    m4_cost = estimate_monthly_api(args.tokens, cache_hit_rate=args.cache)
    qwen4_cost = estimate_monthly_api(
        args.tokens,
        cache_hit_rate=args.cache,
        input_price=0.06,
        cached_price=0.015,
        output_price=0.36,
    )

    print(f"Monthly Volume : {args.tokens:.1f}M tokens (cache hit: {args.cache * 100:.0f}%)")
    print(f"Dedicated GPU  : ${args.gpu_monthly:,.2f}/mo")
    print(f"MiniMax M4 API : ${m4_cost:,.2f}/mo")
    print(f"Qwen4-35B API  : ${qwen4_cost:,.2f}/mo")


if __name__ == "__main__":
    main()
