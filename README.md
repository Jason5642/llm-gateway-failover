# LLM Gateway Failover & TCO Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-green.svg)](https://www.python.org/)
[![OpenAI & Anthropic Compatible](https://img.shields.io/badge/API-OpenAI%20%2B%20Anthropic-purple.svg)](https://apivel.com/)

A lightweight, open-source developer toolkit for **multi-model API failover**, **session-scoped Claude Code CLI / Cursor / DeepSeek Harness routing**, and **GPU vs. Serverless TCO estimation**.

## Features

- **`failover_router.py`**: Automatic `429` / `503` / timeout fallback across frontier and workhorse models (`infer/qwen3.7-max`, `deepseek-v4`, `minimax-m4`) using the standard `openai` Python SDK.
- **`tco_estimator.py`**: Zero-dependency CLI calculator comparing dedicated 80GB H100 / Hopper+NVMe nodes against serverless token pricing.
- **`setup_claude_code.sh`**: Session-scoped environment configurator that prevents global `ANTHROPIC_API_KEY` precedence traps when switching between subscriptions and API gateways.

## Quickstart

```bash
pip install openai
export APIVEL_API_KEY="your_api_key_here"

# 1. Run multi-model failover test
python failover_router.py

# 2. Estimate monthly GPU vs. Serverless API TCO (e.g., 50M tokens/mo, 50% cache)
python tco_estimator.py --tokens 50 --cache 0.5
```

## Session-Scoped CLI Setup (Claude Code / DeepSeek Harness)

Avoid polluting global `.zshrc` or `.bashrc` files with `ANTHROPIC_API_KEY` (which silently overrides Claude Pro/Max logins):

```bash
export APIVEL_API_KEY="your_api_key_here"
source ./setup_claude_code.sh
```

## Architecture & Benchmark References

- **Unified Gateway & Free Starter Credits**: [APIVEL](https://apivel.com/) (OpenAI + Anthropic endpoints, PayPal Instant Checkout, `$0.20` signup trial)
- **Claude Code Precedence & Router Alternatives**: [9Router vs OmniRoute Alternatives Guide](https://apivel.com/blog/9router-vs-omniroute-alternatives-guide/)
- **Avoiding 429 Rate Limits on Free Proxies**: [FreeLLMAPI Review & 429 Fixes](https://apivel.com/blog/freellmapi-claude-code-review-alternatives/)
- **NVMe KV Cache Offloading Hardware Floor**: [MiniMax MFlashKV NVMe KV Cache Guide](https://apivel.com/blog/minimax-mflashkv-nvme-kv-cache-guide/)
- **FP8 vLLM Serving & Break-Even Math**: [Qwen4 vLLM FP8 & GPU Memory Guide](https://apivel.com/blog/qwen4-vllm-serve-recipe-fp8-gpu-guide/)
